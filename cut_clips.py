"""Cut one clip out of a video, made from one or more time ranges joined together.

Makes a NEW file next to the video, named "<video name> - <clip name>.mp4".
The video you give it is never changed.

Run it like this (one clip per run):
    python cut_clips.py "weapons 27 - tight.mp4" --name hypersonic --range 0:20-1:10 --range 2:05-2:30

- --name   what to call the clip (used in the new file name)
- --range  start-end of a part to keep, as m:ss (or seconds). Use it as many times as you like;
           the parts are joined together in time order.
- --pad    extra seconds added before and after each range so it doesn't start/stop abruptly (default 0.3)
"""

import argparse
import subprocess
import sys
from pathlib import Path


def to_seconds(text):
    """Turn '1:05' or '65' into 65.0."""
    parts = [float(x) for x in text.split(":")]
    secs = 0.0
    for p in parts:
        secs = secs * 60 + p
    return secs


def video_length(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def main():
    p = argparse.ArgumentParser(description="Cut a clip from time ranges.")
    p.add_argument("video")
    p.add_argument("--name", required=True, help="name for the clip, e.g. hypersonic")
    p.add_argument("--range", action="append", required=True, dest="ranges",
                   help="start-end, e.g. 0:20-1:10 (can be repeated)")
    p.add_argument("--pad", type=float, default=0.3, help="seconds added each side of every range (default 0.3)")
    args = p.parse_args()

    src = Path(args.video)
    if not src.exists():
        sys.exit(f"Can't find {src}")
    total = video_length(src)

    keep = []
    for r in args.ranges:
        a, b = r.split("-")
        start = max(to_seconds(a) - args.pad, 0.0)
        end = min(to_seconds(b) + args.pad, total)
        if end <= start:
            sys.exit(f"Range {r} is empty or past the end of the video ({total:.0f} s)")
        keep.append((start, end))
    keep.sort()

    # If padded ranges touch or overlap, merge them so nothing plays twice.
    merged = [keep[0]]
    for s, e in keep[1:]:
        if s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))

    dst = src.with_name(f"{src.stem} - {args.name}{src.suffix}")
    if dst.resolve() == src.resolve():
        sys.exit("Output would overwrite the original - stopping.")

    expected = sum(e - s for s, e in merged)
    print(f"Parts kept: {len(merged)}, expected length: {expected:.1f} s")

    pick = "+".join(f"between(t,{s:.3f},{e:.3f})" for s, e in merged)
    filters = (
        f"[0:v]select='{pick}',setpts=N/FRAME_RATE/TB[v];"
        f"[0:a]aselect='{pick}',asetpts=N/SR/TB[a]"
    )
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y",
         "-i", str(src), "-filter_complex", filters,
         "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "fast", "-crf", "20",
         "-c:a", "aac", "-b:a", "160k", str(dst)],
        check=True,
    )
    print(f"Done: {dst.name} ({video_length(dst):.1f} s)")


if __name__ == "__main__":
    main()
