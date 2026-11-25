# Next move

**Next:** cut two clips from `weapons 27 - tight.mp4`: one about hypersonic weapons (Russia, China, US), one about 9/11 and the Pentagon. Waiting on the user's start/end times for each topic (rough is fine).

How to make a clip (`cut_clips.py` is written; the original and tight videos are never changed):

    python cut_clips.py "weapons 27 - tight.mp4" --name hypersonic --range 0:20-1:10 --range 2:05-2:30

- `--range start-end` can be repeated; the parts are joined in time order.
- `--pad` adds a little extra at each end (default 0.3 s).

## Where I stopped (2026-11-25)
- Wrote `cut_silence.py`: finds the quiet gaps with ffmpeg and makes a new "- tight" copy with them cut out.
- First cut, default settings (-30 dB, 0.5 s, no padding): 19 gaps cut, 3:04 → 2:48 (168.5 s). Picture and sound stay in sync.
- Original `weapons 27.mp4` checked: unchanged.

## Order of moves (replaces the old list in clip-tool-plan.md)
1. ~~Cut silent gaps~~ ✓ done 2026-11-25
2. ~~Tune the settings~~ skipped: the first cut looked good (user said so, 2026-11-25)
2b. Cut two topic clips from the tight video: hypersonic weapons, and 9/11 / Pentagon ← **next**
3. Transcript with word timings → cut "um"s and "uh"s
4. Cut stutters and repeated words
5. Pick out the best moments
