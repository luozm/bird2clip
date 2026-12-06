#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26"]
# ///
"""Lock a handheld shot of a still subject so it looks shot from a tripod, and crop it.

For each frame, finds where the reference window's content sits (shift only, not
rotation) and writes a crop path that follows it: the scene stays put in the output
while the camera wobbles in the source. Run it on the full source frame, so the
camera can drift anywhere inside it. With --render, ffmpeg-skill's fit.py cuts the
window along the path.

  uv run lock.py SRC.MP4 --size 1080x1440 --at 1350,500 --render locked.mp4

--at X,Y is the window's top-left in the source at the reference frame (default:
centred; --ref-time picks the reference frame, default the first). Not for a shot
that follows a moving subject: the output would hold the first framing, not follow.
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

from _frames import Matcher, detail, fail, frames, probe  # noqa: E402

import numpy as np  # noqa: E402

FFMPEG_SKILL = Path(__file__).resolve().parents[1] / "vendor/ffmpeg-skill"


def even(v: float) -> int:
    return int(2 * round(v / 2))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--size", required=True, help="output frame WxH, cut at native pixels, e.g. 1080x1440")
    ap.add_argument("--at", help="X,Y: the window's top-left in the source at the reference frame (default: centred)")
    ap.add_argument("--ref-time", type=float, default=0.0, help="seconds: the frame whose framing is kept (default 0)")
    ap.add_argument("--path", help="crop path JSON to write (default: beside --render, else required)")
    ap.add_argument("--render", help="also cut the clip along the path into this file (ffmpeg-skill fit.py)")
    ap.add_argument("--quality", type=int, default=12, help="CRF for --render (default 12: an intermediate for grading)")
    ap.add_argument("--overwrite", action="store_true", help="allow replacing --path/--render")
    ap.add_argument("--scale", type=int, default=2, help="measure at 1/scale size (default 2)")
    ap.add_argument("--smooth", type=int, default=0, help="average the path over this many frames (default 0: hold exactly)")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    a = ap.parse_args()

    t0 = time.time()
    try:
        W, H = (int(v) for v in a.size.lower().split("x"))
    except ValueError:
        fail("--size must be WxH, e.g. 1080x1440")
    if W % 2 or H % 2:
        fail("--size must be even in both directions (4:2:0 chroma)")
    info = probe(a.input)
    SW, SH, fps, pts = info["width"], info["height"], info["fps"], info["pts"]
    if W > SW or H > SH:
        fail(f"--size {W}x{H} is larger than the source {SW}x{SH}")
    if a.at:
        try:
            X0, Y0 = (int(v) for v in a.at.split(","))
        except ValueError:
            fail("--at must be X,Y")
    else:
        X0, Y0 = (SW - W) // 2, (SH - H) // 2
    if not (0 <= X0 <= SW - W and 0 <= Y0 <= SH - H):
        fail(f"--at {X0},{Y0} puts the {W}x{H} window outside the {SW}x{SH} source")

    if a.path:
        path_file = Path(a.path)
    elif a.render:
        path_file = Path(a.render).with_name(Path(a.render).stem + "_lockpath.json")
    else:
        fail("give --path or --render")
    src_dir = Path(a.input).resolve().parent
    for p in [path_file] + ([Path(a.render)] if a.render else []):
        if p.resolve().parent == src_dir:
            fail(f"{p} would be written beside the source; write it elsewhere")
        if p.exists() and not a.overwrite:
            fail(f"{p} exists (add --overwrite to replace it)")

    s = a.scale
    w, h = W // s, H // s
    mw, mh = SW // s - w, SH // s - h            # largest window corner at measuring size
    ref_idx = 0
    if a.ref_time > 0 and pts:
        ref_idx = min(range(len(pts)), key=lambda i: abs(pts[i] - pts[0] - a.ref_time))
    rx, ry = X0 / s, Y0 / s
    ref = None
    for i, f in frames(a.input, s, SW, SH, limit=ref_idx + 1):
        if i == ref_idx:
            ref = detail(f)[int(ry):int(ry) + h, int(rx):int(rx) + w]
    if ref is None:
        fail(f"could not read frame {ref_idx}")
    m = Matcher(ref)

    pos, score, room = [], [], []
    x, y = rx, ry
    for i, f in frames(a.input, s, SW, SH):
        d = detail(f)
        for _ in range(6):                       # re-centre until the window sits on the content
            xi, yi = min(max(int(round(x)), 0), mw), min(max(int(round(y)), 0), mh)
            dx, dy = m.phase(d[yi:yi + h, xi:xi + w])
            x, y = xi + dx, yi + dy
            if abs(dx) < 0.75 and abs(dy) < 0.75:
                break
        out = not (-0.5 <= x <= mw + 0.5 and -0.5 <= y <= mh + 0.5)
        xc, yc = min(max(x, 0.0), float(mw)), min(max(y, 0.0), float(mh))
        xi, yi = int(round(xc)), int(round(yc))
        score.append(m.ncc(d[yi:yi + h, xi:xi + w]))
        pos.append((xc * s, yc * s))
        room.append(out)
        x, y = xc, yc
    n = len(pos)
    if n == 0:
        fail("no frames decoded")

    P = np.array(pos)
    if a.smooth > 1:
        k = a.smooth
        pad = np.pad(P, ((k // 2, k - 1 - k // 2), (0, 0)), mode="edge")
        P = np.stack([np.convolve(pad[:, j], np.ones(k) / k, mode="valid") for j in range(2)], 1)
    XY = [(min(max(even(px), 0), SW - W), min(max(even(py), 0), SH - H)) for px, py in P]

    fd = 1 / float(fps)
    times_ok = len(pts) == n
    t_of = (lambda i: pts[i] - pts[0]) if times_ok else (lambda i: i * fd)
    points, last = [], None
    for i, (px, py) in enumerate(XY):
        if (px, py) != last:                     # step path: a point only where the window moves
            points.append({"t": round(max(0.0, t_of(i) - fd / 4), 5), "x": px, "y": py})
            last = (px, py)
    path_file.parent.mkdir(parents=True, exist_ok=True)
    path_file.write_text(json.dumps({"width": W, "height": H, "points": points}))

    med = float(np.median(score))
    weak = [i for i, c in enumerate(score) if c < 0.4 * med]
    steps = [math.hypot(XY[i][0] - XY[i - 1][0], XY[i][1] - XY[i - 1][1]) for i in range(1, n)]
    xs, ys = [p[0] for p in XY], [p[1] for p in XY]
    report = {
        "status": "completed",
        "frames": n,
        "reference_frame": ref_idx,
        "path": str(path_file),
        "path_points": len(points),
        "window": f"{W}x{H}",
        "window_range": {"x": [min(xs), max(xs)], "y": [min(ys), max(ys)], "source": f"{SW}x{SH}"},
        "largest_camera_step_px": round(max(steps) if steps else 0.0, 1),
        "match_median": round(med, 3),
        "weak_match_frames": [{"frame": i, "t": round(t_of(i), 3), "ncc": round(score[i], 3)} for i in weak],
        "out_of_room_frames": [{"frame": i, "t": round(t_of(i), 3)} for i, o in enumerate(room) if o],
        "frame_times": "from packets" if times_ok else f"assumed {float(fps):.3f} fps (packet count {len(pts)} != frames {n})",
    }

    if a.render:
        fit = FFMPEG_SKILL / "scripts" / "fit.py"
        if not fit.exists():
            fail(f"{fit} not found")
        g = math.gcd(W, H)
        cmd = [sys.executable, str(fit), a.input, "--aspect", f"{W // g}:{H // g}", "--fit", "crop",
               "--width", str(W), "--crop-path", str(path_file), "--crop-path-interp", "step",
               "--quality", str(a.quality), "-o", a.render, "--json-brief"]
        if a.overwrite:
            cmd.append("--overwrite")
        r = subprocess.run(cmd, capture_output=True, text=True)
        try:
            doc = json.loads(r.stdout[r.stdout.index("{"):])
        except ValueError:
            doc = {"status": "failed", "stderr": r.stderr[-2000:]}
        report["render"] = {"output": a.render, "status": doc.get("status"), "wrote": doc.get("wrote"),
                            "verified": doc.get("verified"), "output_identity": doc.get("output_identity")}
        if doc.get("status") != "completed":
            report["status"] = "failed"
            report["render"]["error"] = doc.get("error") or doc.get("stderr")
    report["seconds"] = round(time.time() - t0, 1)

    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{report['status']}: {n} frames locked to frame {ref_idx} in {report['seconds']} s")
        print(f"  window {W}x{H} moved within x {min(xs)}-{max(xs)}, y {min(ys)}-{max(ys)} of {SW}x{SH}; "
              f"largest camera step {report['largest_camera_step_px']} px")
        print(f"  match median {med:.2f}; weak frames {len(weak)}; out of room {len(report['out_of_room_frames'])}")
        if a.render:
            print(f"  render: {report['render'].get('status')} {report['render'].get('wrote') or ''} -> {a.render}")
        print(f"  path: {path_file}")
    sys.exit(0 if report["status"] == "completed" else 1)


if __name__ == "__main__":
    main()
