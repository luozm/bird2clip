#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["ultralytics==8.4.156", "torch==2.8.0", "torchvision==0.23.0", "numpy>=1.26", "pillow>=10",
#                 "rawpy==0.27.0", "onnx", "onnx2torch"]
# ///
"""Develop a burst's RAWs: AI denoise on the sensor data, the camera JPEG's fine detail put back,
one tone curve for the whole burst, and a dark bird opened up inside a soft ellipse around it in
every frame. Called by bursts.py export --develop.

  uv run develop.py WORK/b1/develop.json
  uv run develop.py --fetch               # only install the denoiser and what runs it (setup.sh)

INPUT is a JSON {frames: [{raw, jpeg, out}], lift: 1.0, detail: 0.6, turn: 0}: each RAW, its embedded JPEG,
and the JPEG to write (same size and framing); turn, the quarter turns anticlockwise that stand a photo
shot upright up (the bird is found on it stood up: on its side the finder takes something else). The
embedded JPEGs give the tone and colour to match, so the burst looks like the camera's pictures with
less noise; nothing is fitted frame by frame, so nothing flickers. lift 0 leaves the bird alone.

The denoiser also takes most of the finest feather detail (on a snail kite's pale wing, 30 % of
the camera JPEG's was left), so DETAIL of the JPEG's own finest detail goes back on the whole
picture: the JPEG is sharpened in camera and, in daylight, carries little noise at that scale.
It goes back where it lies on the RAW: the JPEG is first moved onto the RAW by the shift measured
across the picture (_align.py), or its detail draws a light second edge beside the bird's.
The lift is drawn as a radial filter is in Lightroom: an ellipse 1.25 times the bird's box, its edge
fading over 0.7 of that again, following the bird smoothly; dark tones inside it (the bird, and
the trees just around it) rise, so there is no edge around the bird to see. How far is set once per
burst (how_far): enough to bring the bird's dark tones to 45 of 255, so a backlit black wing opens
as far as a dark bird against trees.

Everything a whole photo goes through after the RAW is read (the denoiser, the colour, the tone
curve, the detail put back) runs on the Mac's GPU, with PyTorch, one photo at a time; reading,
the bird's lift and writing the JPEG run on the CPU beside it, three photos at once. The same
formulas as on the CPU (toned, focus): on a 51-photo landing the JPEGs written differ by 7 of 255 at
most, in 1 pixel of a million, and it took 135 s where the CPU took 229 s (TRIALS.md, 2026-12-12).
Without a GPU, PyTorch runs the same on the CPU.

Denoise: RawNIND's Bayer model (GPL-3.0, published by the darktable project), installed with its
packages by setup.sh (tools.txt) and checked; downloaded here only if it is missing. RAWs LibRaw
does not know (the Sony A7 V's compressed ones, the Nikon Z50 II) go through Adobe DNG Converter
first, which the photographer installs. Nothing is uploaded.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

from _align import field, fit, shifts, unturn  # noqa: E402
from _birdlight import AMOUNTS, FLOOR, TARGET, K, ellipse, fade, focus, lift, tracked  # noqa: E402
from detect import SHARE, fail, find, load  # noqa: E402
from bursts import ADOBE, libraw_knows  # noqa: E402

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import rawpy  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as TF  # noqa: E402

DEV = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
GPU = threading.RLock()                           # one photo's GPU work at a time; the CPU's beside it

MODEL = SHARE / "rawnind-bayer.onnx"
URL = "https://github.com/darktable-org/darktable-ai/releases/download/release-5.6.0/rawdenoise-nind.dtmodel"
SHA256 = "d71b5f1e727c85a359e6f74dca9e2016c9d8fc3e2f7ac3e9b347d80ceca969af"
TILE, EDGE = 512, 48                              # the model's fixed input (Bayer quads), and the overlap thrown away
SATURATION, DETAIL = 1.25, .6                     # detail: how much of the camera JPEG's finest detail goes back
XYZ = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750], [.0193339, .1191920, .9503041]])
KT = torch.tensor(K, dtype=torch.float32, device=DEV)
CURVE_STEPS = 65536                               # the tone curve as a table: np.interp's search is slow on Apple's GPU


def model_file() -> Path:
    if not MODEL.exists():
        SHARE.mkdir(parents=True, exist_ok=True)
        print(f"installing the RAW denoiser (RawNIND, GPL-3.0, 58 MB) in {SHARE}", file=sys.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            z = Path(tmp) / "model.zip"
            if subprocess.run(["curl", "-fsSL", "-o", str(z), URL]).returncode != 0:
                fail(f"could not download {URL}", 1)
            if hashlib.sha256(z.read_bytes()).hexdigest() != SHA256:
                fail("the downloaded denoiser does not match its checksum", 1)
            part = MODEL.with_name(f"{MODEL.name}.{os.getpid()}.part")
            with zipfile.ZipFile(z) as f:
                part.write_bytes(f.read("rawdenoise-nind/model_bayer.onnx"))
            part.replace(MODEL)
    return MODEL


class Denoiser:
    def __init__(self):
        from onnx2torch import convert
        self.net = convert(str(model_file())).eval().to(DEV)

    def __call__(self, quads: np.ndarray) -> torch.Tensor:
        """Bayer quads (R, G, G, B; half size) -> camera RGB at full size, at the input's level, on the GPU."""
        _, h, w = quads.shape
        step = TILE - 2 * EDGE
        pad = np.pad(quads, ((0, 0), (EDGE, EDGE + TILE), (EDGE, EDGE + TILE)), mode="reflect")
        out = torch.empty((3, 2 * h, 2 * w), dtype=torch.float32, device=DEV)
        with GPU, torch.no_grad():
            for y in range(0, h, step):
                for x in range(0, w, step):
                    o = self.net(torch.from_numpy(pad[None, :, y:y + TILE, x:x + TILE].copy()).to(DEV))[0]
                    ch, cw = min(step, h - y), min(step, w - x)
                    out[:, 2 * y:2 * (y + ch), 2 * x:2 * (x + cw)] = o[:, 2 * EDGE:2 * (EDGE + ch), 2 * EDGE:2 * (EDGE + cw)]
            return out * (float(quads.mean()) / out.mean())


