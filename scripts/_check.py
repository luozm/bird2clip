"""make.py --check: a quick look at a burst or a video before anything is made, so the user hears
what may go wrong, and chooses, before waiting for a clip.

On a burst: the camera's own JPEGs, the bird found in every frame. On a video: moments through
its length, and for a perched one the camera's drift at 4 frames a second. It finds a bird cut by
the photo's edge or missing (at the start, the end or in the middle), a flight under 15 fps, a
bird that goes further than the frame can follow, several birds, a held-steady video whose camera
moves past 1440's room, and no bird where the framing is set. Each problem comes with its choices,
as make.py's own flags. Then about how long make.py will take, step by step, from this Mac's
earlier runs (_progress.tuned), and one sheet of the frames with the bird marked.

Reads the source only; writes under WORK/check. The numbers are worked out here, not by the agent:
problems_of and drift_room are pure, for the self-test.
"""
from __future__ import annotations

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

BC = Path(__file__).resolve().parent
sys.path.insert(0, str(BC))
from _progress import clock, tuned  # noqa: E402

EDGE = 0.004            # a box this close to the photo's side is cut by it (shares of the photo)
SLOW_FLIGHT = 15        # fps: under it a flight is choppy as shot (DECISIONS.md)
SHARE, TOP = 0.40, 0.8  # follow.py's window: bird width / 0.40, at most 0.8 of the photo's height
MARGIN = 0.04           # follow.py keeps the bird this share of the window inside its edge
CELL = 196              # the sheet: 8 frames a row, 1568 px wide


class Recorder:
    """Stands in for the progress page in a check: keeps the plan, shows nothing."""
    summary = ""

    def __init__(self):
        self.planned: list[tuple] = []

    def plan(self, steps):
        self.planned = list(steps)

    def start(self, *a, **k):
        pass

    def finish(self, *a, **k):
        pass


def spans(flags: list[bool]) -> list[tuple[int, int]]:
    """The runs of True, as (first, last) indexes."""
    out, start = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            out.append((start, i - 1)); start = None
    return out


def where(a: int, b: int, n: int) -> str:
    return "start" if a == 0 else "end" if b == n - 1 else "middle"


def cut(b) -> bool:
    return b is not None and (b[0] <= EDGE or b[1] <= EDGE or b[2] >= 1 - EDGE or b[3] >= 1 - EDGE)


def window(bw: float, SW: int, SH: int, OW: int, OH: int) -> tuple[float, float]:
    """follow.py's window for a bird this wide, in photo pixels."""
    W = max(OW, min(bw / SHARE, min(SW, TOP * SH * OW / OH)))
    W = min(W, SW, SH * OW / OH)
    return W, W * OH / OW


def problems_of(boxes: list, birds: list, SW: int, SH: int, OW: int, OH: int, fps: float | None,
                flying: bool | None) -> dict:
    """What may go wrong with one burst or video, from the bird's box in each frame (shares of the
    photo, None where none was found) and how many birds each frame holds."""
    n = len(boxes)
    found = [b for b in boxes if b]
    out = dict(frames=n, found=len(found), edge=[], missing=[], room=None, several=0, slow=None, mode=flying)
    for kind, flags in (("edge", [cut(b) for b in boxes]), ("missing", [b is None for b in boxes])):
        out[kind] = [dict(first=a, last=b, where=where(a, b, n)) for a, b in spans(flags)]
    out["several"] = sum(1 for k in birds if k and k > 1)
    if flying is not False and fps and fps < SLOW_FLIGHT:
        out["slow"] = fps
    if flying is False or len(found) < 3:
        return out
    px = np.array([[b[0] * SW, b[1] * SH, b[2] * SW, b[3] * SH] if b else [np.nan] * 4 for b in boxes])
    W, H = window(float(np.nanmedian(px[:, 2] - px[:, 0])), SW, SH, OW, OH)
    cx, cy = (px[:, 0] + px[:, 2]) / 2, (px[:, 1] + px[:, 3]) / 2
    off = np.maximum.reduce([W / 2 - cx, cx - (SW - W / 2), H / 2 - cy, cy - (SH - H / 2), np.zeros(n)])
    pinned = [i for i in range(n) if boxes[i] and off[i] > 0.05 * W]
    if len(pinned) < max(2, 0.1 * n):
        return out
    ends = {i for kind in ("edge", "missing") for s in out[kind] if s["where"] != "middle"
            for i in range(s["first"], s["last"] + 1)}
    keep = [i for i in range(n) if boxes[i] and i not in ends]
    room = np.minimum(2 * np.minimum(cx, SW - cx), 2 * np.minimum(cy, SH - cy) * OW / OH)
    Ws = float(np.min(room[keep])) // 2 * 2
    Hs = Ws * OH / OW
    lost = sum(1 for i in keep if px[i, 2] - px[i, 0] > Ws * (1 - 2 * MARGIN) or px[i, 3] - px[i, 1] > Hs * (1 - 2 * MARGIN))
    out["room"] = dict(window=f"{W:.0f}x{H:.0f}", pinned=len(pinned), most_off=round(float(off.max() / W), 2),
                       smaller=f"{Ws:.0f}x{Hs:.0f}", tips_lost=lost, of=len(keep), enlarged=round(OW / Ws, 2) if Ws < OW else 1)
    return out


