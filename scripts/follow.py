#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26"]
# ///
"""Frame a bird through a clip with a virtual camera: follow a flying bird smoothly, or hold a
perched one still. Needs the bird's box in every frame (bursts.py export, or detect.py).

  uv run follow.py WORK/b06562/clip.mp4 --boxes WORK/b06562/burst.json --size 1440x1920 --render WORK/landing.mp4
  uv run follow.py WORK/b06613/clip.mp4 --boxes WORK/b06613/burst.json --size 1440x1920 --mode lock --render WORK/perched.mp4

The camera's own motion is measured on the background with the bird masked out. --mode auto
(default) smooths the bird's path through the scene, so the background flows calmly and the
hand's shake is gone, when a second, land-only measurement agrees with the first; where they
disagree (plain sky: the match locks onto nothing) it smooths the bird's place in the frame.
--mode lock holds the scene still with the bird where it sits (a perched bird). --mode pan keeps the
camera's own pan and takes out only its shake (a flock, or a camera panning with the birds): the
window, 0.9 of the photo, moves with the shake alone; --mode fixed is as shot, the photo's middle.
Where the camera's motion cannot be measured (moving water, a flock: the two measurements disagree),
pan falls back to fixed and says so (pan_unmeasured): a wrong measure would make the picture jump.
The point followed is the middle of the bird's outline when the detector gives it (steadier than
the box's: lessons.md). The whole bird is kept
inside the window in every frame; --body instead holds the body in the middle in a smaller window,
as large as can stay centred on it in every frame, a wing tip cut where it must be. The window is
sized from the bird (--bird-share of its width), never smaller than the output unless --body needs
it, so the picture is otherwise only ever scaled down.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

from _frames import Matcher, at_edge, box, centred_room, detail, fail, frames, probe  # noqa: E402

import numpy as np  # noqa: E402

FFMPEG_SKILL = Path(__file__).resolve().parents[1] / "vendor/ffmpeg-skill"


def even(v: float) -> int:
    return int(2 * round(v / 2))


def gauss(a: np.ndarray, sigma: float) -> np.ndarray:
    r = int(3 * sigma)
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    k /= k.sum()
    if len(a) > r:   # odd reflection carries the motion through the ends; plain reflection brakes there
        pad = np.pad(a, ((r, r), (0, 0)), mode="reflect", reflect_type="odd")
    else:
        pad = np.pad(a, ((r, r), (0, 0)), mode="edge")
    return np.stack([np.convolve(pad[:, c], k, mode="valid") for c in range(a.shape[1])], 1)


def keep_in(centre, bx, W, H, SW, SH, C):
    """The least move that keeps the whole bird (plus a margin) in the window, worked in scene
    coordinates: smoothing in the frame would put the hand's shake back into the background."""
    m = 0.04 * W
    lo = np.stack([bx[:, 2] - W / 2 + m, bx[:, 3] - H / 2 + m], 1)
    hi = np.stack([bx[:, 0] + W / 2 - m, bx[:, 1] + H / 2 - m], 1)
    bad = lo > hi
    mid = (lo + hi) / 2
    lo[bad], hi[bad] = mid[bad], mid[bad]
    lo = np.maximum(lo, [W / 2, H / 2]); hi = np.maximum(np.minimum(hi, [SW - W / 2, SH - H / 2]), lo)
    lo, hi, c = lo - C, hi - C, centre - C
    for _ in range(4):
        c = gauss(np.clip(c, lo, hi), 2) if len(c) > 6 else np.clip(c, lo, hi)
    return np.clip(c, lo, hi) + C


def xcorr(a, b, lim):
    r = np.fft.irfft2(np.fft.rfft2(a - a.mean()) * np.conj(np.fft.rfft2(b - b.mean())), s=a.shape)
    r = np.fft.fftshift(r)
    cy, cx = r.shape[0] // 2, r.shape[1] // 2
    sub = r[cy - lim:cy + lim + 1, cx - lim:cx + lim + 1]
    py, px = np.unravel_index(int(np.argmax(sub)), sub.shape)
    return px - lim, py - lim


