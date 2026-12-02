# Production notes

## References and a series look

Use FFprobe to identify source streams, dimensions and duration. Sample reference videos every few seconds to see the main layouts and around four frames per second across representative animation changes. If available, inspect contiguous shots at playback speed for easing and pacing. Log observable motion, transitions and changes in framing, and flag interpretations such as exact curves or camera behavior. State explicitly when only stills or visual samples were inspected. Capture palette, typography, composition, diagrams, object motion, captions and the way each scene releases information. Use only reference assets the user asks to reuse and has authorized. Otherwise draw new icons, illustrations and environments.

When the user requests the Day 1/2 series look, use cream with cobalt and soft lavender for everyday examples, mint and white for a resolved user-facing result, and navy with amber for internal decisions. Keep coral for failure and green for success. Keep a compact brand and episode masthead, heavy condensed headlines, one diagram focal area, and a consistent lower caption region. Use short entrances, drawn arrows, moving signals, state changes and readable holds. For other references, adapt the stage and pacing to that style instead.

## Narration and motion

Identify sentence and phrase onsets before locking animation. If no suitable forced alignment is available, map the script against silence boundaries and manually inspect ambiguous sections. Treat pause locations as evidence, not as recognized words. Keep the original recording and use the ceiling of the source duration multiplied by FPS to preserve the end. Put final frames on an active scene. Recheck the last voiced phrase and caption.

Translate into natural short English caption phrases. Keep them to one or two lines and highlight the phrase's key term. Time each entrance, meter, result or decision to its own spoken beat. Scene windows can begin just before a phrase. Captions may hold briefly across pauses. Version the timing data with the project so users can adjust cues. Put captions and animation in the same scene timeline to preserve sync under editing.

## Verify final files

Render representative frames early, including a frame near each transition, the longest caption, the most populated diagram and the final frame. Check at a scaled phone view for clipping, overlap, legibility, and safe areas. In a 1080 × 1920 composition start with roughly 90–100 px at left, 130–145 px at right when the platform shows control buttons, and about 225 px clear at top and 280 px at bottom for text. Adjust according to the actual target safe-area overlays and preserve all essential text. Use the main composition and separately registered scenes in Studio. Compare encoded and source audio after decoding when possible. If the source includes a nonintegral frame count, report the source length and the small frame/audio packet rounding in the artifact if relevant.