def drift_room(D: np.ndarray, point: tuple, SW: int, SH: int, W: int, H: int) -> list[int]:
    """The samples where a window of W x H, centred on the bird at the reference and moved with the
    camera (D: the scene's shift from the reference, in photo pixels), would leave the photo."""
    X0 = min(max(point[0] - W / 2, 0), SW - W)
    Y0 = min(max(point[1] - H / 2, 0), SH - H)
    X, Y = X0 + D[:, 0], Y0 + D[:, 1]
    return [i for i in range(len(D)) if X[i] < -1 or X[i] > SW - W + 1 or Y[i] < -1 or Y[i] > SH - H + 1]


def say_frames(s: dict, names: list[str] | None, unit=lambda i: f"frame {i + 1}") -> str:
    a, b = s["first"], s["last"]
    what = unit(a) if a == b else f"{unit(a).replace('frame ', 'frames ')}-{unit(b).split()[-1]}"
    return what + (f" ({names[a]}" + (f"-{names[b]}" if b != a else "") + ")" if names else "")


def lines_of(p: dict, names: list[str] | None, unit, ends: dict, video: bool = False) -> list[str]:
    """The problems, each with its choices as make.py's flags. ends: the flags that leave out the
    start or the end (--first/--last for a burst, --from/--to for a video). The detector misses a
    small or hidden bird, so where it found none the agent looks at the sheet before saying so."""
    out = []
    for s in p["edge"]:
        at, them = say_frames(s, names, unit), "them" if s["last"] > s["first"] else "it"
        out.append(f"the bird is cut by the photo's edge: {at}, in the middle: kept, as leaving it out would make a jump; "
                   "the report says where" if s["where"] == "middle" else
                   f"the bird is cut by the photo's edge: {at}, at the {s['where']}: leave {them} out "
                   f"({ends[s['where']](s)}), or keep {them}")
    if video and p["missing"]:
        gone = ", ".join(say_frames(s, None, unit) for s in p["missing"])
        out.append(f"the detector found the bird at {p['found']} of {p['frames']} moments, not {gone}: look at the sheet. "
                   "If the bird is there, nothing to say. If it leaves: the part with the bird (--from/--to), or all of it")
    for s in [] if video else p["missing"]:
        at, them = say_frames(s, names, unit), "them" if s["last"] > s["first"] else "it"
        if s["where"] == "middle" and s["last"] - s["first"] + 1 < max(3, 0.1 * p["frames"]):
            continue                                # a short gap: the frame keeps its course from either side
        out.append(f"the detector found no bird: {at}, in the middle: look at the sheet; if it is gone, the clip goes on "
                   "and the report says where" if s["where"] == "middle" else
                   f"the detector found no bird: {at}, at the {s['where']}: look at the sheet; if it is not there, "
                   f"leave {them} out ({ends[s['where']](s)}), or keep {them}")
    if p["slow"]:
        out.append(f"in flight at {p['slow']:g} frames a second, under {SLOW_FLIGHT}: choppy as shot, and AI frames break "
                   "at so wide a gap: make it as shot, or not at all")
    r = p["room"]
    if r:
        out.append(f"{'if followed (--flying): ' if video and p['mode'] is None else ''}the bird goes further than the "
                   f"frame can follow: in {r['pinned']} of {p['frames']} {'moments' if video else 'frames'} the "
                   f"{r['window']} frame sits at the photo's edge with the bird off centre (at most {r['most_off']:.0%} of "
                   f"the frame); make it so, or not. "
                   + (f"Holding the body centred needs a {r['smaller']} frame"
                      + (f", enlarged {r['enlarged']:g}x" if r["enlarged"] > 1 else "")
                      + f", a wing tip cut in {r['tips_lost']} of {r['of']} frames (not offered yet)"
                      if r["tips_lost"] <= r["of"] / 3 and r["enlarged"] <= 1.25 else
                      "No smaller frame would hold it centred without cutting the bird: it crosses too much of the photo"))
    if p["several"] >= max(2, 0.3 * p["found"]):
        out.append(f"several birds in {p['several']} of {p['found']} {'moments' if video else 'frames'}: the frame "
                   "stays with the one it finds "
                   "first, and may jump to another")
    return out


