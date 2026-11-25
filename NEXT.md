# Next move

**Next:** captions (subtitles) on the vertical clips. Needs a speech-to-text tool that gives words with timings: explain what it does and ask before installing anything. Also useful later for cutting "um"s.

Clips made and checked by the user (2026-11-25), from `weapons 27 - tight.mp4` with `cut_clips.py`:
- `weapons 27 - tight - hypersonic.mp4`: 0:28-0:56, 28.6 s
- `weapons 27 - tight - 911.mp4`: 1:02-1:48, 46.6 s (not yet made vertical)

Vertical (`make_vertical.py`, uses OpenCV 4.x, installed with pip; v5 has no face finder):
- `python make_vertical.py "clip.mp4" --mode face` or `--mode blur`
- User compared both on the hypersonic clip and chose **face**. It wobbles a little sometimes; fine for now. Tuning knob: `--smooth` (default 0.12).
- Still to do: run face mode on the 9/11 clip.

## Where I stopped (2026-11-25)
- Wrote `cut_silence.py`: finds the quiet gaps with ffmpeg and makes a new "- tight" copy with them cut out.
- First cut, default settings (-30 dB, 0.5 s, no padding): 19 gaps cut, 3:04 → 2:48 (168.5 s). Picture and sound stay in sync.
- Original `weapons 27.mp4` checked: unchanged.

## Order of moves (replaces the old list in clip-tool-plan.md)
1. ~~Cut silent gaps~~ ✓ done 2026-11-25
2. ~~Tune the settings~~ skipped: the first cut looked good (user said so, 2026-11-25)
2b. ~~Cut two topic clips~~ ✓ done 2026-11-25
2c. ~~Make clips vertical with face tracking~~ ✓ hypersonic done; 9/11 still to run
2d. Captions (needs a transcript tool; explain it before installing) ← **next**
2e. Polish ideas: even out loudness, short title at the top, simple 'make all clips' command
3. Transcript with word timings → cut "um"s and "uh"s
4. Cut stutters and repeated words
5. Pick out the best moments
