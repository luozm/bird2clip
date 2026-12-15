"""Shared by develop.py and shadows.py: a soft ellipse around the bird, followed smoothly from
frame to frame, and the lift inside it."""
from __future__ import annotations

import cv2
import numpy as np

K = np.array([.2126, .7152, .0722], np.float32)
TARGET, FLOOR = 45 / 255, .012                    # a dark bird's dark tones are lifted to TARGET; from FLOOR up
AMOUNTS = (1.7, 2.2, 2.8, 3.4, 4.0, 4.5)          # 1.7: fitted to the photographer's Lightroom edit; 4.5: a backlit black wing


def guided(guide: np.ndarray, src: np.ndarray, r: int, eps: float) -> np.ndarray:
    """Guided filter: src smoothed, except across the guide's edges."""
    k = (2 * r + 1, 2 * r + 1)
    mean = lambda a: cv2.boxFilter(a, cv2.CV_32F, k, borderType=cv2.BORDER_REFLECT)   # noqa: E731
    mg, ms = mean(guide), mean(src)
    a = (mean(guide * src) - mg * ms) / (mean(guide * guide) - mg * mg + eps)
    return mean(a) * guide + mean(ms - a * mg)


def soft(v: np.ndarray, top: float) -> np.ndarray:
    return top * np.tanh(v / top)


