#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26"]
# ///
"""Prove a locked clip holds still: measure every frame against the one before it and the first.

A frame-to-frame jump over --max-jump pixels (default 6) fails the check (exit 1) and is
listed with its time, so a slip is found by measurement, not by watching. Drift is the
offset from the first frame: a locked shot stays within a few pixels for its whole length.

Why 6: a crop path moves in whole 2-pixel steps, so a good lock still steps up to ~4 px
between frames (measured: 3.8 px on a 4K owl clip, 3.4 px for ffmpeg's vidstab tripod
mode). A lost lock is tens of pixels (40-121 px on the same clip).

  uv run checklock.py locked.mp4
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

from _frames import Matcher, detail, fail, frames, probe  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--max-jump", type=float, default=6.0, help="largest allowed frame-to-frame move, px (default 6)")
    ap.add_argument("--max-drift", type=float, default=12.0, help="largest allowed offset from the first frame, px (default 12)")
    ap.add_argument("--scale", type=int, default=2, help="measure at 1/scale size (default 2; sub-pixel, so ~1 px precision)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    t0 = time.time()
    info = probe(a.input)
    W, H, s = info["width"], info["height"], a.scale
    pts = info["pts"]
    mx, my = (W // s) // 12, (H // s) // 12      # leave out the outer edge
    first = prev = None
    jumps, drift = [], []
    for i, f in frames(a.input, s, W, H):
        d = detail(f)[my:-my, mx:mx + (W // s) - 2 * mx]
        if first is None:
            first = Matcher(d)
            jumps.append(0.0)
            drift.append(0.0)
        else:
            jx, jy = prev.phase(d)
            fx, fy = first.phase(d)
            jumps.append(math.hypot(jx, jy) * s)
            drift.append(math.hypot(fx, fy) * s)
        prev = Matcher(d)
    n = len(jumps)
    if n < 2:
        fail("fewer than two frames")
    t_of = (lambda i: pts[i] - pts[0]) if len(pts) == n else (lambda i: i / float(info["fps"]))
    bad = [{"frame": i, "t": round(t_of(i), 3), "jump_px": round(j, 1)} for i, j in enumerate(jumps) if j > a.max_jump]
    far = [i for i, v in enumerate(drift) if v > a.max_drift]
    worst = max(range(n), key=lambda i: jumps[i])
    report = {
        "status": "pass" if not bad and not far else "fail",
        "frames": n,
        "largest_jump_px": round(jumps[worst], 1),
        "largest_jump_at": round(t_of(worst), 3),
        "largest_drift_px": round(max(drift), 1),
        "jumps_over_limit": bad,
        "drift_over_limit": [{"frame": i, "t": round(t_of(i), 3), "drift_px": round(drift[i], 1)} for i in far][:50],
        "limits": {"max_jump_px": a.max_jump, "max_drift_px": a.max_drift},
        "seconds": round(time.time() - t0, 1),
    }
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{report['status'].upper()}: {n} frames; largest jump {report['largest_jump_px']} px at "
              f"{report['largest_jump_at']} s; largest drift from frame 0 {report['largest_drift_px']} px "
              f"({report['seconds']} s)")
        for b in bad[:20]:
            print(f"  jump {b['jump_px']} px at {b['t']} s (frame {b['frame']})")
        if len(bad) > 20:
            print(f"  ... {len(bad) - 20} more")
        if far:
            print(f"  {len(far)} frames drift more than {a.max_drift} px from frame 0, first at {t_of(far[0]):.3f} s")
    sys.exit(0 if report["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
