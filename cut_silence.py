"""Cut the quiet gaps out of a video.

Makes a NEW file next to the original, named "<name> - tight.mp4".
The original video is never changed.

Run it like this:
    python cut_silence.py "weapons 27.mp4"

Settings you can change (handy for tuning):
    --quiet -30     how quiet counts as "silence", in dB (lower number = must be quieter)
    --min-gap 0.5   how long a quiet bit must last (seconds) before it gets cut
    --pad 0         seconds of quiet to keep at each side of a cut (makes cuts feel less sudden)

Example: python cut_silence.py "weapons 27.mp4" --quiet -35 --min-gap 0.7 --pad 0.1
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path


def video_length(path):
    """Ask ffprobe how long the video is, in seconds."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def find_quiet_gaps(path, quiet_db, min_gap):
    """Listen to the audio and return a list of (start, end) quiet gaps."""
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path),
         "-af", f"silencedetect=noise={quiet_db}dB:d={min_gap}",
         "-f", "null", "-"],
        capture_output=True, text=True,
    )
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", out.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out.stderr)]
    # If the video ends while it is still quiet, there is no "end" line for the last gap.
    while len(ends) < len(starts):
        ends.append(None)
    return list(zip(starts, ends))


def parts_to_keep(gaps, total, pad):
    """Turn the list of quiet gaps into the list of bits we keep."""
    keep = []
    pos = 0.0
    for start, end in gaps:
        end = total if end is None else end
        cut_from = max(start + pad, 0.0)
        cut_to = min(end - pad, total)
        if cut_to <= cut_from:  # padding ate the whole gap, nothing to cut
            continue
        if cut_from > pos:
            keep.append((pos, cut_from))
        pos = cut_to
    if pos < total:
        keep.append((pos, total))
    return keep


def main():
    p = argparse.ArgumentParser(description="Cut quiet gaps out of a video.")
    p.add_argument("video", help="the video to tighten")
    p.add_argument("--quiet", type=float, default=-30, help="silence level in dB (default -30)")
    p.add_argument("--min-gap", type=float, default=0.5, help="shortest gap to cut, seconds (default 0.5)")
    p.add_argument("--pad", type=float, default=0.0, help="quiet to keep each side of a cut, seconds (default 0)")
    args = p.parse_args()

    src = Path(args.video)
    if not src.exists():
        sys.exit(f"Can't find {src}")
    dst = src.with_name(f"{src.stem} - tight{src.suffix}")
    if dst.resolve() == src.resolve():
        sys.exit("Output would overwrite the original - stopping.")

    total = video_length(src)
    gaps = find_quiet_gaps(src, args.quiet, args.min_gap)
    keep = parts_to_keep(gaps, total, args.pad)
    new_total = sum(b - a for a, b in keep)

    print(f"Original length: {total:.1f} s")
    print(f"Quiet gaps found: {len(gaps)}")
    print(f"Expected new length: {new_total:.1f} s (cutting {total - new_total:.1f} s)")

    # Keep only the chosen bits of picture and sound, then close up the holes.
    pick = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in keep)
    filters = (
        f"[0:v]select='{pick}',setpts=N/FRAME_RATE/TB[v];"
        f"[0:a]aselect='{pick}',asetpts=N/SR/TB[a]"
    )
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y",
         "-i", str(src), "-filter_complex", filters,
         "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "fast", "-crf", "20",
         "-c:a", "aac", "-b:a", "160k",
         str(dst)],
        check=True,
    )
    print(f"Done: {dst.name} ({video_length(dst):.1f} s)")


if __name__ == "__main__":
    main()