def estimate(planned: list[tuple]) -> str:
    steps = [(label, tuned(key, est)) for key, label, est, _ in planned]
    total = sum(t for _, t in steps)
    return f"about {clock(int(round(total, -1)))}: " + ", ".join(f"{label} {clock(int(t))}" for label, t in steps)


def sheet(pictures: list[Path], boxes: list, labels: list[str], dst: Path) -> Path:
    """Every frame, small, the bird boxed: green, red where the photo's edge cuts it; none where none was found."""
    if len(pictures) > 64:
        keep = sorted({round(i * (len(pictures) - 1) / 63) for i in range(64)})
        pictures, boxes, labels = [pictures[i] for i in keep], [boxes[i] for i in keep], [labels[i] for i in keep]
    cols = 8 if len(pictures) > 16 else 4
    cell = 1568 // cols

    def small(p: Path) -> Image.Image:
        im = Image.open(p)
        im.draft("RGB", (cell, cell))
        im = im.convert("RGB")
        return im.resize((cell, round(im.height * cell / im.width)))

    with ThreadPoolExecutor(8) as ex:
        ims = list(ex.map(small, pictures))
    ch = max(i.height for i in ims) + 16
    img = Image.new("RGB", (cols * cell, -(-len(ims) // cols) * ch), "white")
    d = ImageDraw.Draw(img)
    for k, (im, b, label) in enumerate(zip(ims, boxes, labels)):
        x, y = k % cols * cell, k // cols * ch
        img.paste(im, (x, y + 16))
        if b:
            colour = (230, 30, 30) if cut(b) else (40, 200, 60)
            d.rectangle([x + b[0] * im.width, y + 16 + b[1] * im.height, x + b[2] * im.width, y + 16 + b[3] * im.height],
                        outline=colour, width=2)
        d.text((x + 3, y + 1), label + ("" if b else "  no bird"), fill="black", font_size=12)
    img.save(dst, quality=88)
    return dst


def grid_of(ref: Path, dst: Path, width: int = 1568) -> Path:
    """The reference frame, shrunk, with source pixel positions marked every 200 px: one look gives --bird."""
    im = Image.open(ref).convert("RGB")
    k = width / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)))
    d = ImageDraw.Draw(im)
    for v in range(0, max(im.size) * 2, 200):
        x = round(v * k)
        if x < im.width:
            d.line([(x, 0), (x, im.height)], fill=(255, 255, 0), width=1)
            d.text((x + 2, 2), str(v), fill=(255, 255, 0), font_size=13)
        if x < im.height:
            d.line([(0, x), (im.width, x)], fill=(255, 255, 0), width=1)
            d.text((2, x + 2), str(v), fill=(255, 255, 0), font_size=13)
    im.save(dst, quality=88)
    return dst


