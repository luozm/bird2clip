"""Shared by develop.py and the self-test (numpy only): how a camera JPEG sits on its RAW, and a
box found on a photo stood up, put back on the photo as stored.

The JPEG is not the RAW's window moved by whole pixels: develop.py's first placing is a few pixels
off, and the camera corrects its lens's distortion in the JPEG, up to about 3 px between the centre
and the corners. Put back where it does not lie on the RAW, the JPEG's fine detail draws a second,
light edge beside the bird's (lessons.md). So the shift is measured on tiles across the picture and
fitted with the form a lens correction takes: a move, and a stretch that grows with the distance
from the centre (r, r^3, r^5). One fit per burst: the camera and the lens do not change within it.
"""
from __future__ import annotations

import numpy as np

TILE = 256          # px: a tile measured for the shift
TEXTURE = .003      # a tile's high-pass spread below this (sky, a blurred background) is not measured
PEAK = .05          # a tile whose correlation peak is lower than this is not trusted
MIN_TILES = 12      # fewer trusted tiles: no fit, the JPEG is used where it was placed


def blur(a: np.ndarray, r: int) -> np.ndarray:
    """Box blur of half-width r, by running sums; the edges use what they have."""
    out = a
    for ax in (0, 1):
        c = np.cumsum(np.pad(out, [(1, 0) if i == ax else (0, 0) for i in range(2)]), ax, dtype=np.float64)
        n = out.shape[ax]
        hi, lo = np.minimum(np.arange(n) + r + 1, n), np.maximum(np.arange(n) - r, 0)
        take = (lambda i: c[i]) if ax == 0 else (lambda i: c[:, i])
        w = (hi - lo).astype(np.float64)
        out = ((take(hi) - take(lo)) / (w[:, None] if ax == 0 else w[None, :])).astype(np.float32)
    return out


def shift(a: np.ndarray, b: np.ndarray, win: np.ndarray) -> tuple[float, float, float]:
    """(dx, dy, peak) such that b(x) = a(x - d): phase correlation, the peak's centre of mass
    over 5x5 for the part of a pixel (as OpenCV's phaseCorrelate)."""
    A, B = np.fft.rfft2(a * win), np.fft.rfft2(b * win)
    R = B * np.conj(A)
    r = np.fft.irfft2(R / (np.abs(R) + 1e-9), s=a.shape)
    py, px = np.unravel_index(int(np.argmax(r)), r.shape)
    h, w = r.shape
    ys, xs = (py + np.arange(-2, 3)) % h, (px + np.arange(-2, 3)) % w
    z = r[np.ix_(ys, xs)]
    z = np.clip(z, 0, None)
    s = z.sum()
    dy = py + (z.sum(1) @ np.arange(-2, 3)) / s if s > 0 else py
    dx = px + (z.sum(0) @ np.arange(-2, 3)) / s if s > 0 else px
    dy = dy - h if dy > h / 2 else dy
    dx = dx - w if dx > w / 2 else dx
    return float(dx), float(dy), float(r[py, px])


def shifts(a: np.ndarray, b: np.ndarray, tile: int = TILE) -> np.ndarray:
    """Per textured tile: (centre x, centre y, dx, dy), b's content measured against a's (2-D, same size)."""
    hp = lambda z: z - blur(z, 3)                                   # noqa: E731
    A, B = hp(a.astype(np.float32)), hp(b.astype(np.float32))
    win = np.outer(np.hanning(tile), np.hanning(tile)).astype(np.float32)
    out = []
    for y0 in range(0, a.shape[0] - tile + 1, tile):
        for x0 in range(0, a.shape[1] - tile + 1, tile):
            pa, pb = A[y0:y0 + tile, x0:x0 + tile], B[y0:y0 + tile, x0:x0 + tile]
            if pa.std() < TEXTURE or pb.std() < TEXTURE:
                continue
            dx, dy, peak = shift(pa, pb, win)
            if peak > PEAK and abs(dx) < tile / 8 and abs(dy) < tile / 8:
                out.append((x0 + tile / 2, y0 + tile / 2, dx, dy))
    return np.array(out, np.float64).reshape(-1, 4)


def fit(s: np.ndarray, W: int, H: int) -> np.ndarray | None:
    """The shift's parameters (move x, move y, stretch at r, r^3, r^5 from the centre), fitted to
    the tiles with the ones far off left out; None when too few tiles were measured."""
    if len(s) < MIN_TILES:
        return None
    n = np.hypot(W, H) / 2
    X, Y = (s[:, 0] - W / 2) / n, (s[:, 1] - H / 2) / n
    r2 = X * X + Y * Y
    one, zero = np.ones_like(X), np.zeros_like(X)
    A = np.r_[np.c_[one, zero, X * n, X * n * r2, X * n * r2 * r2], np.c_[zero, one, Y * n, Y * n * r2, Y * n * r2 * r2]]
    b = np.r_[s[:, 2], s[:, 3]]
    keep = np.ones(len(b), bool)
    for _ in range(3):
        p = np.linalg.lstsq(A[keep], b[keep], rcond=None)[0]
        res = np.abs(A @ p - b)
        keep = res < max(.5, 3 * float(np.median(res)))
        keep = keep & np.r_[keep[len(s):], keep[:len(s)]]             # a tile is in or out with both its numbers
        if keep.sum() < 2 * MIN_TILES:
            return None
    return p


def field(p: np.ndarray, W: int, H: int, step: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """The shift at every step-th pixel, (dx, dy): the JPEG aligned is jpeg(x + dx, y + dy)."""
    n = np.hypot(W, H) / 2
    yy, xx = np.mgrid[0:H:step, 0:W:step].astype(np.float32)
    X, Y = (xx - W / 2) / n, (yy - H / 2) / n
    r2 = X * X + Y * Y
    g = p[2] + p[3] * r2 + p[4] * r2 * r2
    return (p[0] + X * n * g).astype(np.float32), (p[1] + Y * n * g).astype(np.float32)


def unturn(box, k: int) -> list[float]:
    """A box (left, top, right, bottom, shares of the picture) found on the photo turned k quarter
    turns anticlockwise, on the photo as stored."""
    x0, y0, x1, y1 = box
    for _ in range(k % 4):                     # undo one anticlockwise turn: (u, v) came from (1 - v, u)
        x0, y0, x1, y1 = 1 - y1, x0, 1 - y0, x1
    return [x0, y0, x1, y1]
