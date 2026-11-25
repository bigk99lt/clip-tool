# Next move

**Next:** make the two clips vertical (9:16). First look at a frame to see what the Discord recording shows (faces? avatars?), then pick: centre crop, face-follow crop, or blurred-background. Then captions.

Clips made (user checked both, 2026-11-25), from `weapons 27 - tight.mp4` with `cut_clips.py`:
- `weapons 27 - tight - hypersonic.mp4`: 0:28-0:56, 28.6 s
- `weapons 27 - tight - 911.mp4`: 1:02-1:48, 46.6 s

Remake a clip (times are from the tight video): `python cut_clips.py "weapons 27 - tight.mp4" --name hypersonic --range 0:28-0:56`

## Where I stopped (2026-11-25)
- Wrote `cut_silence.py`: finds the quiet gaps with ffmpeg and makes a new "- tight" copy with them cut out.
- First cut, default settings (-30 dB, 0.5 s, no padding): 19 gaps cut, 3:04 → 2:48 (168.5 s). Picture and sound stay in sync.
- Original `weapons 27.mp4` checked: unchanged.

## Order of moves (replaces the old list in clip-tool-plan.md)
1. ~~Cut silent gaps~~ ✓ done 2026-11-25
2. ~~Tune the settings~~ skipped: the first cut looked good (user said so, 2026-11-25)
2b. ~~Cut two topic clips~~ ✓ done 2026-11-25
2c. Make clips vertical (maybe face tracking) ← **next**
2d. Captions (needs a transcript tool; explain it before installing)
2e. Polish ideas: even out loudness, short title at the top, simple 'make all clips' command
3. Transcript with word timings → cut "um"s and "uh"s
4. Cut stutters and repeated words
5. Pick out the best moments