def marked(ref: Path, point: tuple, dst: Path) -> Path:
    """The reference frame with the bird's centre given by hand circled, for the user to confirm."""
    im = Image.open(ref).convert("RGB")
    k = 1568 / max(im.size)
    x, y = point[0] * k, point[1] * k
    im = im.resize((round(im.width * k), round(im.height * k)))
    d = ImageDraw.Draw(im)
    for r, c in ((26, (0, 0, 0)), (24, (255, 0, 255))):
        d.ellipse([x - r, y - r, x + r, y + r], outline=c, width=4)
    im.save(dst, quality=90)
    return dst


def detect(run, pattern: str, out: Path) -> dict:
    run("finding the bird", ["uv", "run", "-q", BC / "detect.py", pattern, "-o", out, "--overwrite", "--width", "1600"])
    return json.loads(out.read_text())


def burst(a, folder: Path, first: str, last: str, row: dict, work: Path, planned: list, shape: str, size, run) -> list[str]:
    import bursts as B
    check = work / "check"
    frames = next(r for r in B.runs_of(B.frames_of(folder)) if Path(r[0]["name"]).stem == first and Path(r[-1]["name"]).stem == last)
    jpegs = B.save_jpegs(frames, check / "jpegs")
    seq = check / "seq"
    seq.mkdir(exist_ok=True)
    for i, p in enumerate(jpegs):                  # numbered, for the detector to read in order
        link = seq / f"{i + 1:04d}.jpg"
        link.unlink(missing_ok=True)
        link.symlink_to(p)
    doc = detect(run, str(seq / "%04d.jpg"), check / "boxes.json")
    SW, SH = Image.open(jpegs[0]).size
    OW, OH = size
    flying = True if a.flying else False if a.perched else None
    p = problems_of(doc["boxes"], doc.get("birds", []), SW, SH, OW, OH, row["fps"], flying)
    names = [Path(f["name"]).stem for f in frames]
    ends = {"start": lambda s: f"--first {names[s['last'] + 1]}" if s["last"] + 1 < len(names) else "nothing left",
            "end": lambda s: f"--last {names[s['first'] - 1]}" if s["first"] > 0 else "nothing left"}
    shot = frames[0]["t"]
    out = [f"Check: burst {first}..{last}, shot {shot:%Y-%m-%d} at {shot:%H:%M:%S}: {row['frames']} frames at {row['fps']} fps, "
           f"{row['missed']} missed; {SW}x{SH}",
           f"Bird: found in {p['found']} of {p['frames']} frames"]
    probs = lines_of(p, names, lambda i: f"frame {i + 1}", ends)
    out += ["Problems (tell the user before the settings, each with its choices):"] + [f"- {x}" for x in probs] if probs \
        else ["Problems: none found"]
    out.append(f"Time: {estimate(planned)}")
    labels = [f"{i + 1} {n[-4:]}" for i, n in enumerate(names)]
    out.append(f"Sheet: {sheet(jpegs, doc['boxes'], labels, check / 'sheet.jpg')} (every frame; red: cut by the photo's edge)")
    return out


def samples(src: Path, t0: float, t1: float, n: int, dst: Path) -> list[tuple[float, Path]]:
    """n moments evenly through t0..t1, 1600 px wide, full-range JPEGs (a video's limited range is
    converted: ffmpeg's JPEG writer refuses it as it is)."""
    dst.mkdir(parents=True, exist_ok=True)
    ts = [t0 + (k + 0.5) * (t1 - t0) / n for k in range(n)]

    def grab(k: int) -> tuple[float, Path]:
        p = dst / f"{k + 1:04d}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{ts[k]:.3f}", "-i", str(src), "-frames:v", "1",
                        "-vf", "scale=1600:-2:out_range=full,format=yuvj420p", "-update", "1", "-q:v", "3", str(p)],
                       capture_output=True)
        return ts[k], p

    with ThreadPoolExecutor(4) as ex:
        got = list(ex.map(grab, range(n)))
    return [(t, p) for t, p in got if p.exists() and p.stat().st_size]


