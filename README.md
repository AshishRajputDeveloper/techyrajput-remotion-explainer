# techyrajput-remotion-explainer
This is the graphics motion creation skill that can be used to generate the video from the reference style.

## Create your first TechyRajput Reel

Turn a recorded explanation into a vertical video for Instagram Reels or YouTube Shorts. The default export is a 1080 × 1920 MP4 at 30 fps, with Hinglish narration and English captions. The recording sets the running time.

### 1. Open the skill in Codex

If you already have this repository, open its folder as your Codex workspace. For a fresh copy, run these commands in PowerShell and open the resulting folder in Codex.

```powershell
git clone https://github.com/AshishRajputDeveloper/techyrajput-remotion-explainer.git
cd techyrajput-remotion-explainer
```

The repository includes the [skill instructions](.agents/skills/techyrajput-remotion-explainer/SKILL.md). If the skill is already installed in your Codex workspace, go straight to step 2.

### 2. Prepare the episode

| Input | What to provide |
| --- | --- |
| Topic | Give the episode title and the question viewers should be able to answer. |
| Style | Attach a short reference video or frames, name a previous episode’s style, or describe an original look. |
| Script | Paste the final narration. If your recording contains the final script, say to use its spoken words. |
| Voice-over | Attach the WAV or MP3 for this episode. Include a specific cover headline if you have one. |

### 3. Send one production request

Attach the files to the same conversation, then paste this example and change the topic and headline.

```text
Use @techyrajput-remotion-explainer to create my next TechyRajput Reel.
Topic: Why did my AI take 12 seconds to answer?
Cover: WHERE DID THE 12 SECONDS GO?
Use my attached recording as the final Hinglish script and voice-over.
Use the attached video for visual style. Draw an original request timeline.
Time the English captions to my narration and keep the full recording.
Deliver the final MP4, a 9:16 PNG cover and the editable Remotion project ZIP.
Ask for any missing inputs together.
```

If you are still writing, ask for a script draft first. If you want to review the visuals before recording, explicitly request a timed silent draft.

### 4. Review the exports

- **MP4** — Play the opening, a diagram transition and the final spoken line. Check that the caption appears with the phrase it translates.
- **PNG cover** — Preview it at phone size. The headline should still be readable.
- **Editable ZIP** — Extract the project. Its README gives the installation, preview and render commands for that episode. If rendering was unavailable, use those commands to produce the MP4 locally.

### 5. Make a revision

For example, ask: “At the first mention of search, highlight its timeline bar. Keep the same voice-over and export the revised MP4.” To edit manually, use the extracted project’s files:

| File or folder | What to change |
| --- | --- |
| `script.json` | Spoken transcript |
| `timing.json` | Caption cues and scene boundaries |
| `src/` | Scene graphics, text layout and animation |
| `REFERENCE-STYLE.md` | Observed reference details and design choices |

Recording-based phrase timings can be approximate. When a caption lands early or late, adjust its cue in the project. When replacing the voice-over, recalculate the timing and duration before rendering.

### Optional local media checks

With Python 3, FFmpeg and FFprobe installed, run the following from this repository’s root. Replace the example media paths with your own. On Windows, use `python` if the `py` launcher is unavailable.

```powershell
py -3 .agents/skills/techyrajput-remotion-explainer/scripts/media.py probe "voice.wav" --pauses
py -3 .agents/skills/techyrajput-remotion-explainer/scripts/media.py verify "final.mp4" "voice.wav"
```

The [production notes](.agents/skills/techyrajput-remotion-explainer/references/production.md) explain reference sampling, caption alignment and final quality checks.
