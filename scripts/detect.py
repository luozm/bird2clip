#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["ultralytics==8.4.156", "torch==2.8.0", "torchvision==0.23.0", "numpy>=1.26", "pillow>=10"]
# ///
"""Find the bird in every frame of a clip, for follow.py.

  uv run detect.py WORK/flight.mp4 -o WORK/flight_boxes.json

Takes COCO "bird", and "kite" or "airplane" (a bird in silhouette against sky gets called
either), preferring "bird" and, from frame to frame, the box nearest the last one when there
are several. A frame with no candidate gets no box; follow.py fills it from its neighbours. With
--seed (where the user clicked on the page, in --seed-frame) the clicked bird is followed both ways
from there, held to it rather than to the surest (_track.py); "seed" in the output says whether a bird
was found where they clicked, and its box and centre.
INPUT is anything ffmpeg reads, numbered pictures too (frames/%04d.jpg).

--sheet is for bursts.py list: INPUT is - (a JSON list of {label, pictures} on standard input);
the bird is cropped out of each picture onto labelled sheets (sheet-1.jpg, sheet-2.jpg, ...).

The detector is Ultralytics YOLO11 (yolo11l-seg), licensed AGPL-3.0. It installs itself on
first use: uv fetches the pinned packages (about 1.3 GB) and the model (56 MB, checked) goes
to ~/.local/share/bird2clip (or $BIRD2CLIP_MODELS). After that it runs offline, with
Ultralytics' usage reporting off; no picture leaves the machine.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

from _tools import SHARE  # noqa: E402
from _track import choose, clicked, pick  # noqa: E402
MODEL = SHARE / "yolo11l-seg.pt"
URL = "https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11l-seg.pt"
SHA256 = "cabe90049795dfc9a370b7934d6dec7f6b9e44a20e573b0ff81b7e205512c872"
COLS, ROWS, CELL, LABEL = 5, 8, 150, 18    # a sheet: 40 bursts, two crops each


def fail(msg: str, code: int = 2) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def load():
    """(model, names, wanted class ids, device). Downloads the model the first time."""
    SHARE.mkdir(parents=True, exist_ok=True)
    if not MODEL.exists():
        print(f"installing the bird detector's model (YOLO11, AGPL-3.0, 56 MB) in {SHARE}", file=sys.stderr)
        part = MODEL.with_name(f"{MODEL.name}.{os.getpid()}.part")
        try:
            r = subprocess.run(["curl", "-fsSL", "-o", str(part), URL])
            if r.returncode != 0 or not part.exists():
                fail(f"could not download {URL}", 1)
            if hashlib.sha256(part.read_bytes()).hexdigest() != SHA256:
                fail("the downloaded model does not match its checksum", 1)
            part.replace(MODEL)
        finally:
            part.unlink(missing_ok=True)
    conf = SHARE / "ultralytics"                  # its settings file; nothing in the user's own folders
    conf.mkdir(exist_ok=True)
    os.environ.update(YOLO_OFFLINE="true", YOLO_AUTOINSTALL="false", YOLO_CONFIG_DIR=str(conf), YOLO_VERBOSE="false")
    import torch
    from ultralytics import YOLO
    model = YOLO(str(MODEL))
    device = "mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu"
    return model, model.names, sorted(k for k, v in model.names.items() if v in ("bird", "kite", "airplane")), device


def outline_centre(r, i: int):
    """The middle of the bird's outline (the mask's area), as shares of the picture: steadier than
    the box's, which wings swing (lessons.md); None without an outline."""
    import numpy as np
    try:
        p = np.asarray(r.masks.xyn[i], float)
    except (AttributeError, IndexError, TypeError):
        return None
    if len(p) < 3:
        return None
    x, y = p[:, 0], p[:, 1]
    cross = x * np.roll(y, -1) - np.roll(x, -1) * y
    a = cross.sum() / 2
    if abs(a) < 1e-9:
        return None
    return [float(((x + np.roll(x, -1)) * cross).sum() / (6 * a)), float(((y + np.roll(y, -1)) * cross).sum() / (6 * a))]


def cands(det, img, imgsz: int, conf: float, outline: bool = False):
    """Every candidate in one BGR picture, as shares of its size: [{box, conf, class, centre, i}], and the model's result."""
    model, names, want, device = det
    h, w = img.shape[:2]
    r = model.predict(img, imgsz=imgsz, conf=conf, classes=want, device=device, verbose=False,
                      retina_masks=outline)[0]
    out = []
    for i, (b, c, k) in enumerate(zip(r.boxes.xyxy.tolist(), r.boxes.conf.tolist(), r.boxes.cls.tolist())):
        box = [b[0] / w, b[1] / h, b[2] / w, b[3] / h]
        out.append({"box": box, "conf": round(c, 3), "class": names[int(k)], "i": i,
                    "centre": outline_centre(r, i) or [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2]})
    return out, r


def find(det, img, last, imgsz: int, conf: float, outline: bool = False):
    """The best candidate in one BGR picture, as shares of its size: {box, conf, class} or None;
    with outline, its mask too (0 or 1, the picture's size)."""
    cs, r = cands(det, img, imgsz, conf, outline)
    x = pick(cs, last)
    if x is None:
        return None
    if outline:
        x["mask"] = r.masks.data[x["i"]].cpu().numpy()
    return x