def drift(src: Path, info: dict, t0: float, t1: float, ref_t: float, point: tuple, patch: tuple) -> tuple[list[float], np.ndarray]:
    """The scene's shift from the reference moment, 4 times a second, by matching the patch around
    the bird as lock.py does (re-centred on the content each time), at 960 px wide."""
    from _frames import Matcher, detail
    s = info["w"] / 960
    w, h = 960, round(info["h"] / s) // 2 * 2
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", str(src),
                             "-vf", f"fps=4,scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                            stdout=subprocess.PIPE)
    grabs = []
    while len(buf := proc.stdout.read(w * h)) == w * h:
        grabs.append(detail(np.frombuffer(buf, np.uint8).reshape(h, w).astype(np.float32)))
    proc.wait()
    if not grabs:
        return [], np.zeros((0, 2))
    ts = [t0 + k / 4 for k in range(len(grabs))]
    r = min(range(len(ts)), key=lambda k: abs(ts[k] - ref_t))
    pw, ph = int(patch[0] / s) // 2 * 2, int(patch[1] / s) // 2 * 2
    rx = min(max(point[0] / s - pw / 2, 0), w - pw)
    ry = min(max(point[1] / s - ph / 2, 0), h - ph)
    m = Matcher(grabs[r][int(ry):int(ry) + ph, int(rx):int(rx) + pw])

    def track(order):
        x, y, pos = rx, ry, {}
        for k in order:
            for _ in range(6):
                xi, yi = int(min(max(round(x), 0), w - pw)), int(min(max(round(y), 0), h - ph))
                dx, dy = m.phase(grabs[k][yi:yi + ph, xi:xi + pw])
                x, y = xi + dx, yi + dy
                if abs(dx) < 0.75 and abs(dy) < 0.75:
                    break
            pos[k] = ((x - rx) * s, (y - ry) * s)
        return pos

    pos = track(range(r, len(grabs))) | track(range(r, -1, -1))
    return ts, np.array([pos[k] for k in range(len(grabs))])