def gauss(x: torch.Tensor, sigma: float) -> torch.Tensor:
    """cv2.GaussianBlur(x, (0, 0), sigma) of a float picture: the same kernel size and the same border."""
    k = int(round(sigma * 8 + 1)) | 1
    g = torch.exp(-((torch.arange(k, device=DEV, dtype=torch.float32) - (k - 1) / 2) ** 2) / (2 * sigma * sigma))
    g = g / g.sum()
    x = TF.conv2d(TF.pad(x[None, None], (k // 2, k // 2, 0, 0), mode="reflect"), g.view(1, 1, 1, k))
    return TF.conv2d(TF.pad(x, (0, 0, k // 2, k // 2), mode="reflect"), g.view(1, 1, k, 1))[0, 0]


def focus_t(y: torch.Tensor) -> torch.Tensor:
    """_birdlight.focus, on the GPU."""
    band = gauss(y, 1.0) - gauss(y, 4.0)
    e = torch.sqrt(gauss(band * band, 6.0)) * 255
    e = gauss(TF.max_pool2d(e[None, None], 9, 1, 4)[0, 0], 4.0)
    t = torch.clamp((e - .3) / .6, 0, 1)
    return t * t * (3 - 2 * t)


def readable(raws: list[str], tmp: Path) -> list[str]:
    """Paths LibRaw can read: the RAWs themselves, or DNGs made from them by Adobe DNG Converter."""
    if libraw_knows(raws[0]):
        return raws
    if not ADOBE.exists():
        fail(f"LibRaw does not know this camera ({Path(raws[0]).suffix}); install Adobe DNG Converter (free) and run this again")
    src = tmp / "raw"                             # a copy: the converter never sees the photo folder
    src.mkdir()
    out = []
    for i, r in enumerate(raws):
        name = f"{i:05d}{Path(r).suffix}"
        shutil.copyfile(r, src / name)
        out.append(str(tmp / f"{i:05d}.dng"))
    for part in range(0, len(raws), 20):
        files = [str(src / f"{i:05d}{Path(raws[i]).suffix}") for i in range(part, min(part + 20, len(raws)))]
        subprocess.run([str(ADOBE), "-c", "-p0", "-d", str(tmp), *files], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    missing = [o for o in out if not Path(o).exists()]
    if missing:
        fail(f"Adobe DNG Converter could not convert {len(missing)} of {len(raws)} RAWs", 1)
    return out


@lru_cache(maxsize=None)
def dng_matrix(path: str) -> tuple:
    """A DNG's own colour matrix (daylight), for cameras LibRaw does not know."""
    r = subprocess.run(["exiftool", "-s3", "-n", "-ColorMatrix2", path], capture_output=True, text=True).stdout.split()
    if len(r) != 9:
        fail(f"no colour matrix in {path}", 1)
    return tuple(float(v) for v in r)


def linear(path: str, net: Denoiser) -> torch.Tensor:
    """The denoised picture in linear sRGB, the whole sensor, on the GPU."""
    with rawpy.imread(path) as r:
        if r.raw_pattern is None or r.raw_pattern.shape != (2, 2):
            fail(f"{path} is not a Bayer RAW")
        raw = r.raw_image_visible.astype(np.float32)
        pattern = [chr(r.color_desc[i]) for i in r.raw_pattern.ravel()]
        black, white = np.array(r.black_level_per_channel, np.float32), float(r.white_level)
        wb, matrix = np.array(r.camera_whitebalance[:3], np.float32), r.rgb_xyz_matrix[:3].astype(float)
    if not np.any(matrix):
        matrix = np.array(dng_matrix(path)).reshape(3, 3)
    if pattern != ["R", "G", "G", "B"]:
        fail(f"this camera's colour pattern ({''.join(pattern)}) is not handled yet")
    raw = raw[:raw.shape[0] // 2 * 2, :raw.shape[1] // 2 * 2]
    raw = np.clip((raw - black.mean()) / (white - black.mean()), 0, 1).astype(np.float32)
    quads = np.stack([raw[0::2, 0::2], raw[0::2, 1::2], raw[1::2, 0::2], raw[1::2, 1::2]])
    to_srgb = matrix @ XYZ
    to_srgb = np.linalg.inv(to_srgb / to_srgb.sum(1, keepdims=True)).astype(np.float32)
    with GPU:
        cam = net(quads)
        balanced = torch.clamp(cam.permute(1, 2, 0) * torch.tensor(wb / wb[1], dtype=torch.float32, device=DEV), max=1)
        return torch.clamp(balanced @ torch.tensor(to_srgb.T, device=DEV), min=0)    # blown light stays white


def small(a: np.ndarray) -> np.ndarray:
    return cv2.resize(a, (a.shape[1] // 8, a.shape[0] // 8), interpolation=cv2.INTER_AREA)


def jpeg(path: str) -> np.ndarray:
    return cv2.imread(path, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)[:, :, ::-1].astype(np.float32) / 255   # as stored, like the RAW


def placing(lin: np.ndarray, j: np.ndarray) -> tuple[int, int]:
    """Where the JPEG's corner sits in the sensor picture."""
    H, W = j.shape[:2]
    ox, oy = (lin.shape[1] - W) // 2, (lin.shape[0] - H) // 2
    if ox < 0 or oy < 0:
        fail(f"the RAW ({lin.shape[1]}x{lin.shape[0]}) is smaller than its JPEG ({W}x{H})")
    detail = lambda y: np.float32(cv2.Laplacian(np.sqrt(np.clip(y, 0, 1)).astype(np.float32), cv2.CV_32F))   # noqa: E731
    cut = (slice(H // 4, 3 * H // 4), slice(W // 4, 3 * W // 4))
    (dx, dy), _ = cv2.phaseCorrelate(detail((lin[oy:oy + H, ox:ox + W] @ K)[cut]), detail((j @ K)[cut]))
    ox, oy = ox - round(dx), oy - round(dy)
    if not (0 <= ox <= lin.shape[1] - W and 0 <= oy <= lin.shape[0] - H):
        fail("the RAW and its JPEG do not line up")
    return ox, oy


def ycc(p: np.ndarray) -> tuple:
    y = p @ K
    return y, p[..., 2] - y, p[..., 0] - y


def terms(y, cb, cr):
    """What the camera's colour may depend on: smooth, so it cannot band or flicker."""
    yield from (np.ones_like(y), y, y * y, cb, cr, y * cb, y * cr, y * y * cb, y * y * cr, cb * cb, cr * cr, cb * cr)


def colour_of(p: np.ndarray, j: np.ndarray) -> np.ndarray:
    """The camera's colour as a function of brightness and colour, every colour counting alike
    (else a sky decides it for the grass)."""
    y, cb, cr = ycc(p)
    bins = np.stack([np.clip(y * 16, 0, 15), np.clip(cb * 32 + 16, 0, 31), np.clip(cr * 32 + 16, 0, 31)], -1).astype(int)
    key = bins[:, 0] * 1024 + bins[:, 1] * 32 + bins[:, 2]
    count = np.bincount(key, minlength=16384)[key]
    w = np.where(count >= 8, count ** -.45, 0)              # squared below: nearly one vote a colour
    X = np.stack(list(terms(y, cb, cr)), -1)
    _, jb, jr = ycc(j)
    keep = np.zeros((X.shape[1], 2))
    keep[3, 0] = keep[4, 1] = 1                             # held towards no change
    A, R = X * w[:, None], np.stack([jb, jr], -1) * w[:, None]
    hold = 1e-3 * np.trace(A.T @ A) / len(keep) * np.eye(len(keep))
    return np.linalg.solve(A.T @ A + hold, A.T @ R + hold @ keep).astype(np.float32)


def developed(lin: torch.Tensor, curve: torch.Tensor, top: float, colour: torch.Tensor) -> torch.Tensor:
    """toned, on the GPU, a strip at a time: a whole 33-megapixel picture at once takes gigabytes.
    curve: the tone curve sampled at CURVE_STEPS + 1 even steps from 0 to top."""
    out = torch.empty(lin.shape, dtype=torch.float32, device=DEV)
    for y in range(0, len(lin), 1168):
        out[y:y + 1168] = toned_t(lin[y:y + 1168], curve, top, colour)
    return out


def toned_t(lin: torch.Tensor, curve: torch.Tensor, top: float, colour: torch.Tensor) -> torch.Tensor:
    """toned, on the GPU: the tone curve read from its table, linearly between steps."""
    y = lin @ KT
    u = torch.clamp(y, 0, top) * (CURVE_STEPS / top)
    i = torch.clamp(u.long(), 0, CURVE_STEPS - 1)
    t = curve[i] + (curve[i + 1] - curve[i]) * (u - i)
    e = torch.where(lin <= .0031308, lin * 12.92, 1.055 * torch.clamp(lin, min=1e-9) ** (1 / 2.4) - .055)
    ye = e @ KT
    pic = t[..., None] + (e - ye[..., None]) * (SATURATION * t / torch.clamp(ye, min=.02))[..., None]
    y = pic @ KT
    cb, cr = pic[..., 2] - y, pic[..., 0] - y
    nb, nr = torch.zeros_like(y), torch.zeros_like(y)
    for k, term in enumerate((torch.ones_like(y), y, y * y, cb, cr, y * cb, y * cr, y * y * cb, y * y * cr, cb * cb, cr * cr, cb * cr)):
        nb += colour[k, 0] * term                 # the terms of terms(), in its order
        nr += colour[k, 1] * term
    r, b = y + nr, y + nb
    return torch.clamp(torch.stack([r, (y - KT[0] * r - KT[2] * b) / KT[1], b], -1), 0, 1)


def toned(lin: np.ndarray, curve, colour: np.ndarray | None) -> np.ndarray:
    y = lin @ K
    t = np.interp(y, *curve).astype(np.float32)
    e = np.where(lin <= .0031308, lin * 12.92, 1.055 * np.maximum(lin, 1e-9) ** (1 / 2.4) - .055).astype(np.float32)
    ye = e @ K
    pic = t[..., None] + (e - ye[..., None]) * (SATURATION * t / np.maximum(ye, .02))[..., None]
    if colour is None:
        return pic.astype(np.float32)
    y, cb, cr = ycc(pic)
    nb, nr = np.zeros_like(y), np.zeros_like(y)
    for k, term in enumerate(terms(y, cb, cr)):
        nb += colour[k, 0] * term
        nr += colour[k, 1] * term
    r, b = y + nr, y + nb
    return np.clip(np.stack([r, (y - K[0] * r - K[2] * b) / K[1], b], -1), 0, 1).astype(np.float32)


def dark_of(j: np.ndarray, box) -> tuple | None:
    """The bird's dark tones in a camera JPEG: in focus, darker than 0.42, inside the ellipse."""
    (y0, y1, x0, x1), m = ellipse(box, j.shape[1], j.shape[0])
    p = j[y0:y1, x0:x1]
    y = p @ K
    core = (m > .9) & (focus(y) > .5) & (y < .42)
    return (p, m, y, core) if core.sum() >= 500 else None


def how_far(pics: list) -> float:
    """One lift amount for the whole burst (frame by frame it would flicker): the smallest that
    brings the bird's dark tones to TARGET in the middle of the sampled frames. Tried on the
    camera's JPEGs, whose tones the development matches."""
    need = []
    for j, box in pics:
        if d := dark_of(j, box):
            p, m, y, core = d
            need.append(next((a for a in AMOUNTS if np.median((lift(p, m, amount=a, floor=FLOOR) @ K)[core]) >= TARGET), AMOUNTS[-1]))
    return float(np.median(need)) if need else AMOUNTS[0]


def tones(pics: list, amount: float, strength: float) -> tuple | None:
    """The bird's dark tones, median of 255, before and after the lift as it is applied: what the
    report says in EV. On the same camera JPEGs as how_far."""
    before, after = [], []
    for j, box in pics:
        if d := dark_of(j, box):
            p, m, y, core = d
            ly = lift(p, m, amount=amount, floor=FLOOR) @ K
            before.append(np.median(y[core]))
            after.append(np.median((y + (ly - y) * strength)[core]))
    return (255 * float(np.median(before)), 255 * float(np.median(after))) if before else None


def main() -> None:
    if sys.argv[1:] == ["--fetch"]:
        model_file()
        print(f"RAW denoiser ready in {SHARE}")
        return
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) == 2 else 2)
    t0 = time.time()
    job = json.loads(Path(sys.argv[1]).read_text())
    todo, strength, turn = job["frames"], float(job.get("lift", 1.0)), int(job.get("turn", 0))
    detail = float(job.get("detail", DETAIL))         # noise reduction: less detail back is smoother

    boxes: list = [None] * len(todo)
    if strength > 0:
        det, last = load(), None
        for i, f in enumerate(todo):              # where the bird is, on the whole picture
            j = cv2.imread(f["jpeg"], cv2.IMREAD_REDUCED_COLOR_4 | cv2.IMREAD_IGNORE_ORIENTATION)
            x = find(det, np.ascontiguousarray(np.rot90(j, turn)), last, 1024, .15)    # stood up, as it was seen
            if x:
                last = ((x["box"][0] + x["box"][2]) / 2, (x["box"][1] + x["box"][3]) / 2)
                b = unturn(x["box"], turn)
                boxes[i] = (b[0] * 4 * j.shape[1], b[1] * 4 * j.shape[0], b[2] * 4 * j.shape[1], b[3] * 4 * j.shape[0])
        known = sum(b is not None for b in boxes)
        if known < max(1, len(todo) // 2):
            fail(f"the bird was found in only {known} of {len(todo)} frames; --lift 0 develops without it")
    weight = fade([b is not None for b in boxes]) * strength
    boxes = tracked(boxes) if strength > 0 else boxes
    print(f"bird found in {sum(w > 0 for w in weight)}/{len(todo)} frames, {time.time() - t0:.0f} s", file=sys.stderr)

    net = Denoiser()
    with tempfile.TemporaryDirectory(prefix="bird2clip-develop-") as tmp:
        paths = readable([f["raw"] for f in todo], Path(tmp))
        print(f"readable, {time.time() - t0:.0f} s", file=sys.stderr)
        # one curve for the whole burst, from six frames spread through it; each is denoised once,
        # kept on disk (in memory six would take gigabytes) and read back for its frame below
        sample = sorted({round(i) for i in np.linspace(0, len(todo) - 1, min(6, len(todo)))})
        at, xs, ys, kept, tiles = None, [], [], {}, []
        for i in sample:
            a, j = linear(paths[i], net), jpeg(todo[i]["jpeg"])
            with GPU:
                a = a.cpu().numpy()
            at = at or placing(a, j)
            a = a[at[1]:at[1] + j.shape[0], at[0]:at[0] + j.shape[1]]
            kept[i] = Path(tmp) / f"{i:05d}.npy"
            np.save(kept[i], a)
            if len(tiles) < 2:                    # where the JPEG lies on the RAW, from two photos
                tiles.append(shifts(np.sqrt(np.clip(a @ K, 0, 1)), np.sqrt(np.clip(j @ K, 0, 1))))
            xs.append(small(a).reshape(-1, 3))
            ys.append(small(j).reshape(-1, 3))
        q = np.linspace(0, 1, 800)
        xs, ys = np.concatenate(xs), np.concatenate(ys)
        xq, yq = np.quantile(xs @ K, q) + np.arange(len(q)) * 1e-9, np.quantile(ys @ K, q)
        curve = (np.r_[0, xq, xq[-1] * 1.5], np.r_[0, yq, min(1, yq[-1] * 1.05)])
        colour = colour_of(toned(xs, curve, None), ys)
        top = float(curve[0][-1])
        curve_t = torch.tensor(np.interp(np.linspace(0, top, CURVE_STEPS + 1), *curve), dtype=torch.float32, device=DEV)
        colour_t = torch.tensor(colour, device=DEV)
        off = np.abs(toned(xs, curve, colour) - ys).mean() * 255
        print(f"tone and colour matched to the camera's: {off:.1f} of 255 off on average", file=sys.stderr)
        H0, W0 = j.shape[:2]
        p = fit(np.concatenate(tiles), W0, H0)
        if p is None:
            onto = None
            print("the JPEG's detail goes back where it was placed: too little texture to measure its shift", file=sys.stderr)
        else:
            dx, dy = field(p, W0, H0)
            print(f"the JPEG moved onto the RAW: {float(np.median(np.hypot(dx, dy))):.1f} px on average, "
                  f"{float(np.hypot(dx, dy).max()):.1f} at most", file=sys.stderr)
            xx, yy = np.meshgrid(np.arange(W0, dtype=np.float32), np.arange(H0, dtype=np.float32))
            onto = cv2.convertMaps(xx + dx, yy + dy, cv2.CV_16SC2)
            del xx, yy, dx, dy
        pics = [(jpeg(todo[i]["jpeg"]), boxes[i]) for i in sample if boxes[i] is not None and weight[i] > 0]
        amount = how_far(pics)
        if strength > 0:
            t = tones(pics, amount, strength)
            print(f"bird lift {amount:.1f}" + (f"; its dark tones, median tone {t[0]:.0f} -> {t[1]:.0f} of 255" if t else ""),
                  file=sys.stderr)

        def one(i: int) -> None:
            f = todo[i]
            j = jpeg(f["jpeg"])
            H, W = j.shape[:2]
            if onto:                              # the JPEG onto the RAW, before its detail goes back
                j = cv2.remap(j, *onto, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
            if i in kept:
                a = np.load(kept[i])
                kept[i].unlink()
                with GPU:
                    a = torch.from_numpy(a).to(DEV)
            else:
                a = linear(paths[i], net)[at[1]:at[1] + H, at[0]:at[0] + W]
            with GPU:
                pic = developed(a, curve_t, top, colour_t)
                del a
                fine = lambda y: y - gauss(y, 2)   # noqa: E731
                yp = pic @ KT                     # only where it is sharp: in the trees it is the JPEG's noise
                jt = torch.from_numpy(j).to(DEV)
                pic = torch.clamp(pic + (detail * focus_t(yp) * (fine(jt @ KT) - fine(yp)))[..., None], 0, 1).cpu().numpy()
                del yp, jt
            if boxes[i] is not None and weight[i] > 0:
                (y0, y1, x0, x1), m = ellipse(boxes[i], W, H)
                p = pic[y0:y1, x0:x1]
                pic[y0:y1, x0:x1] = p + (lift(p, m, amount=amount, floor=FLOOR) - p) * weight[i]
            cv2.imwrite(f["out"], (np.clip(pic, 0, 1)[:, :, ::-1] * 255 + .5).astype(np.uint8),
                        [cv2.IMWRITE_JPEG_QUALITY, 96, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])

        with ThreadPoolExecutor(3) as ex:      # landing: two at once 155 s, three 135 s, at most 6.4 GB (TRIALS.md)
            list(ex.map(one, range(len(todo))))
    print(f"developed {len(todo)} frames, bird opened in {int((weight > 0).sum())}, {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