def load_boxes(path: Path, n: int, SW: int, SH: int):
    doc = json.loads(path.read_text())
    if "frames_detail" in doc:                                 # bursts.py export
        rows = doc["frames_detail"]
        boxes = [r["box"] for r in rows]
        centres = [r.get("centre") for r in rows]
        held = [not r["real"] for r in rows]
    else:                                                      # detect.py
        boxes = doc["boxes"]
        centres = doc.get("centres") or [None] * len(boxes)
        held = [False] * len(boxes)
    if len(boxes) != n:
        fail(f"{path} has {len(boxes)} frames, the clip {n}")
    bx = np.array([b if b else [np.nan] * 4 for b in boxes], float)
    ok = ~np.isnan(bx[:, 0])
    if ok.sum() < max(2, n // 3):
        fail(f"the bird has a box in only {int(ok.sum())} of {n} frames")
    for c in range(4):                                         # a frame without a box borrows its neighbours'
        bx[:, c] = np.interp(np.arange(n), np.flatnonzero(ok), bx[ok, c])
    ce = np.array([c if c and b else [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2] if b else [np.nan] * 2
                   for c, b in zip(centres, boxes)], float)
    for c in range(2):
        ce[:, c] = np.interp(np.arange(n), np.flatnonzero(ok), ce[ok, c])
    return bx * [SW, SH, SW, SH], ce * [SW, SH], held, int((~ok).sum()), ok


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--boxes", required=True, help="burst.json from bursts.py export, or boxes.json from detect.py")
    ap.add_argument("--size", required=True, help="output WxH, e.g. 1440x1920")
    ap.add_argument("--mode", choices=["auto", "scene", "frame", "lock", "pan", "fixed"], default="auto",
                    help="pan: the camera's own pan kept, its shake out; fixed: as shot, the middle of the photo")
    ap.add_argument("--body", action="store_true", help="hold the body in the middle in a smaller window (a wing tip may be cut)")
    ap.add_argument("--bird-share", type=float, help="bird width / window width (default 0.40; lock 0.18)")
    ap.add_argument("--point", help="where the user clicked on the bird, FX,FY as shares of the picture: lock holds the "
                    "frame centred there (in --point-frame), pan and fixed move the frame there; follow takes it from the boxes")
    ap.add_argument("--point-frame", type=int, default=0, help="the frame --point was given in (lock), numbered from 0")
    ap.add_argument("--sigma", type=float, default=4.0, help="smoothing, frames (default 4 at 30 fps)")
    ap.add_argument("--mask-margin", type=float, default=0.5, help="bird mask grows by this share of its box each side (default 0.5)")
    ap.add_argument("--render", required=True)
    ap.add_argument("--path-only", action="store_true",
                    help="work out the window's path and the report, render nothing (the workbench page draws it on the photos)")
    ap.add_argument("--quality", type=int, default=12)
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    t0 = time.time()
    OW, OH = (int(v) for v in a.size.lower().split("x"))
    info = probe(a.input)
    SW, SH, fps, pts = info["width"], info["height"], info["fps"], info["pts"]
    out = Path(a.render)
    if out.exists() and not a.overwrite:
        fail(f"{out} exists (add --overwrite)")
    s = max(1, round(SW / 1750))
    while SW % s or SH % s:
        s -= 1
    n = len(pts)
    bx, bird, held, missing_boxes, seen = load_boxes(Path(a.boxes), n, SW, SH)
    P = np.array([float(v) for v in a.point.split(",")]) * [SW, SH] if a.point else None   # the user's click, in pixels
    bw = float(np.median(bx[:, 2] - bx[:, 0]))

    # camera motion, twice: whitened match of the whole frame, and plain match of the land only
    C, L = [np.zeros(2)], [np.zeros(2)]
    prev = prev_land = None
    for i, f in frames(a.input, s, SW, SH):
        x0, y0, x1, y1 = bx[min(i, n - 1)] / s
        mx, my = (x1 - x0) * a.mask_margin, (y1 - y0) * a.mask_margin
        mask = np.ones_like(f, bool)
        mask[max(0, int(y0 - my)):int(y1 + my), max(0, int(x0 - mx)):int(x1 + mx)] = False
        d = detail(f) * mask
        land = (f - box(f, 24)) * (mask & (f < np.percentile(f, 60)))
        if prev is not None:
            C.append(C[-1] + np.array(prev.phase(d)) * s)
            L.append(L[-1] + np.array(xcorr(land, prev_land, 160)) * s)
        prev, prev_land = Matcher(d), land
    C, L = np.array(C[:n]), np.array(L[:n])
    fixed = []
    for i in range(1, n - 1):                                  # a single failed match, off the camera's line
        if held[i] or held[i + 1]:
            continue
        mid = (C[i - 1] + C[i + 1]) / 2
        if np.hypot(*(C[i] - mid)) > max(0.009 * SW, 0.5 * np.hypot(*(C[i + 1] - C[i - 1])) / 2):
            C[i] = mid; fixed.append(i)
    dis = np.hypot(*(np.diff(C, axis=0) - np.diff(L, axis=0)).T) if n > 1 else np.zeros(1)
    big = float((dis > 0.006 * SW).mean())                     # steps where the two disagree badly
    agree = dict(median_px=round(float(np.median(dis)), 1), p90_px=round(float(np.percentile(dis, 90)), 1),
                 share_far_apart=round(big, 2))
    # calibrated on 6 Snail Kite bursts: trusted ones 2-13 % far apart, plain sky 46-54 %
    trusted = agree["median_px"] <= 0.001 * SW and big <= 0.25
    mode = a.mode if a.mode != "auto" else ("scene" if trusted else "frame")
    unmeasured = mode == "pan" and not trusted                 # waves, a flock: the shake cannot be told from the scene
    if unmeasured:
        mode = "fixed"

    share = a.bird_share or (0.18 if mode == "lock" else 0.40)
    maxW = min(SW, even(0.8 * SH * OW / OH))
    W = max(OW, min(even(bw / share), maxW))
    upscale = W > min(SW, SH * OW / OH)
    W = min(W, even(min(SW, SH * OW / OH)))
    if mode in ("pan", "fixed"):                               # the camera's pan kept: its shake out, or as shot
        W = even((0.9 if mode == "pan" else 1.0) * min(SW, SH * OW / OH))
    body_room = None
    if a.body and mode not in ("pan", "fixed"):                               # as large as stays centred on the body throughout
        body_room = even(float(np.min(centred_room(bird[seen, 0], bird[seen, 1], SW, SH, OW, OH))))
        if body_room < W:
            W, upscale = max(body_room, 2), body_room < OW or upscale
    H = even(W * OH / OW)
    Cm = np.zeros_like(C) if mode == "frame" else C
    scene = bird - Cm
    if mode == "lock":
        centre = np.median(scene, 0) + Cm if P is None else P - Cm[min(max(a.point_frame, 0), n - 1)] + Cm
    elif mode == "pan":
        k = max(3.0, 0.5 * float(fps))                         # shake is faster than half a second
        centre = (np.array([SW / 2, SH / 2]) if P is None else P) + (C - gauss(C, k) if n > 6 else C - C.mean(0))
    elif mode == "fixed":
        centre = np.tile([SW / 2, SH / 2] if P is None else P, (n, 1))
    else:
        centre = gauss(scene, a.sigma * float(fps) / 30) + Cm if n > 12 else np.median(scene, 0) + Cm
        if not a.body:
            centre = keep_in(centre, bx, W, H, SW, SH, Cm)
    x = np.clip(centre[:, 0] - W / 2, 0, SW - W)
    y = np.clip(centre[:, 1] - H / 2, 0, SH - H)

    fd = 1 / float(fps)
    t = [p - pts[0] for p in pts]
    points = [{"t": round(max(0.0, t[i] - fd / 4), 5), "x": even(x[i]), "y": even(y[i])} for i in range(n)]
    path = out.with_name(out.stem + "_path.json")
    path.write_text(json.dumps({"width": W, "height": H, "points": points}))
    k = OW / W
    inside = (bx[:, 0] >= x) & (bx[:, 2] <= x + W) & (bx[:, 1] >= y) & (bx[:, 3] <= y + H)
    cut = at_edge(bx, SW, SH) & seen                          # the photo's edge cuts the bird: not whole, whatever the window
    inside &= ~cut
    off = np.hypot(*((bird - np.stack([x + W / 2, y + H / 2], 1)) * k).T)
    bg = (C - np.stack([x, y], 1)) * k
    jerk = np.hypot(*np.diff(bg, 2, axis=0).T) if n > 2 else np.zeros(1)
    report = dict(status="completed", mode=mode, frames=n, window=f"{W}x{H}", scale_down=round(W / OW, 2),
                  agreement=agree, trusted_camera_measure=bool(trusted), fixed_frames=fixed,
                  bird_whole_in_frame=f"{int(inside.sum())}/{n}", bird_off_centre_median_px=round(float(np.median(off))),
                  bird_off_centre_max_px=round(float(off.max())),
                  background_jerk_px=None if mode in ("frame", "fixed") else dict(median=round(float(np.median(jerk)), 1),
                                                                        max=round(float(jerk.max()), 1)),
                  window_at_edge=int(((x == 0) | (x == SW - W) | (y == 0) | (y == SH - H)).sum()),
                  cut_by_photo_edge=[int(i) for i in np.flatnonzero(cut)],
                  body=dict(window=f"{W}x{H}", tips_cut=int((~inside & ~cut & seen).sum())) if a.body else None,
                  pan_clamped=int(((x == 0) | (x == SW - W) | (y == 0) | (y == SH - H)).sum()) if mode == "pan" else None,
                  pan_unmeasured=bool(unmeasured),
                  boxes_filled_in=missing_boxes, path=str(path), upscaled=bool(upscale))
    if a.path_only:
        report.update(status="path", seconds=round(time.time() - t0, 1), size=[SW, SH])
        print(json.dumps(report, indent=1))
        return
    g = math.gcd(OW, OH)
    r = subprocess.run([sys.executable, str(FFMPEG_SKILL / "scripts" / "fit.py"), a.input, "--aspect", f"{OW // g}:{OH // g}",
                        "--fit", "crop", "--width", str(OW), "--crop-path", str(path), "--crop-path-interp", "step",
                        "--quality", str(a.quality), "-o", str(out), "--overwrite", "--json-brief"],
                       capture_output=True, text=True)
    try:
        doc = json.loads(r.stdout[r.stdout.index("{"):])
    except ValueError:
        doc = {"status": "failed", "error": r.stderr[-800:]}
    report["render"] = dict(output=str(out), status=doc.get("status"), wrote=doc.get("wrote"))
    if doc.get("status") != "completed":
        report["status"] = "failed"; report["render"]["error"] = doc.get("error")
    report["seconds"] = round(time.time() - t0, 1)
    if a.json:
        print(json.dumps(report, indent=1))
    else:
        bj = report["background_jerk_px"]
        print(f"{report['status']}: {mode} ({'measurements agree' if trusted else 'measurements disagree'}: "
              f"median {agree['median_px']} px, {agree['share_far_apart']:.0%} of steps far apart); window {W}x{H} -> {OW}x{OH}; "
              f"bird whole {report['bird_whole_in_frame']}, off centre {report['bird_off_centre_median_px']} px"
              + (f"; background jerk {bj['median']}/{bj['max']} px" if bj else "")
              + f"; {report['seconds']} s -> {out}")
    sys.exit(0 if report["status"] == "completed" else 1)


if __name__ == "__main__":
    main()
