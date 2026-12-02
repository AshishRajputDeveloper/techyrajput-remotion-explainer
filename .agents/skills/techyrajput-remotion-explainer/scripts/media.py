#!/usr/bin/env python3
"""Inspect Remotion inputs and check a vertical MP4 against its narration."""

import argparse
import json
import math
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


def run(*argv):
    return subprocess.run(argv, check=True, capture_output=True, text=True)


def probe(path):
    return json.loads(run("ffprobe", "-v", "error", "-show_streams",
                          "-show_format", "-of", "json", str(path)).stdout)


def duration(metadata, stream=None):
    value = (stream or {}).get("duration")
    if value in (None, "N/A"):
        value = metadata["format"]["duration"]
    return float(value)


def stream_of(metadata, kind):
    return next((stream for stream in metadata["streams"]
                 if stream["codec_type"] == kind), None)


def inspect(path, pauses):
    data = probe(path)
    print(json.dumps({
        "durationSeconds": duration(data),
        "framesAt30Fps": math.ceil(duration(data) * 30 - 1e-8),
        "streams": [{key: stream[key] for key in
                     ("codec_type", "codec_name", "width", "height", "avg_frame_rate",
                      "sample_rate", "channels", "duration") if key in stream}
                    for stream in data["streams"]],
    }, indent=2))
    if pauses:
        if not stream_of(data, "audio"):
            raise ValueError(f"No audio stream in {path}")
        process = run("ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af",
                      "silencedetect=noise=-35dB:d=0.14", "-f", "null", "-")
        for entry in re.finditer(r"silence_(start|end):\s*([\d.]+)", process.stderr):
            print(entry[1], entry[2])


def verify(video_path, narration_path, silent_frames):
    video = probe(video_path)
    picture = stream_of(video, "video")
    sound = stream_of(video, "audio")
    if not picture:
        raise ValueError("The MP4 has no video stream.")
    problems = []
    if silent_frames is not None:
        expected = silent_frames
        if expected <= 0:
            raise ValueError("Silent frame count must be positive.")
        if sound:
            problems.append("Expected no audio stream in the silent draft.")
    else:
        narration = probe(narration_path)
        source_sound = stream_of(narration, "audio")
        if not sound or not source_sound:
            raise ValueError("Expected audio in both the MP4 and the narration.")
        source_seconds = duration(narration, source_sound)
        expected = math.ceil(source_seconds * 30 - 1e-8)
        if sound["codec_name"] != "aac":
            problems.append("Expected AAC audio.")
        if abs(duration(video, sound) - source_seconds) > .10:
            problems.append("Encoded audio duration differs by more than 100 ms.")
    if (picture["width"], picture["height"]) != (1080, 1920):
        problems.append("Expected 1080 × 1920 video.")
    if Fraction(picture["avg_frame_rate"]) != 30:
        problems.append("Expected 30 fps.")
    if picture["codec_name"] != "h264":
        problems.append("Expected H.264 video.")
    if int(picture.get("nb_frames", 0)) != expected:
        problems.append(f"Expected {expected} frames.")
    if problems:
        raise ValueError("\n".join(problems))
    run("ffmpeg", "-v", "error", "-xerror", "-i", str(video_path), "-f", "null", "-")
    audio_label = "silent" if silent_frames is not None else "AAC audio"
    print(f"Verified {expected} frames, 1080 × 1920, 30 fps, H.264, {audio_label} and clean decode.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    probe_cli = commands.add_parser("probe")
    probe_cli.add_argument("media", type=Path)
    probe_cli.add_argument("--pauses", action="store_true")
    verify_cli = commands.add_parser("verify")
    verify_cli.add_argument("video", type=Path)
    verify_cli.add_argument("narration", type=Path, nargs="?")
    verify_cli.add_argument("--silent-frames", type=int)
    args = cli.parse_args()
    try:
        if args.command == "probe":
            inspect(args.media, args.pauses)
        else:
            if (args.narration is None) == (args.silent_frames is None):
                verify_cli.error("Supply either narration or --silent-frames.")
            verify(args.video, args.narration, args.silent_frames)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(getattr(error, "stderr", None) or str(error))


if __name__ == "__main__":
    main()
