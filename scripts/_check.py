"""make.py --check: a quick look at a burst or a video before anything is made, so the user hears
what may go wrong, and chooses, before waiting for a clip.

On a burst: the camera's own JPEGs, the bird found in every frame. On a video: moments through
its length, and for a perched one the camera's drift at 4 frames a second. It finds a bird cut by
the photo's edge or missing (at the start, the end or in the middle), a flight under 15 fps, a
bird that goes further than the frame can follow, spread wings wider than the frame, several birds, a held-steady video whose camera
moves past 1440's room, and no bird where the framing is set. Each problem comes with its choices,
as make.py's own flags. Then about how long make.py will take, step by step, from this Mac's
earlier runs (_progress.tuned), and one sheet: the bird large in a few frames, then every frame.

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
from _frames import EDGE, centred_room  # noqa: E402
from _progress import clock, tuned  # noqa: E402
from _tools import SHARE as TOOLS  # noqa: E402

SLOW_FLIGHT = 15        # fps: under it a flight is choppy as shot (DECISIONS.md)
SHARE, TOP = 0.40, 0.8  # follow.py's window: bird width / 0.40, at most 0.8 of the photo's height
MARGIN = 0.04           # follow.py keeps the bird this share of the window inside its edge
CELL = 196              # the sheet: 8 frames a row, 1568 px wide
SOURCE = {"clean": "the camera's JPEGs (noise {noise} of 255, the bird needs at most the least lift): sharper than the RAW developed",
          "noise": "the RAW (noise {noise} of 255): AI noise reduction makes it cleaner",
          "dark": "the RAW (the bird needs a lift of {lift}): its dark tones stay clean"}


class Recorder:
    """Stands in for the progress a make keeps, in a check: keeps the plan, shows nothing."""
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
                flying: bool | None, centres: list | None = None) -> dict:
    """What may go wrong with one burst or video, from the bird's box in each frame (shares of the
    photo, None where none was found), how many birds each frame holds, and the middle of its
    outline (what follow.py follows; the box's middle where there is none)."""
    n = len(boxes)
    found = [b for b in boxes if b]
    out = dict(frames=n, found=len(found), edge=[], missing=[], room=None, several=0, slow=None, mode=flying, wide=[])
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
    for i, c in enumerate(centres or []):
        if c and boxes[i]:
            cx[i], cy[i] = c[0] * SW, c[1] * SH
    bw, bh = px[:, 2] - px[:, 0], px[:, 3] - px[:, 1]
    out["wide"] = [i for i in range(n) if boxes[i] and not cut(boxes[i])       # spread wings: the frame can't hold them
                   and (bw[i] > W * (1 - 2 * MARGIN) or bh[i] > H * (1 - 2 * MARGIN))]
    off = np.maximum.reduce([W / 2 - cx, cx - (SW - W / 2), H / 2 - cy, cy - (SH - H / 2), np.zeros(n)])
    pinned = [i for i in range(n) if boxes[i] and off[i] > 0.05 * W]
    if len(pinned) < max(2, 0.1 * n):
        return out
    ends = {i for kind in ("edge", "missing") for s in out[kind] if s["where"] != "middle"
            for i in range(s["first"], s["last"] + 1)}
    keep = [i for i in range(n) if boxes[i] and i not in ends]
    room = centred_room(cx, cy, SW, SH, OW, OH)
    Ws = float(np.min(room[keep])) // 2 * 2
    Hs = Ws * OH / OW
    lost = sum(1 for i in keep if px[i, 2] - px[i, 0] > Ws * (1 - 2 * MARGIN) or px[i, 3] - px[i, 1] > Hs * (1 - 2 * MARGIN))
    out["room"] = dict(window=f"{W:.0f}x{H:.0f}", pinned=len(pinned), most_off=round(float(off.max() / W), 2),
                       smaller=f"{Ws:.0f}x{Hs:.0f}", tips_lost=lost, of=len(keep), enlarged=round(OW / Ws, 2) if Ws < OW else 1)
    return out


def body_ok(r: dict) -> bool:
    """Whether a frame holding the body in the middle is worth offering: few wing tips cut, little enlarged."""
    return r["tips_lost"] <= r["of"] / 3 and r["enlarged"] <= 1.25


def last_choices(p: dict | None = None, video: bool = False) -> tuple[str, str]:
    """What the user chose last time, other than the defaults (make.py keeps it), as the page offers it
    again; and what of it this check rules out, not carried over: in a flight under 15 fps, slow motion
    and skipped frames filled by AI (AI frames break at so wide a gap). Never the framing, which is
    the bird's (an older settings file may hold it), nor the source, which the photos' noise decides, nor slow motion on a video, which slows a lot:
    the fresh-account test carried both to an owl video through Claude (TRIALS.md, 2026-12-11)."""
    try:
        last = json.loads((TOOLS / "settings.json").read_text()).get("last") or {}
    except (OSError, ValueError):
        last = {}
    last = {k: v for k, v in last.items() if k not in ("--frame", "--jpeg") and not (video and k == "--slow")}
    out = {"--slow", "--fill"} if p and p.get("slow") else set()
    said = lambda d: " ".join(k if v is True else f"{k} {v}" for k, v in d.items())  # noqa: E731
    return (said({k: v for k, v in last.items() if k not in out}),
            said({k: v for k, v in last.items() if k in out and (k != "--fill" or v == "on")}))


def first_ask(p: dict, names: list[str] | None, unit) -> str | None:
    """What decides whether a burst is worth making at all, asked alone and first, not making it by
    default (DECISIONS.md): a flight under 15 fps, choppy as shot, AI frames breaking at that gap;
    the bird cut by the photo's own edge in the middle, where leaving photos out would make a jump."""
    why = []
    if p["slow"]:
        why.append(f"in flight at {p['slow']:g} frames a second, under {SLOW_FLIGHT}: choppy as shot, and AI frames "
                   "break at so wide a gap")
    mid = [say_frames(s, names, unit) for s in p["edge"] if s["where"] == "middle"]
    if mid:
        why.append(f"the bird is cut by the photo's edge in the middle: {', '.join(mid)}; leaving them out would make a jump")
    return ("better posted as photos: " + "; ".join(why) + ". The page asks this alone, first: not making it, posted as "
            "photos (the default), or making it anyway; say it first, in its words, with its default"
            ) if why else None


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
        if s["where"] == "middle" and not video:
            continue                                # asked first, as deciding whether to make it at all
        at, them = say_frames(s, names, unit), "them" if s["last"] > s["first"] else "it"
        out.append(f"the bird is cut by the photo's edge: {at}, in the middle: kept, as leaving it out would make a jump; "
                   "the report says where" if s["where"] == "middle" else
                   f"the bird is cut by the photo's edge: {at}, at the {s['where']}: leave {them} out "
                   f"({ends[s['where']](s)}), or keep {them}")
    if video and p["missing"]:
        gone = ", ".join(say_frames(s, None, unit) for s in p["missing"])
        out.append(f"the detector found the bird at {p['found']} of {p['frames']} moments, not {gone}: look at the sheet. "
                   "If the bird is there, nothing to say. If it leaves: the part with the bird (--from/--to), or all of it, "
                   "or follow it (--flying)")
    for s in [] if video else p["missing"]:
        at, them = say_frames(s, names, unit), "them" if s["last"] > s["first"] else "it"
        if s["where"] == "middle" and s["last"] - s["first"] + 1 < max(3, 0.1 * p["frames"]):
            continue                                # a short gap: the frame keeps its course from either side
        out.append(f"the detector found no bird: {at}, in the middle: look at the sheet; if it is gone, the clip goes on "
                   "and the report says where" if s["where"] == "middle" else
                   f"the detector found no bird: {at}, at the {s['where']}: look at the sheet; if it is not there, "
                   f"leave {them} out ({ends[s['where']](s)}), or keep {them}")
    if p.get("wide"):
        s = dict(first=p["wide"][0], last=p["wide"][-1])
        out.append(f"spread wings wider than the frame in {len(p['wide'])} of {p['found']} {'moments' if video else 'frames'} "
                   f"(from {say_frames(dict(s, last=s['first']), names, unit)}): a wing tip cut there; make it so, or not at all")
    r = p["room"]
    if r:
        out.append(f"{'if followed (--flying): ' if video and p['mode'] is None else ''}the bird goes further than the "
                   f"frame can follow: in {r['pinned']} of {p['frames']} {'moments' if video else 'frames'} the "
                   f"{r['window']} frame sits at the photo's edge with the bird off centre (at most {r['most_off']:.0%} of "
                   f"the frame). "
                   + (f"By default, the body held in the middle in a smaller {r['smaller']} frame (--frame body)"
                      + (f", enlarged {r['enlarged']:g}x" if r["enlarged"] > 1 else "")
                      + f", a wing tip cut in {r['tips_lost']} of {r['of']} frames; or the whole bird, off centre at times"
                      if body_ok(r) else
                      "No smaller frame would hold it centred without cutting the bird, as it crosses too much of the "
                      "photo: the whole bird, off centre at times, or not at all"))
    if p["several"] >= max(2, 0.3 * p["found"]):
        out.append(f"several birds in {p['several']} of {p['found']} {'moments' if video else 'frames'}: by default the "
                   "camera's own pan kept, its shake out, a little cropped (--frame pan; where moving water or the flock keeps "
                   "the camera's movement from being measured, the page says so before anything is made); or following one "
                   "bird, the one the user clicks on the page (--flying)")
    return out


def offer_problems(p: dict, at, ends: dict, video: bool = False) -> list[dict]:
    """The problems lines_of says, as data for the workbench page (bench.py words them): each kind,
    where, and each choice as the settings it sets, the default first. at(s): a span as the user
    reads it (photos 5-6, or 0:03.2); ends[where](s): the setting that leaves that end out, or None."""
    out = []
    for s in p["edge"]:
        n = s["last"] - s["first"] + 1
        if s["where"] == "middle":
            if video:
                out.append(dict(kind="edge_middle", at=at(s), n=n, span=[s["first"], s["last"]]))
            continue
        e = ends[s["where"]](s)
        out.append(dict(kind="edge", where=s["where"], at=at(s), n=n, span=[s["first"], s["last"]], choices=(
            [dict(id="leave", set={e[0]: e[1]}), dict(id="keep", set={e[0]: None})] if e else [])))
    for s in [] if video else p["missing"]:
        if s["where"] == "middle" and s["last"] - s["first"] + 1 < max(3, 0.1 * p["frames"]):
            continue
        e = ends[s["where"]](s) if s["where"] != "middle" else None
        out.append(dict(kind="missing", where=s["where"], at=at(s), n=s["last"] - s["first"] + 1, span=[s["first"], s["last"]], choices=(
            [dict(id="keep", set={e[0]: None}), dict(id="leave", set={e[0]: e[1]})] if e else [])))
    if video and p["missing"]:
        out.append(dict(kind="video_missing", found=p["found"], of=p["frames"]))
    if p.get("wide"):
        out.append(dict(kind="wide", n=len(p["wide"]), of=p["found"], frames=p["wide"],
                        choices=[dict(id="make", set={}), dict(id="skip", set={"skip": True})]))
    r = p["room"]
    if r:
        out.append(dict(kind="room", pinned=r["pinned"], of=p["frames"], tips=r["tips_lost"], tips_of=r["of"], smaller=r["smaller"],
                        enlarged=r["enlarged"], body=body_ok(r), choices=(
                            [dict(id="body", set={"framing": "body"}), dict(id="whole", set={"framing": "follow"})] if body_ok(r)
                            else [dict(id="whole", set={"framing": "follow"}), dict(id="skip", set={"skip": True})])))
    if p["several"] >= max(2, 0.3 * p["found"]):
        out.append(dict(kind="several", n=p["several"], of=p["found"], choices=[
            dict(id="pan", set={"framing": "pan"}), dict(id="follow", set={"framing": "follow"})]))
    return out


def estimate(planned: list[tuple]) -> str:
    steps = [(label, tuned(key, est)) for key, label, est, _ in planned]
    total = sum(t for _, t in steps)
    return f"about {clock(int(round(total, -1)))}: " + ", ".join(f"{label} {clock(int(t))}" for label, t in steps)


GREEN, RED = (40, 200, 60), (230, 30, 30)
SHEET = ("what you look at (the user sees every photo on the workbench page, the frame drawn on it): the bird large on top, every frame below; "
         "green: the bird found; red: cut by the photo's edge; no box: the detector missed it there, shown large where it "
         "was in the nearest frame (look before saying it isn't there)")
BIG, LARGE = 4, 1568 // 2   # the bird large in up to 4 frames, 2 a row; one source pixel shown at most 1.5x


def nearest(boxes: list) -> list[tuple]:
    """Each frame's box and whether the detector found the bird there; where it did not, the box of
    the nearest frame where it did (the one before on a tie), to show that part large: a bird missed
    is rarely a bird gone. Not drawn: where the camera moved, it marks the wrong place."""
    found = [i for i, b in enumerate(boxes) if b]
    return [(b, True) if b else (boxes[min(found, key=lambda j: (abs(j - i), j > i))], False) if found else (None, False)
            for i, b in enumerate(boxes)]


def shown_large(boxes: list, n: int = BIG) -> list[int]:
    """The frames shown large: where the photo's edge first cuts the bird, where the detector first
    misses it, then frames spread through the rest."""
    found = [i for i, b in enumerate(boxes) if b]
    if not found:
        return []
    firsts = [a for flags in ([cut(b) for b in boxes], [not b for b in boxes]) for a, _ in spans(flags)]
    spread = [found[round(k * (len(found) - 1) / max(1, n - 1))] for k in range(n)]
    out: list[int] = []
    for i in firsts + spread:
        if i not in out:
            out.append(i)
    return sorted(out[:n])


def crop_of(boxes: list, SW: int, SH: int) -> tuple[float, float]:
    """One crop for the sheet, 4:3: twice the bird, no smaller than shows a source
    pixel at 1.5x, inside the photo."""
    found = [b for b in boxes if b]
    bw = float(np.median([(b[2] - b[0]) * SW for b in found]))
    bh = float(np.median([(b[3] - b[1]) * SH for b in found]))
    w = min(max(2 * bw, 2 * bh * 4 / 3, LARGE / 1.5), SW, SH * 4 / 3)
    return w, w * 3 / 4


def outline(d: ImageDraw.ImageDraw, b, found: bool, at: tuple, x: float, y: float, w: float, h: float, pad: int = 0,
            width: int = 2) -> None:
    """The bird's box b (shares of the photo) drawn where its part at (x0, y0, x1, y1) of the photo is shown."""
    if not found:
        return
    rw, rh = at[2] - at[0], at[3] - at[1]
    q = [(b[0] - at[0]) / rw, (b[1] - at[1]) / rh, (b[2] - at[0]) / rw, (b[3] - at[1]) / rh]
    d.rectangle([x + q[0] * w - pad, y + q[1] * h - pad, x + q[2] * w + pad, y + q[3] * h + pad],
                outline=RED if cut(b) else GREEN, width=width)


def sheet(pictures: list[Path], boxes: list, labels: list[str], dst: Path, size: tuple[int, int] | None = None,
          crop=None) -> Path:
    """The bird large, cropped from full-size frames, in up to 4 frames, then every frame small: what
    the user is shown first, and what Claude reads. Its box: green, red where the photo's edge cuts
    it; none where the detector missed it, never "no bird", as the bird is most often there. size: the source's, when pictures are smaller; crop(i, (x0, y0, x1,
    y1)) gives that part of frame i, in shares of the frame, at full size (a video's)."""
    SW, SH = size or Image.open(pictures[0]).size
    every, named = nearest(boxes), labels
    marks, parts = every, []

    def from_picture(i: int, r: tuple) -> Image.Image:
        im = Image.open(pictures[i]).convert("RGB")
        return im.crop((round(r[0] * im.width), round(r[1] * im.height), round(r[2] * im.width), round(r[3] * im.height)))

    big = []
    if (large := shown_large(boxes)):
        w, h = crop_of(boxes, SW, SH)
        for i in large:
            b = marks[i][0]
            x0 = min(max((b[0] + b[2]) / 2 * SW - w / 2, 0), SW - w)
            y0 = min(max((b[1] + b[3]) / 2 * SH - h / 2, 0), SH - h)
            big.append((i, (x0 / SW, y0 / SH, (x0 + w) / SW, (y0 + h) / SH)))
        with ThreadPoolExecutor(4) as ex:
            parts = list(ex.map(lambda ir: (crop and crop(*ir)) or from_picture(*ir), big))
    if len(pictures) > 64:
        keep = sorted({round(i * (len(pictures) - 1) / 63) for i in range(64)})
        pictures, marks, labels = [pictures[i] for i in keep], [every[i] for i in keep], [labels[i] for i in keep]
    cols = 4 if len(pictures) <= 4 else 8 if len(pictures) <= 32 else 12
    cell = 1568 // cols

    def small(p: Path) -> Image.Image:
        im = Image.open(p)
        im.draft("RGB", (cell, cell))
        im = im.convert("RGB")
        return im.resize((cell, round(im.height * cell / im.width)))

    with ThreadPoolExecutor(8) as ex:
        ims = list(ex.map(small, pictures))
    cw, chh = LARGE - 4, (LARGE - 4) * 3 // 4
    top = -(-len(big) // 2) * (chh + 4) + (8 if big else 0)
    ch = max(i.height for i in ims) + 16
    img = Image.new("RGB", (cols * cell, top + -(-len(ims) // cols) * ch), "white")
    d = ImageDraw.Draw(img)
    for k, ((i, r), part) in enumerate(zip(big, parts)):
        x, y = k % 2 * LARGE, k // 2 * (chh + 4)
        img.paste(part.convert("RGB").resize((cw, chh), Image.LANCZOS), (x, y))
        outline(d, *every[i], r, x, y, cw, chh, pad=6, width=3)
        d.rectangle([x, y, x + d.textlength(named[i], font_size=16) + 10, y + 22], fill="white")
        d.text((x + 5, y + 2), named[i], fill="black", font_size=16)
    for k, (im, (b, found), label) in enumerate(zip(ims, marks, labels)):
        x, y = k % cols * cell, top + k // cols * ch
        img.paste(im, (x, y + 16))
        if b:
            outline(d, b, found, (0, 0, 1, 1), x, y + 16, im.width, im.height)
        d.text((x + 3, y + 1), label, fill="black", font_size=12)
    img.save(dst, quality=88)
    return dst


def video_part(src: Path, t: float, SW: int, SH: int, r: tuple, dst: Path) -> Image.Image | None:
    """Part r (shares) of the video's frame at t, at full size: a small owl in 4K is a few pixels in a
    sample 1600 px wide."""
    x, y = round(r[0] * SW), round(r[1] * SH)
    w, h = round((r[2] - r[0]) * SW) // 2 * 2, round((r[3] - r[1]) * SH) // 2 * 2
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", "-vf",
                    f"crop={w}:{h}:{x}:{y},scale=w=iw:h=ih:out_range=full,format=yuvj420p", "-update", "1", "-q:v", "2", str(dst)],
                   capture_output=True)
    return Image.open(dst) if dst.exists() and dst.stat().st_size else None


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


def detect(run, pattern: str, out: Path, seed: tuple | None = None) -> dict:
    """The bird in each picture; seed (FX,FY, k): followed from the one the user clicked in picture k."""
    run("finding the bird", ["sh", BC / "run.sh", "detect.py", pattern, "-o", out, "--overwrite", "--width", "1600"]
        + (["--seed", seed[0], "--seed-frame", str(seed[1]), "--seed-step", "0.4"] if seed else []))   # moments far apart
    return json.loads(out.read_text())


def point_of(a, k: int, at, doc: dict) -> dict | None:
    """Where the user clicked on the bird (make.py --point), as the page shows it again: shares, and where; and
    whether a bird was found there (hit), with its centre (cx, cy), which the clip is then set from."""
    if not a.point:
        return None
    fx, fy = (float(v) for v in a.point.split(","))
    seed = doc.get("seed") or {}
    c = seed.get("centre") if seed.get("hit") else None
    return dict(x=fx, y=fy, at=at, k=k, hit=bool(c), **(dict(cx=round(c[0], 4), cy=round(c[1], 4)) if c else {}))


def burst(a, folder: Path, first: str, last: str, row: dict, work: Path, planned: list, shape: str, size, run,
          replan=None) -> list[str]:
    import bursts as B
    check = work / "check"
    frames = B.part(B.runs_of(B.frames_of(folder)), first, last)
    jpegs = B.stood_up(frames, B.save_jpegs(frames, check / "jpegs"), check / "up")   # as seen, if shot upright
    seq = check / "seq"
    seq.mkdir(exist_ok=True)
    for i, p in enumerate(jpegs):                  # numbered, for the detector to read in order
        link = seq / f"{i + 1:04d}.jpg"
        link.unlink(missing_ok=True)
        link.symlink_to(p)
    names = [Path(f["name"]).stem for f in frames]
    k_point = names.index(a.point_at) if a.point and a.point_at in names else 0
    doc = detect(run, str(seq / "%04d.jpg"), check / "boxes.json", (a.point, k_point) if a.point else None)
    exposure = measured(run, jpegs, doc["boxes"], check)
    if replan:                                     # timed for the source chosen by default, not always the RAW
        planned = replan(exposure["source"] == "raw")
    SW, SH = Image.open(jpegs[0]).size
    OW, OH = size
    flying = True if a.flying else False if a.perched else None
    p = problems_of(doc["boxes"], doc.get("birds", []), SW, SH, OW, OH, row["fps"], flying, doc.get("centres"))
    ends = {"start": lambda s: f"--first {names[s['last'] + 1]}" if s["last"] + 1 < len(names) else "nothing left",
            "end": lambda s: f"--last {names[s['first'] - 1]}" if s["first"] > 0 else "nothing left"}
    shot = frames[0]["t"]
    out = [f"Check: burst {first}..{last}, shot {shot:%Y-%m-%d} at {shot:%H:%M:%S}: {row['frames']} frames at {row['fps']} fps, "
           f"{row['missed']} missed; {SW}x{SH}",
           f"Bird: found in {p['found']} of {p['frames']} frames"]
    probs = lines_of(p, names, lambda i: f"frame {i + 1}", ends)
    if (ask := first_ask(p, names, lambda i: f"frame {i + 1}")):
        out.append(f"Ask first: {ask}")
    out += ["Problems (the page shows each with its choices, the default first; say each in a line):"] + [f"- {x}" for x in probs] \
        if probs else ["Problems: none found"]
    out.append("Source by default: " + SOURCE[exposure["why"]].format(**exposure))
    if p["slow"]:
        out.append(f"Not offered: slow motion, and skipped frames filled by AI (in flight under {SLOW_FLIGHT} fps, AI frames "
                   "break at so wide a gap): list them as not for this burst, saying why")
    ai = ([f"smoothing {row['fps']:g} to 30 fps if perched (--cannot smooth)"] if row["fps"] < 30 and flying is not True
               else []) + ([f"the {row['missed']} skipped frames filled (--cannot fill)"] if row["missed"] and not p["slow"] else [])
    if ai:
        out.append(f"AI frames between photos: {'; '.join(ai)}. Before offering, look at the bird in every photo "
                   f"(bench.py look {work}): where it changes between two photos more than a small move (turns its head, "
                   "opens or folds its wings, takes off), AI frames there break; offer with that --cannot and why, in the "
                   "user's words: the page makes it without them by default and says why")
    last, dropped = last_choices(p)
    if last:
        out.append(f"Last time the user chose: {last} (the page sets these itself: pass none of them to bench.py offer)")
    if dropped:
        out.append(f"Not carried over from last time: {dropped} (ruled out above: say so in a few words)")
    out.append(f"Time: {estimate(planned)}")
    labels = [f"{i + 1} {n[-4:]}" for i, n in enumerate(names)]
    out.append(f"Sheet: {sheet(jpegs, doc['boxes'], labels, check / 'sheet.jpg')} ({SHEET})")
    photos = lambda s: f"{s['first'] + 1}" if s["first"] == s["last"] else f"{s['first'] + 1}–{s['last'] + 1}"  # noqa: E731
    data_ends = {"start": lambda s: ("first", names[s["last"] + 1]) if s["last"] + 1 < len(names) else None,
                 "end": lambda s: ("last", names[s["first"] - 1]) if s["first"] > 0 else None}
    why = ([dict(kind="slow", fps=p["slow"])] if p["slow"] else []) + (
        [dict(kind="edge_middle", at=", ".join(photos(s) for s in mid))]
        if (mid := [s for s in p["edge"] if s["where"] == "middle"]) else [])
    write_offer(check, dict(kind="burst", source=str(folder), first=names[0], last=names[-1], names=names, frames=row["frames"],
                            missed=row["missed"], fps=row["fps"], shot=f"{shot:%Y-%m-%d %H:%M}", size=[SW, SH],
                            camera=row.get("camera"), flying=flying, slow_flight=bool(p["slow"]), ask_first=why or None,
                            times=[round((f["t"] - shot).total_seconds(), 3) for f in frames],
                            problems=offer_problems(p, photos, data_ends), sheet=str(check / "sheet.jpg"),
                            point=point_of(a, k_point, a.point_at, doc), checked_shape=shape, exposure=exposure))
    return out


def measured(run, jpegs: list, boxes: list, check: Path) -> dict:
    """The camera's JPEGs measured (shadows.py --measure): their noise, the bird's lift, the source to make them from."""
    job = check / "measure.json"
    job.write_text(json.dumps(dict(pictures=[str(p) for p in jpegs], boxes=boxes)))
    r = run("measuring the photos", ["sh", BC / "run.sh", "shadows.py", "--measure", job])
    return json.loads(r.stdout[r.stdout.index("{"):r.stdout.rindex("}") + 1])


def write_offer(check: Path, offer: dict) -> None:
    """The check as data, for the workbench page: what was found and what each choice sets."""
    tmp = check / "offer.json.tmp"
    tmp.write_text(json.dumps(offer, indent=1, default=str))
    tmp.replace(check / "offer.json")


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


PAN_FRAMES = 120        # the camera's movement is measured on this many frames in a row, from the middle


def pan_measured(offer: dict, check: Path) -> dict:
    """Whether the camera's own pan can be told from its shake in this video (follow.py --mode pan): measured
    before anything is made, on PAN_FRAMES frames in a row from the middle of the part kept, about 1750 px wide
    as follow.py measures, the bird masked out by its box from the check's moments. Where it can't (moving
    water, a flock, plain sky), "the camera's pan kept" would come out as shot: said before, not after."""
    src, fps = Path(offer["source"]), float(offer["fps"])
    t0, t1 = offer.get("t0") or 0.0, offer.get("t1") or offer["seconds"]
    span_ = min(t1 - t0, PAN_FRAMES / fps)
    start = max(t0, (t0 + t1) / 2 - span_ / 2)
    d = check / "pan"
    d.mkdir(exist_ok=True)
    clip = d / "clip.mp4"
    w = min(1750, offer["size"][0]) // 2 * 2
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{start:.3f}", "-i", str(src), "-t", f"{span_:.3f}",
                        "-map", "0:v:0", "-an", "-vf", f"scale={w}:-2", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast",
                        str(clip)], capture_output=True, text=True)
    if r.returncode != 0 or not clip.exists():
        return dict(ok=None, error="the video could not be read")
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", str(clip)], capture_output=True, text=True).stdout.strip() or 0)
    try:
        boxes = json.loads((check / "boxes.json").read_text())["boxes"]
    except (OSError, ValueError, KeyError):
        boxes = []
    ts = offer.get("times") or []
    found = [(t, b) for t, b in zip(ts, boxes) if b]
    rows = []
    for i in range(n):                                  # each frame: the bird's box at the nearest moment the check found it
        t = start + i / fps
        rows.append(min(found, key=lambda tb: abs(tb[0] - t))[1] if found else [0.0, 0.0, 0.01, 0.01])
    (d / "boxes.json").write_text(json.dumps(dict(boxes=rows)))
    r = subprocess.run(["sh", str(BC / "run.sh"), "follow.py", str(clip), "--boxes", str(d / "boxes.json"), "--size", f"{w}x{w}",
                        "--mode", "pan", "--path-only", "--render", str(d / "path.mp4"), "--overwrite"],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    try:
        rep = json.loads(r.stdout[r.stdout.index("{"):])
    except ValueError:
        return dict(ok=None, error=(r.stderr or r.stdout).strip()[-200:])
    return dict(ok=not rep.get("pan_unmeasured"), agreement=rep.get("agreement"), frames=n, start=round(start, 2))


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
    t_point = float(a.point_at or 0) if a.point else None
    k_point = min(range(len(ts)), key=lambda i: abs(ts[i] - t_point)) if a.point else 0
    doc = detect(run, str(seq / "%04d.jpg"), check / "boxes.json", (a.point, k_point) if a.point else None)
    SW, SH = info["w"], info["h"]
    flying = True if a.flying else False if a.perched else None
    shape = a.shape or ("4:3" if a.flying else "3:4")
    OW, OH = size_of(shape, a.short or 1440)
    p = problems_of(doc["boxes"], doc.get("birds", []), SW, SH, OW, OH, None, flying, doc.get("centres"))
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
    at = lambda s: stamp(s["first"]) if s["first"] == s["last"] else f"{stamp(s['first'])}–{stamp(s['last'])}"  # noqa: E731
    data_ends = {"start": lambda s: ("from", round(ts[s["last"] + 1], 1)) if s["last"] + 1 < len(ts) else None,
                 "end": lambda s: ("to", round(ts[s["first"] - 1], 1)) if s["first"] > 0 else None}
    held = []                                      # the held-steady problems, as data
    point_pic = None
    if flying is not True:                         # held steady: where the frame is set, and its room
        ref_i = min(range(len(ts)), key=lambda i: abs(ts[i] - max(a.ref_time, t0)))
        b = doc["boxes"][ref_i]
        seed = doc.get("seed") or {}
        if a.point and seed.get("hit"):            # clicked on a bird found there: set from its middle, not the click
            point = (seed["centre"][0] * SW, seed["centre"][1] * SH)
        elif a.bird:
            point = tuple(float(v) for v in a.bird.split(","))
            if not a.point:                        # given by Claude, not clicked by the user: shown to them to confirm
                point_pic = marked(got[ref_i][1], (point[0] * 1600 / SW, point[1] * 1600 / SW), check / "bird_point.jpg")
        elif b:
            point = ((b[0] + b[2]) / 2 * SW, (b[1] + b[3]) / 2 * SH)
        elif any(doc["boxes"]):                    # found at another moment: the frame can be set there
            k = min((i for i, x in enumerate(doc["boxes"]) if x), key=lambda i: abs(i - ref_i))
            b = doc["boxes"][k]
            point = ((b[0] + b[2]) / 2 * SW, (b[1] + b[3]) / 2 * SH)
            probs.append(f"the detector found no bird where the frame is set ({stamp(ref_i)}), but did at {stamp(k)}: "
                         f"set it there (--ref-time {ts[k]:.1f}), or the user clicks on the bird, on the page")
            held.append(dict(kind="ref_moved", at=stamp(ref_i), found=stamp(k), choices=[
                dict(id="there", set={"ref_time": round(ts[k], 1)}), dict(id="point", set={"ask": "point"})]))
        else:
            point = None
            ref = check / "ref.png"
            run("reading the reference frame", ["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", max(a.ref_time, t0), "-i", src,
                                                 "-frames:v", "1", "-update", "1", ref])
            grid_of(ref, check / "ref_grid.jpg")
            probs.append(f"no bird found where the frame is set ({stamp(ref_i)}): too small for the detector, or not there. "
                         "The page asks the user to click on it, and nothing is made before they do")
            held.append(dict(kind="no_bird", at=stamp(ref_i), blocks=True))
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
                                if fits else "no size leaves room: by default the camera's own pan kept, its shake out "
                                "(--frame pan); or the part that fits (--from/--to); or follow the bird (--flying)"))
                held.append(dict(kind="video_room", size=min(sizes[0]), fits=fits, seconds=round(len(bad) / 4, 1),
                                 at=f"{dts[bad[0]]:.1f}–{dts[bad[-1]]:.1f}", choices=(
                                     [dict(id="smaller", set={"size": str(fits)}), dict(id="keep", set={"size": str(min(sizes[0]))})]
                                     if fits else [dict(id="pan", set={"framing": "pan"}), dict(id="follow", set={"framing": "follow"})])))
    out += ["Problems (the page shows each with its choices, the default first; say each in a line):"] + [f"- {x}" for x in probs] \
        if probs else ["Problems: none found"]
    if point_pic:
        out.append(f"Bird point: {point_pic} (the circle): show it to the user and ask, this point, another, or stop")
    if (last := last_choices(video=True)[0]):
        out.append(f"Last time the user chose: {last} (the page sets these itself: pass none of them to bench.py offer)")
    out.append(f"Time: {estimate(planned)}")
    part = lambda i, r: video_part(src, ts[i], SW, SH, r, check / f"large-{i + 1}.jpg")
    out.append(f"Sheet: {sheet([q for _, q in got], doc['boxes'], [stamp(i) for i in range(len(ts))], check / 'sheet.jpg', (SW, SH), part)}"
               f" (moments through the video; {SHEET})")
    write_offer(check, dict(kind="video", source=str(src), seconds=round(info["seconds"], 2), fps=info["fps"], size=[SW, SH],
                            audio=info["audio"], shot=shot, flying=flying, t0=a.t0, t1=a.t1, ref_time=a.ref_time, bird=a.bird,
                            times=[round(t, 2) for t in ts],
                            point_pic=str(point_pic) if point_pic else None, slow_flight=False, ask_first=None,
                            problems=offer_problems(p, at, data_ends, video=True) + held, sheet=str(check / "sheet.jpg"),
                            point=point_of(a, k_point, t_point, doc), checked_shape=shape))
    return out