def noise(y: np.ndarray) -> float:
    """A picture's noise, of 255: the spread of its finest detail in its flattest patches (sky, a
    blurred background), where there is nothing else to see. Camera JPEGs at full size: 0.25 at
    ISO 220 in sun, 1.45 at ISO 2000, 6.1 to 6.3 at ISO 12800-25600 (lessons.md)."""
    y = y.astype(np.float32) * 255
    fine = y - cv2.GaussianBlur(y, (0, 0), 1)
    t = 32
    H, W = (y.shape[0] // t) * t, (y.shape[1] // t) * t
    tiles = lambda a: a[:H, :W].reshape(H // t, t, W // t, t).swapaxes(1, 2).reshape(-1, t * t)   # noqa: E731
    sd, mean = tiles(fine).std(1), tiles(y).mean(1)
    ok = (mean > 25) & (mean < 200)
    return float(np.percentile(sd[ok], 10)) if ok.sum() >= 20 else 0.0


def focus(y: np.ndarray, scale: float = 1.0) -> np.ndarray:
    """1 where the picture is sharp (the bird), 0 where it is out of focus (trees, sky): the local
    energy of detail between 1 and 4 pixels. On a denoised snail kite frame the bird read 0.3 to
    14 of 255 there, the trees and sky behind it 0.26 at most."""
    s = max(.5, scale)
    band = cv2.GaussianBlur(y, (0, 0), s) - cv2.GaussianBlur(y, (0, 0), 4 * s)
    e = np.sqrt(cv2.GaussianBlur(band * band, (0, 0), 6 * s)) * 255
    e = cv2.GaussianBlur(cv2.dilate(e, np.ones((9, 9), np.uint8)), (0, 0), 4 * s)
    t = np.clip((e - .3) / .6, 0, 1)
    return (t * t * (3 - 2 * t)).astype(np.float32)


# defaults fitted to one photographer's own Lightroom edit of a black bird (lessons.md)
def lift(x: np.ndarray, m: np.ndarray, amount: float = 1.7, contrast: float = 1.0, texture: float = .9,
         black: float = .05, sharpen: float = 1.1, scale: float = 1.0, floor: float = .05) -> np.ndarray:
    """Open the dark tones of RGB x (0..1) inside m: the dark mids rise, blacks are held down, and
    local contrast grows, which is what keeps a dark bird from going flat and grey. scale: 1 at
    camera pixels, smaller for a picture already shrunk. m is a soft ellipse around the bird
    (ellipse()), so the dark tones around it rise with it and no edge shows; local contrast and
    sharpening only where the picture is sharp (focus()), or they raise the grain in the trees."""
    y = x @ K
    sharp = focus(y, scale)
    calm = cv2.GaussianBlur(y, (0, 0), max(.5, .8 * scale))
    t = np.clip((.42 - calm) / .18, 0, 1)
    w = m * t * t * (3 - 2 * t)                             # dark tones only: sky and pale feathers left alone
    log = np.log(y + .004)
    base = guided(log, log, max(3, int(24 * scale)), .05)
    mid = guided(log, log, max(1, int(round(4 * scale))), .02)
    b = np.exp(base) - .004
    gain = 1 + amount * np.clip(b / floor, 0, 1) * np.clip(1 - b / .42, 0, 1) ** 2
    up = np.log(gain) + sharp * (contrast * soft(mid - base, .35) + texture * soft(log - mid, .2))
    new = np.exp(np.log(y + .004) + up * w) - .004
    new = np.clip(new - black * np.clip(1 - new / .12, 0, 1) * w, 0, 1)
    out = x * ((new + .002) / (y + .002))[..., None]
    if sharpen:
        yo = out @ K
        edge = soft(yo - cv2.GaussianBlur(yo, (0, 0), max(.6, scale)), .06)
        out = out + (sharpen * edge * w * sharp)[..., None]   # on the bird's dark tones only: no light rim on the sky
    return np.clip(out, 0, 1).astype(np.float32)


def fade(found: list[bool], length: int = 4) -> np.ndarray:
    """1 where the bird is known, falling to 0 over the frames around a gap, so nothing flashes."""
    lost = [i for i, ok in enumerate(found) if not ok]
    return np.array([min(1.0, min((abs(i - j) for j in lost), default=length) / length) for i in range(len(found))])


def tracked(boxes: list, span: int = 5) -> list:
    """Boxes (left, top, right, bottom, in pixels; None where the bird was not found) made steady:
    gaps filled from either side, each box at least as big as the two on either side (a wing
    the detector left out), then centre and size averaged over span frames, so the ellipse
    glides instead of jumping."""
    known = [i for i, b in enumerate(boxes) if b is not None]
    if not known:
        return boxes
    n = len(boxes)
    b = np.array([boxes[i] for i in known], float)
    b = np.stack([np.interp(range(n), known, b[:, c]) for c in range(4)], 1)
    cx, cy = (b[:, 0] + b[:, 2]) / 2, (b[:, 1] + b[:, 3]) / 2
    w = np.array([(b[max(0, i - 2):i + 3, 2] - b[max(0, i - 2):i + 3, 0]).max() for i in range(n)])
    h = np.array([(b[max(0, i - 2):i + 3, 3] - b[max(0, i - 2):i + 3, 1]).max() for i in range(n)])
    k = span // 2
    avg = lambda v: np.array([v[max(0, i - k):i + k + 1].mean() for i in range(n)])   # noqa: E731
    cx, cy, w, h = avg(cx), avg(cy), avg(w), avg(h)
    return [(cx[i] - w[i] / 2, cy[i] - h[i] / 2, cx[i] + w[i] / 2, cy[i] + h[i] / 2) for i in range(n)]


def ellipse(box, width: int, height: int, grow: float = 1.25, feather: float = .7):
    """A soft ellipse around the box, as a radial filter is drawn: 1 out to grow times the box's
    half size, falling smoothly to 0 over feather times that again. ((y0, y1, x0, x1), weight)."""
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    rx, ry = max(8.0, grow * (box[2] - box[0]) / 2), max(8.0, grow * (box[3] - box[1]) / 2)
    x0, x1 = int(max(0, cx - rx * (1 + feather))), int(min(width, cx + rx * (1 + feather) + 1))
    y0, y1 = int(max(0, cy - ry * (1 + feather))), int(min(height, cy + ry * (1 + feather) + 1))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    u = np.clip((np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2) - 1) / feather, 0, 1)
    return (y0, y1, x0, x1), (1 - u * u * (3 - 2 * u)).astype(np.float32)