def video(a, src: Path, info: dict, work: Path, planned: list, size_of, run, stop) -> list[str]:
    check = work / "check"
    t0, t1 = a.t0 or 0.0, a.t1 or info["seconds"]
    n = int(min(16, max(6, (t1 - t0) // 1.5)))
    got = samples(src, t0, t1, n, check / "moments")
    if not got:
        stop("no moment of the video could be read")
    ts = [t for t, _ in got]
    seq = check / "seq"
    seq.mkdir(exist_ok=True)
    for i, (_, p) in enumerate(got):
        link = seq / f"{i + 1:04d}.jpg"
        link.unlink(missing_ok=True)
        link.symlink_to(p)
    doc = detect(run, str(seq / "%04d.jpg"), check / "boxes.json")
    SW, SH = info["w"], info["h"]
    flying = True if a.flying else False if a.perched else None
    shape = a.shape or ("4:3" if a.flying else "3:4")
    OW, OH = size_of(shape, a.short or 1440)
    p = problems_of(doc["boxes"], doc.get("birds", []), SW, SH, OW, OH, None, flying)
    p["edge"] = [s for s in p["edge"] if flying]  # a perched bird at a video's edge is the framing's business, below
    stamp = lambda i: f"{int(ts[i] // 60)}:{ts[i] % 60:04.1f}"
    ends = {"start": lambda s: f"--from {ts[s['last'] + 1]:.1f}" if s["last"] + 1 < len(ts) else "nothing left",
            "end": lambda s: f"--to {ts[s['first'] - 1]:.1f}" if s["first"] > 0 else "nothing left"}
    when = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags=creation_time", "-of", "csv=p=0", str(src)],
                          capture_output=True, text=True).stdout.strip()
    shot = when[:10] if when[:4].isdigit() else datetime.fromtimestamp(src.stat().st_mtime).strftime("%Y-%m-%d")
    out = [f"Check: video, shot {shot}, {info['seconds']:.1f} s, {SW}x{SH} at {info['fps']:.2f} fps"
           + (f"; looked at {t0:g}-{t1:g} s" if a.t0 is not None or a.t1 is not None else ""),
           f"Bird: found at {p['found']} of {len(ts)} moments, every {(t1 - t0) / n:.1f} s"]
    probs = lines_of(p, None, lambda i: f"at {stamp(i)}", ends, video=True)
    point_pic = None
    if flying is not True:                         # held steady: where the frame is set, and its room
        ref_i = min(range(len(ts)), key=lambda i: abs(ts[i] - max(a.ref_time, t0)))
        b = doc["boxes"][ref_i]
        if a.bird:
            point = tuple(float(v) for v in a.bird.split(","))
            point_pic = marked(got[ref_i][1], (point[0] * 1600 / SW, point[1] * 1600 / SW), check / "bird_point.jpg")
        elif b:
            point = ((b[0] + b[2]) / 2 * SW, (b[1] + b[3]) / 2 * SH)
        elif any(doc["boxes"]):                    # found at another moment: the frame can be set there
            k = min((i for i, x in enumerate(doc["boxes"]) if x), key=lambda i: abs(i - ref_i))
            b = doc["boxes"][k]
            point = ((b[0] + b[2]) / 2 * SW, (b[1] + b[3]) / 2 * SH)
            probs.append(f"the detector found no bird where the frame is set ({stamp(ref_i)}), but did at {stamp(k)}: "
                         f"set it there (--ref-time {ts[k]:.1f}), or give the bird's centre (--bird X,Y; the check marks it "
                         "for the user to confirm)")
        else:
            point = None
            ref = check / "ref.png"
            run("reading the reference frame", ["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", max(a.ref_time, t0), "-i", src,
                                                 "-frames:v", "1", "-update", "1", ref])
            probs.append(f"no bird found where the frame is set ({stamp(ref_i)}): too small for the detector, or not there. "
                         f"Look at {grid_of(ref, check / 'ref_grid.jpg')} (source pixels marked) and check again with "
                         "--bird X,Y, its centre: the user is shown the point and asked before anything is made")
        if point:
            sizes = [size_of(shape, v) for v in ([a.short] if a.short else [1440, 1080])]
            sizes = [(w, h) for w, h in sizes if w <= SW and h <= SH]
            dts, D = drift(src, info, t0, t1, max(a.ref_time, t0), point, sizes[-1] if sizes else (OW, OH))
            outs = {(w, h): drift_room(D, point, SW, SH, w, h) for w, h in sizes}
            if sizes and outs[sizes[0]]:
                bad = outs[sizes[0]]
                fits = next((min(s) for s in sizes[1:] if not outs[s]), None)
                probs.append(f"{'if held steady (--perched): ' if flying is None else ''}held steady at {min(sizes[0])}, the camera moves past the photo's edge for about "
                             f"{len(bad) / 4:.1f} s ({dts[bad[0]]:.1f}-{dts[bad[-1]]:.1f} s): "
                             + (f"{fits} leaves room (--short {fits}), or keep {min(sizes[0])} with those seconds slipping"
                                if fits else "no size leaves room: the part that fits (--from/--to), or follow (--flying)"))
    out += ["Problems (tell the user before the settings, each with its choices):"] + [f"- {x}" for x in probs] if probs \
        else ["Problems: none found"]
    if point_pic:
        out.append(f"Bird point: {point_pic} (the circle): show it to the user and ask, this point, another, or stop")
    out.append(f"Time: {estimate(planned)}")
    out.append(f"Sheet: {sheet([q for _, q in got], doc['boxes'], [stamp(i) for i in range(len(ts))], check / 'sheet.jpg')}"
               " (moments through the video; red: cut by the photo's edge)")
    return out
