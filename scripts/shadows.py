#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["ultralytics==8.4.156", "torch==2.8.0", "torchvision==0.23.0", "numpy>=1.26", "pillow>=10"]
# ///
"""Open up a dark bird without brightening the rest of the picture.

  uv run shadows.py WORK/landing.mp4 -o WORK/landing_open.mp4
  uv run shadows.py --measure WORK/check/measure.json   # the check: a burst's camera JPEGs, measured

For a video, or a burst exported without --develop (which does this better, on the RAW). How far is
measured once per clip, by the same rule as develop.py: the smallest lift that brings the bird's
dark tones to 45 of 255, more for a backlit wing; a bird whose dark tones are there already is left
as it is (the clip is copied). --amount scales that lift (1 the default, 0.5 softer). A soft
ellipse around the bird, as a radial filter is drawn, follows it smoothly; inside it the dark mids
rise, blacks stay down and local contrast grows, on the bird and the dark tones just around it,
so there is no edge around the bird. Light feathers, sky and the rest stay as they are. Where the
bird is not found for a few frames the lift fades out and back in, so nothing flashes. Run it on the
framed clip, before the grade. Sound is copied.

--measure is for a burst's check: JSON {pictures, boxes} (the camera's JPEGs, stood up, and the bird's
box in each, shares of the picture), up to four of them read at full size; it prints JSON {noise,
lift, source, why}: the pictures' noise (of 255, _birdlight.noise), the lift this rule would give them,
and the source to make them from by default: the camera's JPEGs where they are clean and the bird
needs at most the least lift (why "clean"), else the RAW (why "noise" or "dark").
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

from _birdlight import AMOUNTS, FLOOR, TARGET, ellipse, fade, focus, lift, noise, tracked  # noqa: E402
from detect import fail, find, load  # noqa: E402

import cv2  # noqa: E402  (comes with ultralytics)
import numpy as np  # noqa: E402

SAMPLES = 8                                       # frames measured to choose the lift
NOISY = 0.5     # of 255: a burst's camera JPEGs noisier than this are made from the RAW. At 1.45 their grain made a clip 2.6x bigger
                # (ISO 2000), grainy at 6.1-6.3 (ISO 12800-25600) (lessons.md)


def how_far(pics: list, size: float) -> tuple[float, float | None]:
    """(the lift for the whole clip, the bird's dark tones before, 0..1): per sampled frame the
    smallest amount that brings the bird's in-focus dark tones to TARGET, 0 where they are there
    already; the median over the frames, so the clip cannot flicker."""
    need, tones = [], []
    for y, box in pics:
        (y0, y1, x0, x1), m = ellipse(box, y.shape[1], y.shape[0])
        p = y[y0:y1, x0:x1]
        core = (m > .9) & (focus(p, size) > .5) & (p < .42)
        if core.sum() < 200:
            continue
        base = float(np.median(p[core]))
        tones.append(base)
        p3 = np.repeat(p[..., None], 3, 2)
        need.append(0.0 if base >= TARGET else next(
            (a for a in AMOUNTS if np.median(lift(p3, m, amount=a, floor=FLOOR, scale=size)[..., 0][core]) >= TARGET),
            AMOUNTS[-1]))
    return (float(np.median(need)) if need else 0.0), (float(np.median(tones)) if tones else None)


def measure(job: dict) -> dict:
    """A burst's camera JPEGs: their noise and how far the bird would be lifted (how_far, at camera pixels)."""
    have = [(p, b) for p, b in zip(job["pictures"], job["boxes"]) if b]
    pick = sorted({round(k * (len(have) - 1) / 3) for k in range(4)})
    noises, pics = [], []
    for p, b in (have[i] for i in pick if have):
        img = cv2.imread(p, cv2.IMREAD_COLOR)
        if img is None:
            continue
        H, W = img.shape[:2]
        y = (img[..., ::-1].astype(np.float32) / 255) @ np.array([.2126, .7152, .0722], np.float32)
        noises.append(noise(y))
        pics.append((y, (b[0] * W, b[1] * H, b[2] * W, b[3] * H)))
    amount, _ = how_far(pics, 1.0)
    n = float(np.median(noises)) if noises else None
    # the camera's JPEGs are sharper than the RAW developed (its detail goes back only in part, lessons.md):
    # taken where they are clean and the bird needs at most the least lift; else the RAW, denoised, its dark tones deep
    why = "noise" if n is None or n >= NOISY else "dark" if amount > AMOUNTS[0] else "clean"
    return dict(noise=None if n is None else round(n, 2), lift=amount, source="jpeg" if why == "clean" else "raw", why=why)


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
    ap.add_argument("input", nargs="?")
    ap.add_argument("-o", "--output")
    ap.add_argument("--measure", help="a burst's check: JSON {pictures, boxes}; prints {noise, lift}")
    ap.add_argument("--amount", type=float, default=1.0, help="how much of the measured lift: 1 (default), 0.5 softer")
    ap.add_argument("--quality", type=int, default=12, help="CRF of the encode (default 12: an intermediate for grading)")
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    if a.measure:
        print(json.dumps(measure(json.loads(Path(a.measure).read_text()))))
        return
    if not a.input or not a.output:
        ap.error("give INPUT and -o")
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

    size = 2.0 if W >= 2400 else 1.0 if W >= 1800 else .75      # a framed clip is already shrunk
    det = load()
    n_all = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                                "stream=nb_read_packets", "-of", "csv=p=0", a.input], capture_output=True, text=True).stdout.split(",")[0])
    pick = {round(k * (n_all - 1) / (SAMPLES - 1)) for k in range(SAMPLES)}
    pics = []
    for i, f in enumerate(frames(a.input, "bgr24", W * H * 3)):
        if i in pick:
            img = f.reshape(H, W, 3).copy()
            x = find(det, img, None, 1024, 0.15)
            if x:
                b = x["box"]
                y = (img[..., ::-1].astype(np.float32) / 255) @ np.array([.2126, .7152, .0722], np.float32)
                pics.append((y, (b[0] * W, b[1] * H, b[2] * W, b[3] * H)))
    amount, tone = how_far(pics, size)
    if amount == 0:
        shutil.copyfile(a.input, out)
        said = f"its dark tones {255 * tone:.0f} of 255" if tone is not None else "not found clearly enough to judge"
        print(f"the bird is not dark ({said}): left as it is; {time.time() - t0:.0f} s -> {out}")
        return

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
    for i, f in enumerate(frames(a.input, "yuv420p", W * H * 3 // 2)):
        f = f.copy()
        if strength[i] > 0:
            Y = f[:W * H].reshape(H, W)
            y = np.clip((Y.astype(np.float32) - 16) / 219, 0, 1)
            (y0, y1, x0, x1), o = ellipse(boxes[i], W, H)
            new = y.copy()
            p = y[y0:y1, x0:x1]
            new[y0:y1, x0:x1] = p + (lift(np.repeat(p[..., None], 3, 2), o, amount=amount, floor=FLOOR, scale=size)[..., 0] - p) \
                * a.amount * strength[i]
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
    print(f"bird lift {amount:.1f}; bird found in {int(found.sum())}/{n} frames; the dark of its box, median tone {255 * np.mean(before):.0f} -> "
          f"{255 * np.mean(after):.0f} of 255; {time.time() - t0:.0f} s -> {out}")


if __name__ == "__main__":
    main()
