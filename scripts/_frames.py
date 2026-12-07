"""Shared helpers for lock.py and checklock.py: read a video's frames and measure shifts.

Frames are decoded by ffmpeg into 8-bit grey at 1/scale size and read one at a time,
so a 4K clip never sits in memory. Shifts are measured on detail only (the image minus
a blurred copy), so a change in light or the owl turning its head barely moves them.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from fractions import Fraction

import numpy as np


def fail(msg: str, code: int = 2) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def need(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        fail(f"{tool} not found on PATH")
    return path


def probe(path: str) -> dict:
    """Width, height, frame rate and every frame's presentation time (from packets: fast)."""
    ffprobe = need("ffprobe")
    out = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate:stream_side_data=rotation",
         "-of", "json", path],
        capture_output=True, text=True)
    if out.returncode != 0:
        fail(f"ffprobe could not read {path}: {out.stderr.strip()}")
    streams = json.loads(out.stdout).get("streams") or []
    if not streams:
        fail(f"{path} has no video stream")
    s = streams[0]
    for sd in s.get("side_data_list") or []:
        if sd.get("rotation") not in (None, 0):
            fail(f"{path} carries a display rotation; bake it in first (FS/fit.py --rotate)")
    fps = Fraction(s["r_frame_rate"])
    pk = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "packet=pts_time", "-of", "csv=p=0", path],
        capture_output=True, text=True)
    pts = sorted(float(x) for x in pk.stdout.split() if x and x != "N/A")
    return {"width": int(s["width"]), "height": int(s["height"]), "fps": fps, "pts": pts}


def frames(path: str, scale: int, width: int, height: int, limit: int | None = None):
    """Yield (index, grey frame as float32) at 1/scale size, in presentation order."""
    if width % scale or height % scale:
        fail(f"frame {width}x{height} is not divisible by --scale {scale}")
    w, h = width // scale, height // scale
    cmd = [need("ffmpeg"), "-v", "error", "-nostdin", "-i", path, "-map", "0:v:0",
           "-vf", f"scale={w}:{h}:flags=area,format=gray", "-fps_mode", "passthrough"]
    if limit is not None:
        cmd += ["-frames:v", str(limit)]
    cmd += ["-f", "rawvideo", "-pix_fmt", "gray", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = w * h
    i = 0
    try:
        while True:
            buf = proc.stdout.read(size)
            if len(buf) < size:
                break
            yield i, np.frombuffer(buf, np.uint8).reshape(h, w).astype(np.float32)
            i += 1
    finally:
        proc.stdout.close()
        proc.wait()


def box(a: np.ndarray, r: int) -> np.ndarray:
    """Mean over a (2r+1)^2 square, edges extended."""
    k = 2 * r + 1
    p = np.pad(a, ((r + 1, r), (r + 1, r)), mode="edge").astype(np.float64)
    c = p.cumsum(0).cumsum(1)
    return ((c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)).astype(np.float32)


def detail(a: np.ndarray, r: int = 3) -> np.ndarray:
    """The image minus a blurred copy of itself: moss strands, leaves, bark; not the light."""
    return a - box(box(a, r), r)


class Matcher:
    """Finds where a reference patch's content sits in another image of the same size.

    A Hann window weights the centre: there the branch and the bird's body hold still,
    while moss at the edges sways. A flat window (Tukey) was tried on a real clip and
    gave three times as many small jumps and twice the drift."""

    def __init__(self, ref: np.ndarray):
        self.shape = ref.shape
        self.win = np.outer(np.hanning(ref.shape[0]), np.hanning(ref.shape[1])).astype(np.float32)
        r = ref - ref.mean()
        self.ref_fft_conj = np.conj(np.fft.rfft2(r * self.win))
        self.ref_n = r / (np.sqrt((r * r).sum()) + 1e-9)

    def phase(self, a: np.ndarray) -> tuple[float, float]:
        """Shift (dx, dy) of a's content relative to the reference, sub-pixel."""
        a = (a - a.mean()) * self.win
        cross = np.fft.rfft2(a) * self.ref_fft_conj
        cross /= np.abs(cross) + 1e-9
        r = np.fft.irfft2(cross, s=self.shape)
        py, px = np.unravel_index(int(np.argmax(r)), r.shape)
        h, w = r.shape

        def sub(m, c, p):
            d = m - 2 * c + p
            return 0.0 if d == 0 else 0.5 * (m - p) / d

        fy = py + sub(r[(py - 1) % h, px], r[py, px], r[(py + 1) % h, px])
        fx = px + sub(r[py, (px - 1) % w], r[py, px], r[py, (px + 1) % w])
        if fy > h / 2:
            fy -= h
        if fx > w / 2:
            fx -= w
        return fx, fy

    def ncc(self, a: np.ndarray) -> float:
        a = a - a.mean()
        return float((a * self.ref_n).sum() / (np.sqrt((a * a).sum()) + 1e-9))


EDGE = 0.004            # a box this close to the photo's side is cut by it (a share of the photo)


def at_edge(bx: np.ndarray, SW: int, SH: int) -> np.ndarray:
    """Which boxes (x0, y0, x1, y1 in pixels) the photo's own edge cuts: the bird runs out of the photo."""
    return (bx[:, 0] <= EDGE * SW) | (bx[:, 1] <= EDGE * SH) | (bx[:, 2] >= (1 - EDGE) * SW) | (bx[:, 3] >= (1 - EDGE) * SH)


def centred_room(cx: np.ndarray, cy: np.ndarray, SW: int, SH: int, OW: int, OH: int) -> np.ndarray:
    """Per frame, the widest window of the output's shape that can sit centred on (cx, cy) inside
    the photo: what a frame holding the body in the middle can be."""
    return np.minimum(2 * np.minimum(cx, SW - cx), 2 * np.minimum(cy, SH - cy) * OW / OH)
