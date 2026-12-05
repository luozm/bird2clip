#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26"]
# ///
"""Check what the code alone decides, on made-up clips: no photos, no network.

  uv run selftest.py

Lock, on a clip with a known shake:
1. the unlocked clip must fail checklock.py (or the check itself is broken);
2. lock.py's path must follow the known shake to within 3 px in every frame;
3. the locked clip must pass checklock.py.
The photographer's needs, on make.py's result for a made-up video (skipped where the bird
detector is not installed, as on CI); this says nothing about the picture:
4. a location in the source does not reach the clip;
5. muted by default: the clip has no sound track;
6. a video with no sound is reported as having none of its own.
Writes only to a temporary folder. Exit 0 when all hold.
"""
from __future__ import annotations

import json
import os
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


def scene(W: int = W, H: int = H) -> np.ndarray:
    """A still scene with detail at several sizes, larger than the frame by MARGIN each side."""
    rng = np.random.default_rng(3)
    h, w = H + 2 * MARGIN, W + 2 * MARGIN
    img = np.full((h, w), 128.0)
    for cell, strength in ((32, 30), (8, 25), (4, 15)):
        coarse = rng.normal(0, strength, (h // cell + 1, w // cell + 1))
        img += np.kron(coarse, np.ones((cell, cell)))[:h, :w]
    return np.clip(img, 16, 235)


def make(path: Path, moves: np.ndarray, W: int = W, H: int = H, extra: tuple = ()) -> None:
    """The shaking clip; extra: ffmpeg arguments after the picture's input (a sound, a location)."""
    img, rng = scene(W, H), np.random.default_rng(5)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", *extra, "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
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
    results += needs(moves)
    for ok, what, detail in results:
        print(f"{'SKIP' if ok is None else 'PASS' if ok else 'FAIL'}: {what} ({detail})")
    sys.exit(0 if all(ok is not False for ok, _, _ in results) else 1)


LOCATION = "+12.3456+065.4321/"                    # open sea
NEEDS = ["a location in the source does not reach the clip", "muted by default: the clip has no sound track",
         "a video with no sound is reported as having none of its own"]


def made(tmp: Path, name: str, extra: tuple) -> tuple[Path, str]:
    """make.py's clip and report for a made-up 1920x1440 video, held still."""
    src, out = tmp / name / "src" / "src.mp4", tmp / name / "out" / "clip.mp4"
    src.parent.mkdir(parents=True)
    make(src, shake(), 1920, 1440, extra)
    r = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), str(src), "--perched", "--bird", "960,720", "--lift", "0", "--shape", "4:3",
                        "--short", "1080", "-o", str(out), "--work", str(tmp / name / "work"), "--no-page"],
                       capture_output=True, text=True)
    return out, r.stdout + r.stderr


def probe(path: Path) -> dict:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags:stream=codec_type", "-of", "json", str(path)],
                       capture_output=True, text=True)
    return json.loads(r.stdout or "{}")


def needs(moves: np.ndarray) -> list:
    """The photographer's needs on make.py's result; skipped without the bird detector."""
    share = Path(os.environ.get("BIRD2CLIP_MODELS", Path.home() / ".local/share/bird2clip"))
    if not (share / "yolo11l-seg.pt").exists():
        return [(None, what, "no bird detector here") for what in NEEDS]
    with tempfile.TemporaryDirectory(prefix="bird2clip-selftest-") as tmp:
        tmp = Path(tmp)
        out, report = made(tmp, "sound", ("-f", "lavfi", "-i", "sine=frequency=440:duration=2", "-shortest", "-c:a", "aac",
                                          "-metadata", f"location={LOCATION}", "-metadata",
                                          f"com.apple.quicktime.location.ISO6709={LOCATION}", "-movflags", "use_metadata_tags"))
        if not out.exists():
            sys.exit(f"error: make.py made no clip: {report.strip()[-600:]}")
        info = probe(out)
        tags = [k for k in info.get("format", {}).get("tags", {}) if "location" in k.lower()]
        sounds = [s for s in info.get("streams", []) if s["codec_type"] == "audio"]
        settings = next((line for line in report.splitlines() if line.startswith("Settings:")), "")
        results = [(not tags, NEEDS[0], f"location tags in the clip: {', '.join(tags) or 'none'}"),
                   (not sounds and "sound: muted" in settings, NEEDS[1],
                    f"{len(sounds)} sound track(s); {settings.split('sound: ')[-1] if 'sound: ' in settings else 'no sound setting'}")]
        out, report = made(tmp, "silent", ())
        settings = next((line for line in report.splitlines() if line.startswith("Settings:")), "")
        said = settings.split("sound: ")[-1] if "sound: " in settings else report.strip()[-200:]
        results.append(("sound: none (the video has none)" in settings, NEEDS[2], f"said: {said}"))
    return results


if __name__ == "__main__":
    main()
