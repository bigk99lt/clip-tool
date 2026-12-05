# Clip Tool - workflow notes

Saved 2026-12-05 from a phone session while the desktop was down. This is the "start here" file if you are picking the project up on another device. See also `NEXT.md` and `clip-tool-plan.md`.

## Status
- Desktop broken; laptop charger arriving mid-week (Dec 7-11). Clip-making waits for the laptop (download, cut and caption all happened there).
- The Claude cloud session cannot reach YouTube (network allowlist, change was declined). Short clips (<= 30 MB) can be attached in the chat.
- Social Media Justice (SMJ) campaign is no longer active. Only finish posting the remaining clips.
- Active campaigns: **Rex** (GTA 6 sound) and **Foltyn** (GTA 6 clipper), both through Content Rewards.

## Posting schedule (target US audience; times are Oslo)
- Rex: about 18:00-19:00, TikTok and Instagram Reels.
- Foltyn: about 22:00-23:00.
- After posting, submit the link on Content Rewards right away.
- Google Calendar has a reminder for each clip (15 min before and at start).
- Each clip lives in the Google Drive folder "Clipping Tool" as `<name>.mp4` plus `<name> caption.txt`.

## Clip format (measured from finished clips)
- 1080x1920, 60 fps, h264 + aac, 25-35 seconds.
- Framed gameplay in the middle (Foltyn clips also show the streamer facecam inside the frame), blurred zoomed copy of the picture filling the top and bottom. This matches `make_vertical.py --mode blur`.
- Top text in the first 2 seconds. Foltyn: white card with one green keyword ("ARRESTED FOR A CAR CRASH IN GTA 6"). Rex: bold two-line hook with the second line green.
- Foltyn: word-by-word captions at the bottom, current word green. Rex: no bottom captions.
- Rex: the official song is added inside TikTok/Instagram when posting, not baked into the file.

## Rex campaign rules (RexxLife Raj - "Handful of Diamond Rings" x GTA 6)
- $1.50 per 1,000 views, min payout $3, max $75 per clip. TikTok and Instagram Reels only.
- 10-60 s (15-30 best). Vertical 9:16, 1080p+, no watermarks from other apps.
- Text hook in the first 2 seconds. Something happening the whole clip (no calm driving, menus, maps, loading screens).
- GTA 6 gameplay only: no cutscenes, story dialogue, endings, leaked footage, GTA 5 / Online, AI/modded/fake footage, streamer or facecam clips, scenery/outfit/glitch/meme edits.
- Action clips: action in the first 2 s; police clips must show the wanted stars. Absurd clips: need a clear payoff.
- Sound: official sound only, full volume, start at 0:09 or 0:26. No talking. Game sound effects OK if quieter than the song. Mute the in-game radio.
- Required caption text: `Song: Handful of Diamond Rings by @rexxliferaj`
- Public account, likes/comments on, no bought views, clip stays up 30 days.

## Foltyn campaign rules
- Source: only NEW GTA 6 videos on Foltyn's YouTube channel (no GTA 5).
- Tag Foltyn in the FIRST LINE of every post (TikTok @klfoltyn, Instagram @realfoltyn, YouTube @FoltynFamily).
- Minimum 0.75% engagement to be approved. Tier 1 audience required.
- No negativity toward Foltyn. No story share or collab post. Do not post to low-engagement accounts.
- No external logos (stake, rainbet, kalshi, etc.). Review provided footage for cursing and hide logos.
- No reposting the same clip, no low-effort submissions, no stealing clips or captions (including rewording). Quality over quantity.

## What the code does today
- `cut_silence.py`: removes quiet gaps -> "<name> - tight.mp4".
- `cut_clips.py`: cuts a clip from one or more `--range start-end` parts.
- `make_vertical.py`: `--mode blur` or `--mode face` (OpenCV face follow).

## Still missing for these campaigns
- Title/hook card on top (white card with green keyword; bold two-line hook for Rex).
- Word-by-word colored captions (needs speech-to-text; ask before installing anything).
- The framed 1080p/60 fps layout (framed box over the blurred fill).
- A caption `.txt` generator (hook, required tag/song line, hashtags).

## Open issue
- The desktop was meant to push after every change but the last push before this note was Nov 25. Check the desktop's sync/hook/editor setting when it is back.
