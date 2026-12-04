#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26"]
# ///
"""Check that lock still works: a made clip with a known shake, which lock.py must remove.

  uv run selftest.py

1. the unlocked clip must fail checklock.py (or the check itself is broken);
2. lock.py's path must follow the known shake to within 3 px in every frame;
3. the locked clip must pass checklock.py.
Writes only to a temporary folder; no photos, no network. Exit 0 when all three hold.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W, H, N, FPS, MARGIN = 1280, 960, 60, 30, 60
OW, OH = 480, 640
ERR_PX = 3                                        # lock's path moves in 2-pixel steps


def shake() -> np.ndarray:
    """Pixels the camera moves from frame 0: hand tremor over a slow drift."""
    rng = np.random.default_rng(7)
    t = np.arange(N) / FPS
    xy = np.stack([14 * np.sin(5.1 * t) + 10 * t, 11 * np.sin(6.7 * t + 1) - 8 * t], 1) + rng.normal(0, 2.5, (N, 2))
    return np.rint(xy - xy[0]).astype(int)


def scene() -> np.ndarray:
    """A still scene with detail at several sizes, larger than the frame by MARGIN each side."""
    rng = np.random.default_rng(3)
    h, w = H + 2 * MARGIN, W + 2 * MARGIN
    img = np.full((h, w), 128.0)
    for cell, strength in ((32, 30), (8, 25), (4, 15)):
        coarse = rng.normal(0, strength, (h // cell + 1, w // cell + 1))
        img += np.kron(coarse, np.ones((cell, cell)))[:h, :w]
    return np.clip(img, 16, 235)


def make(path: Path, moves: np.ndarray) -> None:
    img, rng = scene(), np.random.default_rng(5)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                            "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for dx, dy in moves:
        f = img[MARGIN + dy:MARGIN + dy + H, MARGIN + dx:MARGIN + dx + W] + rng.normal(0, 3, (H, W))
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("error: ffmpeg could not make the test clip")


def run(script: str, *args: str) -> tuple[int, dict]:
    r = subprocess.run([sys.executable, str(HERE / script), *args, "--json"], capture_output=True, text=True)
    try:
        return r.returncode, json.loads(r.stdout)
    except ValueError:
        sys.exit(f"error: {script} gave no report: {r.stderr.strip()[-600:]}")


def main() -> None:
    moves = shake()
    results = []
    with tempfile.TemporaryDirectory(prefix="bird2clip-selftest-") as tmp:
        src, locked = Path(tmp) / "src" / "shaking.mp4", Path(tmp) / "locked.mp4"
        src.parent.mkdir()
        make(src, moves)

        code, rep = run("checklock.py", str(src))
        results.append((code == 1 and rep["status"] == "fail", "unlocked clip fails the check",
                        f"largest jump {rep['largest_jump_px']} px, drift {rep['largest_drift_px']} px"))

        x0, y0 = (W - OW) // 2, (H - OH) // 2
        code, rep = run("lock.py", str(src), "--size", f"{OW}x{OH}", "--render", str(locked))
        if code != 0:
            sys.exit(f"error: lock.py failed: {rep.get('render')}")
        points, k, worst = json.loads(Path(rep["path"]).read_text())["points"], 0, 0.0
        for i, (dx, dy) in enumerate(moves):       # a point holds until the next one
            while k + 1 < len(points) and points[k + 1]["t"] <= i / FPS:
                k += 1
            worst = max(worst, abs(points[k]["x"] - (x0 - dx)), abs(points[k]["y"] - (y0 - dy)))
        results.append((worst <= ERR_PX, "lock follows the known shake", f"worst {worst:g} px off, {ERR_PX} allowed"))

        code, rep = run("checklock.py", str(locked))
        results.append((code == 0, "locked clip passes the check",
                        f"largest jump {rep['largest_jump_px']} px, drift {rep['largest_drift_px']} px"))
    for ok, what, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}: {what} ({detail})")
    sys.exit(0 if all(ok for ok, _, _ in results) else 1)


if __name__ == "__main__":
    main()
