---
name: techyrajput-remotion-explainer
description: Produce complete, narrated TechyRajput Instagram Reels and YouTube Shorts with Remotion from a topic, reference style, script, and voice-over. Use for new episodes, motion-graphics explainers, matching an attached reference, or exporting a vertical MP4, cover and editable source.
---

# Produce a TechyRajput explainer

## Collect the inputs

1. Use the user's request, attachments and explicitly named prior episode as inputs. Only use an old recording when it matches the current episode or the user explicitly selects it. Check for the **topic or episode**, **visual reference or style direction**, **narration script**, and **voice-over recording**.
2. If any are unresolved, ask for just those in one message. Offer to draft the script, reuse the last episode's style, or accept a style description. For missing audio, offer to wait for a WAV/MP3, use an explicitly approved synthetic read if available, or proceed with a timed silent draft if the user chooses. Do not re-ask for supplied items. Treat the user naming a previous style or requesting an original style as a complete visual brief.
3. Default to TechyRajput, Instagram Reels and YouTube Shorts, 1080 × 1920, 30 fps, Hinglish narration, English on-screen captions and an H.264/AAC MP4. Preserve a supplied cover headline and any explicitly requested specs. Use the real source narration length when provided, without trimming spoken content. No confirmation step is needed after all required inputs are resolved.

## Build and render

1. Load the available Remotion create, animation, caption and render guidance. Use [the production notes](references/production.md) for reference analysis, alignment and QA. Run `python3 scripts/media.py probe /path/to/media` for measurable duration and video geometry. Pass `--pauses` for a narration WAV/MP3 if word-level alignment is unavailable.
2. Inspect accessible reference media before animating. If the user named a prior style without accessible media, apply an existing style profile or disclose the limitation. For original visual direction, document the design choices as such. Produce a reusable `REFERENCE-STYLE.md` based on the media you could inspect. Treat the reference as visual direction and use original graphics and branding. Keep user files private and local to the task unless upload is authorized.
3. Preserve the spoken script in `script.json`. Use `timing.json` for the fps, selected audio file, duration in frames, contiguous scene boundaries and line-level English caption cues. Prefer reliable alignment for the supplied languages when available. Otherwise estimate phrase onsets from the recording and script, and disclose the timing method. For an explicitly selected silent draft, set audio to null, estimate a reading pace from the script, and keep the English cues and graphics on that timing.
4. Implement original scenes in React, TypeScript and Remotion. Use a separate component for each substantial scene, a reusable stage and animation primitives, deterministic frame-driven SVG, interpolation, springs and animated sequences. Match each visual beat to the voice-over. Keep the main idea legible in the opening three seconds. Close on the main takeaway or a supplied next-episode hook. Avoid filler panels and excessive text.
5. Start Studio when available. Type-check, inspect renders from across the timeline, and render the complete MP4. Verify the result against the frame count, resolution and intended audio. Use `python3 scripts/media.py verify /path/to/output.mp4 /path/to/voiceover.wav` for a narrated reel or `python3 scripts/media.py verify /path/to/output.mp4 --silent-frames FRAME_COUNT` for a silent draft. Check in both cases that scene and cue ranges fit the timeline. Fix recoverable build or render issues. Packaging source alone is the fallback when rendering is genuinely unavailable.

## Deliver

Provide the MP4, a vertical cover PNG if a cover is supplied or requested, and an editable source ZIP with lockfile, scenes, components, necessary assets, `script.json`, `timing.json`, the style profile and exact commands. Omit dependency folders, temporary files and reference copies from the ZIP. Save deliverables using the current workspace's supported persistent-file route, verify the save, and link the actual files. Disclose any unresolved alignment or reference-access limitations. A narrated video and an estimated-timing silent draft are different deliverables.