def clip_rows(a) -> tuple[list, dict | None]:
    import numpy as np
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                         "-of", "json", a.input], capture_output=True, text=True)
    if pr.returncode != 0:
        fail(f"ffprobe could not read {a.input}")
    info = json.loads(pr.stdout)["streams"][0]
    W, H = info["width"], info["height"]
    w = min(a.width, W) // 2 * 2
    h = round(H * w / W) // 2 * 2
    det = load()
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-i", a.input, "-map", "0:v:0", "-fps_mode", "passthrough",
                             "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    every = []
    while True:
        buf = proc.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        every.append(cands(det, np.frombuffer(buf, np.uint8).reshape(h, w, 3), a.imgsz, a.conf)[0])
    if proc.wait() != 0:
        fail(f"ffmpeg could not read all of {a.input}", 1)
    seed, hit = None, None
    if a.seed:
        fx, fy = (float(v) for v in a.seed.split(","))
        seed = (fx, fy, a.seed_frame)
        x = clicked(every[min(max(a.seed_frame, 0), len(every) - 1)], fx, fy) if every else None
        hit = dict(hit=x is not None, box=x["box"] if x else None, centre=x["centre"] if x else None)
    return choose(every, seed, a.seed_step), hit


def opened(path: str, width: int):
    from PIL import Image
    im = Image.open(path)
    im.draft("RGB", (width, width))               # decode a big JPEG small: much faster
    im = im.convert("RGB")
    return im, im.resize((width, round(im.height * width / im.width))) if im.width > width else im


def crop(det, im, small, a):
    """(the bird with some of what is around it, or the whole picture; whether it was found)."""
    import numpy as np
    from PIL import ImageOps
    x = find(det, np.ascontiguousarray(np.asarray(small)[:, :, ::-1]), None, a.imgsz, a.conf)
    if x is None:
        return ImageOps.pad(im, (CELL, CELL)), False
    b = x["box"]
    side = min(max(1.6 * max((b[2] - b[0]) * im.width, (b[3] - b[1]) * im.height), CELL), im.width, im.height)
    x0 = min(max((b[0] + b[2]) / 2 * im.width - side / 2, 0), im.width - side)
    y0 = min(max((b[1] + b[3]) / 2 * im.height - side / 2, 0), im.height - side)
    return im.crop((round(x0), round(y0), round(x0 + side), round(y0 + side))).resize((CELL, CELL)), True


def sheets(a) -> list[Path]:
    from PIL import Image, ImageDraw
    det, out = load(), Path(a.output)             # loads while bursts.py is still reading the folder
    text = sys.stdin.read()
    if not text:
        fail("nothing to show: bursts.py stopped before it sent any pictures")
    jobs = json.loads(text)
    made = []
    with ThreadPoolExecutor(8) as ex:
        for page in range(0, len(jobs), COLS * ROWS):
            part = jobs[page:page + COLS * ROWS]
            pics = ex.map(lambda p: opened(p, a.width), [p for job in part for p in job["pictures"]])
            img = Image.new("RGB", (COLS * (2 * CELL + 6), -(-len(part) // COLS) * (CELL + LABEL)), "white")
            draw = ImageDraw.Draw(img)
            for i, job in enumerate(part):
                x, y = i % COLS * (2 * CELL + 6), i // COLS * (CELL + LABEL)
                found = 0
                for j in range(len(job["pictures"])):
                    pic, ok = crop(det, *next(pics), a)
                    img.paste(pic, (x + j * CELL, y + LABEL))
                    found += ok
                draw.text((x + 2, y + 2), job["label"] + ("" if found else "  no bird found"), fill="black", font_size=13)
            dst = out.with_name(f"{out.stem}-{len(made) + 1}{out.suffix}")
            img.save(dst, quality=90)
            made.append(dst)
    return made


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", nargs="?")
    ap.add_argument("-o", "--output")
    ap.add_argument("--fetch", action="store_true", help="only install the model and what runs it (setup.sh)")
    ap.add_argument("--sheet", action="store_true", help="INPUT is bursts.py's list of pictures: crop the birds onto sheets")
    ap.add_argument("--width", type=int, default=1600, help="frames are shrunk to this width first (default 1600)")
    ap.add_argument("--imgsz", type=int, help="the size the model looks at (default 1024; 640 for a sheet)")
    ap.add_argument("--conf", type=float, default=0.15)
    ap.add_argument("--seed", help="FX,FY, shares of the picture: where the user clicked on the bird to follow, in --seed-frame")
    ap.add_argument("--seed-frame", type=int, default=0, help="the frame --seed was given in, numbered from 0")
    ap.add_argument("--seed-step", type=float, default=0.12,
                    help="how far the clicked bird may move from one picture to the next, a share of the picture "
                         "(0.12 for frames in a row; more for moments far apart)")
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    if a.fetch:
        load()
        print(f"bird finder ready in {SHARE}")
        return
    if not a.input or not a.output:
        ap.error("give INPUT and -o")
    a.imgsz = a.imgsz or (640 if a.sheet else 1024)
    out = Path(a.output)
    if out.exists() and not a.overwrite:
        fail(f"{out} exists (add --overwrite)")
    if a.sheet:
        print("\n".join(str(p) for p in sheets(a)))
        return
    t0 = time.time()
    rows, hit = clip_rows(a)
    doc = {"source": a.input, "boxes": [x["box"] if x else None for x in rows],
           "seed": hit,                                 # with --seed: whether a bird was found where the user clicked
           "conf": [x["conf"] if x else None for x in rows], "class": [x["class"] if x else None for x in rows],
           "birds": [x["birds"] if x else 0 for x in rows],     # those at least a quarter the size of the one followed
           "centres": [x["centre"] if x else None for x in rows]}
    out.write_text(json.dumps(doc))
    print(f"bird found in {sum(1 for x in rows if x)}/{len(rows)} frames in {time.time() - t0:.0f} s -> {out}")


if __name__ == "__main__":
    main()
