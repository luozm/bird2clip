#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["ultralytics==8.4.156", "torch==2.8.0", "torchvision==0.23.0", "numpy>=1.26", "pillow>=10"]
# ///
"""Open up a dark bird without brightening the rest of the picture.

  uv run shadows.py WORK/landing.mp4 -o WORK/landing_open.mp4

For a video, or a burst exported without --develop (which does this better, on the RAW). A soft
ellipse around the bird, as a radial filter is drawn, follows it smoothly; inside it the dark mids
rise, blacks stay down and local contrast grows, on the bird and the dark tones just around it,
so there is no edge around the bird. Light feathers, sky and the rest stay as they are. Where the
bird is not found for a few frames the lift fades out and back in, so nothing flashes. Run it on the
framed clip, before the grade. Sound is copied.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _birdlight import ellipse, fade, lift, tracked  # noqa: E402
from detect import fail, find, load  # noqa: E402

import cv2  # noqa: E402  (comes with ultralytics)
import numpy as np  # noqa: E402


def frames(path: str, pix: str, size: int):
    # follow.py's clips are full range, others limited: the luma arithmetic below needs one
    view = ["-vf", "scale=out_range=tv,format=yuv420p"] if pix == "yuv420p" else []
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough",
                             *view, "-f", "rawvideo", "-pix_fmt", pix, "-"], stdout=subprocess.PIPE)
    while len(buf := proc.stdout.read(size)) == size:
        yield np.frombuffer(buf, np.uint8)
    if proc.wait() != 0:
        fail(f"ffmpeg could not read all of {path}", 1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--amount", type=float, default=0.7, help="0.4 gentle, 0.7 default, 1 as far as develop.py goes (more noise)")
    ap.add_argument("--quality", type=int, default=12, help="CRF of the encode (default 12: an intermediate for grading)")
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    t0 = time.time()
    out = Path(a.output)
    if out.resolve() == Path(a.input).resolve():
        fail("the output would replace the input")
    if out.exists() and not a.overwrite:
        fail(f"{out} exists (add --overwrite)")
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                         "stream=width,height,r_frame_rate,color_space,color_transfer,color_primaries", "-of", "json", a.input],
                        capture_output=True, text=True)
    if pr.returncode != 0:
        fail(f"ffprobe could not read {a.input}")
    info = json.loads(pr.stdout)["streams"][0]
    W, H = info["width"], info["height"]
    if W % 2 or H % 2:
        fail(f"{W}x{H} is not even in both directions")

    det = load()
    boxes, last = [], None
    for f in frames(a.input, "bgr24", W * H * 3):
        x = find(det, f.reshape(H, W, 3).copy(), last, 1024, 0.15)
        if x is None:
            boxes.append(None)
            continue
        b = x["box"]
        last = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        boxes.append((b[0] * W, b[1] * H, b[2] * W, b[3] * H))
    n = len(boxes)
    found = np.array([b is not None for b in boxes], float)
    if found.sum() < max(1, n // 2):
        fail(f"the bird was found in only {int(found.sum())} of {n} frames")
    strength = fade([b is not None for b in boxes])
    boxes = tracked(boxes)

    tags = [f"{x264}={info[key]}" for key, x264 in (("color_space", "colormatrix"), ("color_transfer", "transfer"),
                                                    ("color_primaries", "colorprim")) if info.get(key) not in (None, "unknown", "reserved")]
    tags = ["-x264-params", ":".join(tags)] if tags else []
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}",
                            "-color_range", "tv", "-r", info["r_frame_rate"], "-i", "-", "-i", a.input, "-map", "0:v", "-map", "1:a?", "-c:a", "copy",
                            "-c:v", "libx264", "-preset", "medium", "-crf", str(a.quality), "-pix_fmt", "yuv420p", "-color_range", "tv", *tags,
                            "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    before, after = [], []
    size = 2.0 if W >= 2400 else 1.0 if W >= 1800 else .75      # a framed clip is already shrunk
    for i, f in enumerate(frames(a.input, "yuv420p", W * H * 3 // 2)):
        f = f.copy()
        if strength[i] > 0:
            Y = f[:W * H].reshape(H, W)
            y = np.clip((Y.astype(np.float32) - 16) / 219, 0, 1)
            (y0, y1, x0, x1), o = ellipse(boxes[i], W, H)
            new = y.copy()
            p = y[y0:y1, x0:x1]
            new[y0:y1, x0:x1] = p + (lift(np.repeat(p[..., None], 3, 2), o, scale=size)[..., 0] - p) * a.amount * strength[i]
            core = np.zeros_like(y, bool)
            bx = [int(v) for v in boxes[i]]
            core[max(0, bx[1]):bx[3], max(0, bx[0]):bx[2]] = True
            core &= y < .3                        # the dark bird, roughly: its box's dark pixels
            if core.any():
                before.append(float(np.median(y[core])))
                after.append(float(np.median(new[core])))
            touched = np.abs(new - y) > .002
            Y[touched] = np.clip(np.rint(16 + 219 * new[touched]), 16, 235)
            gc = cv2.resize((new + .01) / (y + .01), (W // 2, H // 2), interpolation=cv2.INTER_AREA)
            for k in (0, 1):                      # colour goes up with the light, so it stays the same colour
                c = f[W * H + k * (W * H // 4):W * H + (k + 1) * (W * H // 4)].reshape(H // 2, W // 2)
                t = gc > 1.01
                c[t] = np.clip(np.rint(128 + (c[t].astype(np.float32) - 128) * np.minimum(gc[t], 3)), 16, 240)
        enc.stdin.write(f.tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        fail("ffmpeg could not write the clip", 1)
    print(f"bird found in {int(found.sum())}/{n} frames; the dark of its box, median tone {255 * np.mean(before):.0f} -> "
          f"{255 * np.mean(after):.0f} of 255; {time.time() - t0:.0f} s -> {out}")


if __name__ == "__main__":
    main()
