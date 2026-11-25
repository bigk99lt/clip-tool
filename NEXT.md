# Next move

**Next:** watch `weapons 27 - tight.mp4` and say how it feels: too choppy, or not tight enough? Then tune the settings and make it again.

How to remake it with different settings (it overwrites the old tight file, never the original):

    python cut_silence.py "weapons 27.mp4" --quiet -30 --min-gap 0.5 --pad 0

- `--quiet`: how quiet counts as silence (dB). Lower, e.g. -35, means fewer bits count as quiet.
- `--min-gap`: shortest pause that gets cut (seconds). Higher, e.g. 0.8, keeps short natural pauses.
- `--pad`: quiet kept at each side of a cut (seconds). e.g. 0.1 makes cuts feel less sudden.

## Where I stopped (2026-11-25)
- Wrote `cut_silence.py`: finds the quiet gaps with ffmpeg and makes a new "- tight" copy with them cut out.
- First cut, default settings (-30 dB, 0.5 s, no padding): 19 gaps cut, 3:04 → 2:48 (168.5 s). Picture and sound stay in sync.
- Original `weapons 27.mp4` checked: unchanged.

## Order of moves (replaces the old list in clip-tool-plan.md)
1. ~~Cut silent gaps~~ ✓ done 2026-11-25
2. Tune the settings (how quiet, how long a pause, padding) ← **next**
3. Transcript with word timings → cut "um"s and "uh"s
4. Cut stutters and repeated words
5. Pick out the best moments
