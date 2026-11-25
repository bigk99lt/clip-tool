"""Turn a wide video into a vertical (1080x1920) one.

Makes a NEW file next to the original. The original is never changed.

Run it like this:
    python make_vertical.py "clip.mp4" --mode blur    -> "clip - vertical blur.mp4"
    python make_vertical.py "clip.mp4" --mode face    -> "clip - vertical face.mp4"

Mode "blur": the whole picture sits in the middle, and the empty space above
             and below is filled with a blurred, zoomed-in copy of the picture.
Mode "face": a tall crop follows the speaker's face. When the camera cuts to
             another person, the crop jumps to them straight away.
"""

import argparse
import subprocess
import sys
from pathlib import Path

W, H = 1080, 1920


def run_ffmpeg(args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-stats", "-y"] + args, check=True)


def make_blur(src, dst, blur):
    filters = (
        f"[0:v]split[a][b];"
        # background: zoom to fill the tall frame, cut off the extra, blur it
        f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
        f"boxblur={blur}:3[bg];"
        # foreground: whole picture fitted to the width, centred on top
        f"[b]scale={W}:-2[fg];"
        f"[bg][fg]overlay=(W-w)/2:(H-h)/2[v]"
    )
    run_ffmpeg(["-i", str(src), "-filter_complex", filters, "-map", "[v]", "-map", "0:a",
                "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-c:a", "copy", str(dst)])


def make_face(src, dst, smooth):
    import cv2  # only needed for this mode

    cap = cv2.VideoCapture(str(src))
    fps = cap.get(cv2.CAP_PROP_FPS)
    vw = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    vh = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    crop_w = round(vh * 9 / 16)  # full-height crop, 9:16 shape

    front = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    side = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
    scale = 960 / vw  # look for faces on a smaller picture: faster

    def find_face_x(frame):
        """Return the x position (in full-size pixels) of the biggest face, or None."""
        small = cv2.cvtColor(cv2.resize(frame, (960, round(vh * scale))), cv2.COLOR_BGR2GRAY)
        faces = list(front.detectMultiScale(small, 1.1, 5, minSize=(60, 60)))
        faces += list(side.detectMultiScale(small, 1.1, 5, minSize=(60, 60)))
        if not faces:
            return None
        x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
        return (x + w / 2) / scale

    ff = subprocess.Popen(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
         "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
         "-i", str(src), "-map", "0:v", "-map", "1:a", "-shortest",
         "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(dst)],
        stdin=subprocess.PIPE,
    )

    cx = target = vw / 2  # where the crop is, and where it wants to be
    prev_small = None
    n = 0
    cuts = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        # Did the camera cut to a different shot? (picture suddenly very different)
        tiny = cv2.cvtColor(cv2.resize(frame, (64, 36)), cv2.COLOR_BGR2GRAY)
        is_cut = prev_small is not None and cv2.absdiff(tiny, prev_small).mean() > 25
        prev_small = tiny

        if is_cut or n % 3 == 0:
            found = find_face_x(frame)
            if found is not None:
                target = found
        if is_cut:
            cx = target  # jump straight to the new speaker
            cuts += 1
        elif abs(target - cx) > 30:  # ignore tiny wobbles
            cx += (target - cx) * smooth

        left = int(min(max(cx - crop_w / 2, 0), vw - crop_w))
        out = cv2.resize(frame[:, left:left + crop_w], (W, H), interpolation=cv2.INTER_CUBIC)
        ff.stdin.write(out.tobytes())
        n += 1

    ff.stdin.close()
    ff.wait()
    print(f"Frames: {n}, camera cuts noticed: {cuts}")


def main():
    p = argparse.ArgumentParser(description="Make a video vertical.")
    p.add_argument("video")
    p.add_argument("--mode", choices=["blur", "face"], default="blur")
    p.add_argument("--blur", type=int, default=30, help="blur mode: how strong the background blur is (default 30)")
    p.add_argument("--smooth", type=float, default=0.12,
                   help="face mode: how fast the crop follows the face, 0.02 slow ... 0.5 fast (default 0.12)")
    args = p.parse_args()

    src = Path(args.video)
    if not src.exists():
        sys.exit(f"Can't find {src}")
    dst = src.with_name(f"{src.stem} - vertical {args.mode}{src.suffix}")

    if args.mode == "blur":
        make_blur(src, dst, args.blur)
    else:
        make_face(src, dst, args.smooth)
    print(f"Done: {dst.name}")


if __name__ == "__main__":
    main()
