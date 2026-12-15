#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26", "pillow>=10", "rawpy==0.27.0"]
# ///
"""One burst, or one video, to one finished clip: the whole chain in one command.

  uv run make.py "SOURCE/FOLDER" --flying  -o OUT/1-snail-kite-landing.mp4 --work WORK/landing
  uv run make.py "SOURCE/FOLDER/DSC00120.ARW" --flying -o OUT/1-snail-kite-landing.mp4 --work WORK/landing
  uv run make.py "SOURCE/FOLDER" --perched --first DSC00201 --last DSC00210 -o OUT/2-perched-DSC00201.mp4 --work WORK/perched
  uv run make.py SOURCE/C0001.MP4 --perched -o OUT/3-owl-C0001.mp4 --work WORK/owl
  uv run make.py "SOURCE/FOLDER/DSC00120.ARW" --flying --check --work WORK/landing

--check makes nothing: it looks first (_check.py), and prints what may go wrong with each choice,
about how long the clip will take, and a sheet; --perched or --flying may be left out of it.

A folder holding one burst needs no --first/--last, and one photo stands for the burst it belongs
to; --first or --last with either leaves photos out at that end (the check's choice). A burst is exported (developed from the RAW unless --jpeg), followed (--flying) or held still
(--perched), its missed frames made with RIFE, a 5 fps perched burst smoothed to 30 fps, slowed
(--slow 2), a dark bird opened (measured per clip, on every kind; --lift 0 leaves it), graded,
muted (--sound keeps it), checked. A video is
held still (--perched: the window centred on the bird the detector finds at --ref-time, or --at)
or followed (--flying), then finished the same way. Every made frame is judged; a broken one is held.

Prints only the report (Done, Steps, Check, Lock or Follow, Look, Notes) and writes one sheet,
at most 1568 px on its long side: a row of small whole frames, then crops of the bird at the
made frames where it moves fastest (real frames if none were made), each labelled. The steps'
own output goes to WORK/make.log; on a failure it prints one line and exits 1.
Reads the source only; writes only under --work and the one clip: -o, or beside it as -v2, -v3 when
-o is there already (a remake never replaces a clip; --overwrite does, when asked).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)
from _tools import SHARE  # noqa: E402

import numpy as np
from PIL import Image, ImageDraw

BC = Path(__file__).resolve().parent

FS = BC.parent / "vendor/ffmpeg-skill/scripts"
RAW = {".arw", ".cr3", ".nef"}
SHAPES = {"4:3": (4, 3), "3:4": (3, 4), "9:16": (9, 16)}
sys.path.insert(0, str(BC))
from _progress import Progress, say  # noqa: E402
import _check  # noqa: E402
import _developed  # noqa: E402

DETAIL = {"normal": 0.6, "lighter": 1.0, "stronger": 0.3}  # --denoise: how much of the JPEG's finest detail goes back
# the grade's steps, as the page names them (Off is 1): Standard is the gentle grade the owner approved
# on a flat, overcast owl (lessons.md); Low and High either side of it, looked at on real clips (TRIALS.md)
SATURATION = {"low": 1.08, "standard": 1.15, "high": 1.25}
CONTRAST = {"low": 1.06, "standard": 1.12, "high": 1.20}
SHEET, ROW, CROPS = 1568, 8, 8                      # the sheet's width; whole frames in the top row; bird crops
FRAMES = {"whole": "the camera follows the bird", "body": "the body held in the middle, in a smaller frame",
          "pan": "the camera's own pan kept, its shake taken out", "as-shot": "as shot, the middle of the photo"}
KEPT = ["shape", "short", "slow", "denoise", "lift", "saturation", "contrast", "colour", "fill", "smooth", "judge",
        "sound", "keep_metadata"]                          # the choices offered again next time, as the user's last;
                                                           # never the framing, which is the bird's, nor the source,
                                                           # which the photos' noise decides (DECISIONS.md)
LOG: Path
P: Progress


class Failed(Exception):
    pass


def stop(msg: str) -> None:
    raise Failed(msg)


def sound_setting(has_audio: bool, keep: bool, slow, burst: bool) -> str:
    """The report's sound setting, with the reason when there is none."""
    if has_audio:
        return "sound: kept" if keep else "sound: muted (music goes in in the app)"
    return "sound: none (" + ("slow motion has none" if slow else "a burst has none" if burst else "the video has none") + ")"


def strength(lift: float) -> str:
    """How far a dark bird is opened, as the user chose it."""
    return "" if lift == 1 else ", softer" if lift < 1 else ", stronger"


def ev(before: float, after: float) -> float:
    """Stops between two tones of 255, as sRGB encodes them."""
    lin = lambda v: v / 255 / 12.92 if v / 255 <= .04045 else ((v / 255 + .055) / 1.055) ** 2.4   # noqa: E731
    return float(np.log2(lin(after) / lin(before)))


def brightened(said: str, lift: float) -> str:
    """The Settings entry for a brightened bird, from what develop.py or shadows.py measured: how far
    its dark tones rose, in stops, and the tones themselves. Not the lift amount, a step on our own curve."""
    t = re.search(r"median tone (\d+) -> (\d+) of 255", said)
    if t and ev(int(t[1]), int(t[2])) < .05:               # the RAW's lift found no dark tones to raise
        return "dark bird: the bird is not dark, left as it is"
    return "dark bird: brightened" + strength(lift) + (
        f", its dark tones about {ev(int(t[1]), int(t[2])):+.1f} EV ({t[1]} -> {t[2]} of 255), blacks held" if t else "")


def run(step: str, cmd: list, ok=(0,)) -> subprocess.CompletedProcess:
    """Run one step, its output to the log; a failure stops with the step's own last error line."""
    cmd = [str(c) for c in cmd]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    with LOG.open("a") as f:
        f.write(f"\n$ {' '.join(cmd)}\n{r.stdout}{r.stderr}[exit {r.returncode}, {time.time() - t0:.0f} s]\n")
    if r.returncode not in ok:
        lines = [l.strip() for l in (r.stderr + "\n" + r.stdout).splitlines() if l.strip()]
        why = next((l for l in reversed(lines) if l.lower().startswith("error")), lines[-1] if lines else "no message")
        stop(f"{step} failed: {why[:300]}")
    return r


def json_of(r: subprocess.CompletedProcess) -> dict:
    s = r.stdout
    return json.loads(s[s.index("{"):s.rindex("}") + 1])


def probe(path: Path) -> dict:
    r = run("ffprobe", ["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_type,width,height,r_frame_rate,color_transfer,nb_frames:format=duration,size",
                        "-of", "json", path])
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    if v is None:
        stop(f"{path.name} has no picture")
    a, b = (int(x) for x in v["r_frame_rate"].split("/"))
    return dict(w=int(v["width"]), h=int(v["height"]), fps=a / b, transfer=v.get("color_transfer"),
                audio=any(s["codec_type"] == "audio" for s in d["streams"]),
                seconds=float(d["format"].get("duration", 0)), bytes=int(d["format"].get("size", 0)))


def size_of(shape: str, short: int) -> tuple[int, int]:
    a, b = SHAPES[shape]
    long_ = round(short * max(a, b) / min(a, b) / 2) * 2
    return (long_, short) if a > b else (short, long_)


def interp(step: str, clip: Path, out: Path, mode: list, kinds: list[str], scores: dict, judge: bool = True,
           origin: list | None = None, stage: str = "", hold: list | None = None) -> tuple[list[str], dict, dict, list]:
    """interp.py, then each output frame's kind (real, made, or held: a real frame in a broken made
    one's place), the judge's score of each made frame, and where each made frame was made (the step
    and its number there, for --hold), by output frame."""
    rep = json_of(run(step, [sys.executable, BC / "interp.py", clip, *mode[:2], "-o", out, "--overwrite", "--json"]
                      + ([] if judge else ["--no-judge"]) + (["--hold", ",".join(map(str, hold))] if hold else [])))
    origin = origin or [None] * len(kinds)
    j = rep.get("judged") or {}
    if "error" in j:
        stop(f"{step}: the judge did not run, so the made frames are unchecked (see the log)")
    held = set(j.get("held", []))
    new_scores = {int(i): v for i, v in j.get("scores", {}).items()}
    if mode[0] == "--fill":
        new = ["held" if i in held else ("made" if k == "missed" else k) for i, k in enumerate(kinds)]
        new_origin = [[stage, i] if k == "missed" else origin[i] for i, k in enumerate(kinds)]
        new_scores = {**scores, **new_scores}
    else:
        k = int(mode[2])                                   # frames out per frame in
        new = [kinds[i // k] if i % k == 0 else ("held" if i in held else "made") for i in range((len(kinds) - 1) * k + 1)]
        new_origin = [origin[i // k] if i % k == 0 else [stage, i] for i in range(len(new))]
        new_scores.update({i * k: v for i, v in scores.items()})
    if j.get("kept"):
        a, b = j["kept"]
        new, new_origin = new[a:b + 1], new_origin[a:b + 1]
        new_scores = {i - a: v for i, v in new_scores.items() if a <= i <= b}
    if len(new) != rep["frames_out"]:
        stop(f"{step}: counted {len(new)} frames, interp.py wrote {rep['frames_out']}")
    return new, rep, new_scores, new_origin


def asked_of(j: dict) -> str:
    """The Settings words for made frames held because Claude or the user saw them broken (--hold)."""
    n = len(j.get("asked") or [])
    return f", {n} of them seen broken on looking (--hold)" if n else ""


def version_flags(argv: list[str]) -> list[str]:
    """make.py's flags that decide a version's frames: not where it goes, its language or --hold."""
    out, skip = [], False
    for x in argv:
        if skip:
            skip = False
        elif x in ("-o", "--output", "--hold", "--lang"):
            skip = True
        elif x not in ("--overwrite", "--no-page") and not x.startswith(("--output=", "--hold=", "--lang=")):
            out.append(x)
    return out


def holds_of(work: Path, frames: str, flags: list[str]) -> dict[str, list[int]]:
    """--hold: the made frames named, numbered as the last version's sheet numbers them, per step that made them."""
    try:
        doc = json.loads((work / "frames.json").read_text())
    except (OSError, ValueError):
        stop("--hold names frames of the last version made in this work folder, and there is none")
    if doc.get("flags") != flags:
        stop("--hold names frames of the last version, which was made with other settings: hold them with the same "
             "settings, or leave --hold out")
    origin, out = doc.get("origin") or [], {}
    for f in sorted({int(v) for v in frames.split(",") if v.strip()}):
        if not (0 <= f < len(origin)) or origin[f] is None:
            stop(f"frame {f} is not a made frame of the last version (the sheet names them 'made' or 'held')")
        out.setdefault(origin[f][0], []).append(origin[f][1])
    return out


def count(path: Path) -> int:
    return int(run("counting frames", ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                                       "stream=nb_read_packets", "-of", "csv=p=0", path]).stdout.strip().split(",")[0])


grid_of = _check.grid_of


def grey_frames(path: Path, w: int, h: int) -> np.ndarray:
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough",
                        "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w).astype(np.float32)


def sheet(out: Path, work: Path, kinds: list[str], scores: dict, spot=None) -> tuple[Path, str, list[str]]:
    """The one picture to look at: whole frames, then the bird at the made frames the judge scored highest
    (the likeliest broken ones it kept), or where it moves fastest when they were not judged."""
    info = probe(out)
    W, H = info["w"], info["h"]
    boxes = work / "final_boxes.json"
    run("finding the bird in the clip", ["sh", BC / "run.sh", "detect.py", out, "-o", boxes, "--overwrite"])
    bx = json.loads(boxes.read_text())["boxes"]
    n = len(bx)
    if n != len(kinds):                                          # should not happen: the counts were checked
        kinds = ["?"] * n
    sw, sh = 240, round(240 * H / W / 2) * 2
    g = grey_frames(out, sw, sh)[:n]

    def box_px(i: int):
        near = [j for j in (i, i - 1, i + 1, i - 2, i + 2) if 0 <= j < n and bx[j]]
        if near:
            return bx[near[0]]
        if spot:                                               # a locked bird the detector cannot see stays put
            r = min(W, H) / 6
            return [spot[0] - r / W, spot[1] - r / H, spot[0] + r / W, spot[1] + r / H]
        return None

    motion = np.zeros(n)
    for i in range(1, n - 1):
        b = box_px(i)
        if b is None:
            continue
        x0, y0, x1, y1 = int(b[0] * sw), int(b[1] * sh), int(np.ceil(b[2] * sw)), int(np.ceil(b[3] * sh))
        motion[i] = float(np.abs(g[i + 1, y0:y1, x0:x1] - g[i - 1, y0:y1, x0:x1]).mean()) if x1 > x0 and y1 > y0 else 0
    made = [i for i in range(n) if kinds[i] == "made"]
    pool = made or list(range(n))
    judged = [i for i in made if scores.get(i) is not None]
    picks: list[int] = []
    if judged:                     # the judge's highest scores, where a broken one hides; alike to 0.01, the fastest first
        picks = sorted(judged, key=lambda i: (-round(scores[i], 2), -motion[i]))[:CROPS]
    for i in sorted(pool, key=lambda i: -motion[i]):         # else fastest first, at least 3 frames apart
        if len(picks) < CROPS and all(abs(i - p) >= 3 for p in picks):
            picks.append(i)
    if len(picks) < min(CROPS, len(pool)):
        picks += [i for i in sorted(pool, key=lambda i: -motion[i]) if i not in picks][:CROPS - len(picks)]
    picks.sort()
    row = sorted({round(k * (n - 1) / (ROW - 1)) for k in range(ROW)}) if n > 1 else [0]
    want = sorted(set(row) | set(picks))
    pics = work / "sheet_frames"
    shutil.rmtree(pics, ignore_errors=True)
    pics.mkdir()
    sel = "+".join(f"eq(n\\,{i})" for i in want)
    run("pulling frames for the sheet", ["ffmpeg", "-v", "error", "-nostdin", "-i", out, "-map", "0:v:0",
                                          "-vf", f"select='{sel}'", "-fps_mode", "passthrough", pics / "%03d.png"])
    frame = {i: Image.open(pics / f"{k + 1:03d}.png").convert("RGB") for k, i in enumerate(want)}
    still = frame[row[len(row) // 2]]
    still.resize((480, round(480 * H / W))).save(work / "poster.jpg", quality=85)

    tw = SHEET // ROW
    th = round((tw - 4) * H / W) + 4
    cw = SHEET // 4
    lab = 20
    rows_c = -(-len(picks) // 4)
    img = Image.new("RGB", (SHEET, th + lab + rows_c * (cw + lab)), "white")
    d = ImageDraw.Draw(img)
    for k, i in enumerate(row):
        img.paste(frame[i].resize((tw - 4, th - 4)), (k * tw + 2, lab + 2))
        d.text((k * tw + 4, 3), f"{i} {kinds[i]}", fill="black", font_size=13)
    flags = []
    for k, i in enumerate(picks):
        b = box_px(i)
        if b is None:
            side, cx, cy = min(W, H), W / 2, H / 2
            flags.append(f"no bird found near frame {i}")
        else:
            side = min(max(1.3 * max((b[2] - b[0]) * W, (b[3] - b[1]) * H), 320), W, H)
            cx, cy = (b[0] + b[2]) / 2 * W, (b[1] + b[3]) / 2 * H
        x0, y0 = min(max(cx - side / 2, 0), W - side), min(max(cy - side / 2, 0), H - side)
        c = frame[i].crop((round(x0), round(y0), round(x0 + side), round(y0 + side))).resize((cw - 6, cw - 6))
        x, y = k % 4 * cw, th + lab + k // 4 * (cw + lab)
        img.paste(c, (x + 3, y + lab))
        s = scores.get(i)
        d.text((x + 4, y + 3), f"frame {i} {kinds[i]}" + (f", judge {s:.3f}" if s is not None else "")
               + f", {round(side)} px", fill="black", font_size=13)
    path = work / "sheet.jpg"
    img.save(path, quality=88)
    what = f"{len(row)} whole frames; the bird at {len(picks)} " + (
        "made frames, the judge's highest scores first" if judged else "made frames" if made else "real frames (none made)")
    return path, what, flags


def main() -> None:
    global LOG, P
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="a folder with one or more bursts (Sony, Canon, Nikon RAWs), one photo of the burst, or a video")
    ap.add_argument("-o", "--output", help="the finished clip, OUT/<n>-<bird>-<what>.mp4 (not with --check)")
    ap.add_argument("--work", required=True, help="this clip's work folder, under WORK")
    how = ap.add_mutually_exclusive_group()
    how.add_argument("--perched", action="store_true", help="hold the scene still (lock)")
    how.add_argument("--flying", action="store_true", help="follow the bird with a smooth virtual camera")
    ap.add_argument("--first", help="a burst's first file (without extension), when the folder holds more than one, "
                                    "or to leave out photos before it")
    ap.add_argument("--last", help="a burst's last file, or to leave out photos after it")
    ap.add_argument("--shape", choices=list(SHAPES), help="default 4:3 flying, 3:4 perched")
    ap.add_argument("--short", type=int, choices=[1080, 1440],
                    help="short side (default 1440; a video falls back to 1080 when 1440 does not fit, or leaves a lock too little room)")
    ap.add_argument("--slow", type=int, help="slow motion, 2 = half speed (RIFE)")
    ap.add_argument("--jpeg", action="store_true", help="a burst from the camera's JPEGs instead of developing the RAWs")
    ap.add_argument("--lift", type=float, default=1.0,
                    help="how far to open a dark bird, measured per clip: 1 (default), 0.5 softer, 0 none; a bird that is not dark is left alone")
    ap.add_argument("--denoise", choices=["normal", "lighter", "stronger"], default="normal",
                    help="developed burst: noise reduction (lighter keeps more feather detail and grain; stronger is smoother)")
    ap.add_argument("--saturation", type=float, default=SATURATION["standard"],
                    help=f"colour: {SATURATION['standard']:g} (default, Standard), 1 none; the page's Low and High: "
                         f"{SATURATION['low']:g}, {SATURATION['high']:g}")
    ap.add_argument("--contrast", type=float,
                    help=f"colour: default {CONTRAST['standard']:g} with slightly deeper blacks, 1 none; the page's Low and High: "
                         f"{CONTRAST['low']:g}, {CONTRAST['high']:g}; none where the bird was brightened, whatever is asked")
    ap.add_argument("--colour", choices=["on", "off"], default="on", help="off: no colour change at all")
    ap.add_argument("--frame", choices=list(FRAMES), default="whole",
                    help="whole: the whole bird in the frame (default); body: the body held in the middle in a smaller "
                         "frame, a wing tip cut where it must be; pan: the camera's own pan kept, its shake out (a flock); "
                         "as-shot: the middle of the photo, as shot")
    ap.add_argument("--fill", choices=["on", "off"],
                    help="frames the camera skipped: filled by AI (on), or left as a repeat of the frame before (off); "
                         "default on, but off for a flight under 15 frames a second, where AI frames break")
    ap.add_argument("--smooth", choices=["on", "off"], default="on",
                    help="perched burst under 30 fps: smoothed to 30 fps by AI (on), or as shot (off)")
    ap.add_argument("--hold", default="", help="made frames seen broken, as the last version's sheet numbers them (12,40): "
                                               "made again with the same settings, a real frame in their place")
    ap.add_argument("--judge", choices=["on", "off"], default="on",
                    help="AI-made frames checked, a broken one swapped for a real frame or cut where the camera slowed (on), or kept as made")
    ap.add_argument("--sound", action="store_true", help="keep a video's sound (default muted)")
    ap.add_argument("--keep-metadata", action="store_true",
                    help="keep where and when a video was filmed, with the rest of its metadata (default: removed)")
    ap.add_argument("--from", dest="t0", type=float, help="video: start, seconds")
    ap.add_argument("--to", dest="t1", type=float, help="video: end, seconds")
    ap.add_argument("--bird", help="perched video: the bird's centre X,Y in the source at --ref-time, when the detector finds none")
    ap.add_argument("--at", help="perched video: the window's top-left X,Y in the source instead (default: centred on the bird)")
    ap.add_argument("--ref-time", type=float, default=0.0, help="perched video: the frame whose framing is kept (default 0)")
    ap.add_argument("--point", help="where the user clicked on the bird, FX,FY as shares of the picture (the page gives it): "
                                    "followed, that bird is; held still, the frame is centred there; the camera's pan, the "
                                    "frame is moved there")
    ap.add_argument("--point-at", help="with --point: the video's moment, in seconds, or the burst's photo, its name")
    ap.add_argument("--overwrite", action="store_true", help="replace -o if it exists")
    ap.add_argument("--lang", choices=["en", "zh"], default="en", help="the page's language (the user's)")
    ap.add_argument("--no-page", action="store_true", help="a check: no page; a make: no notification (also BIRD2CLIP_QUIET=1)")
    ap.add_argument("--check", action="store_true", help="make nothing: what may go wrong, about how long, and a sheet")
    a = ap.parse_args()
    if not a.check and not (a.perched or a.flying):
        ap.error("give --perched or --flying")
    if not a.check and not a.output:
        ap.error("give -o, the finished clip")
    if a.check:
        return check(a)

    src = Path(a.source).expanduser().resolve()
    out = Path(a.output).expanduser().resolve()
    work = Path(a.work).expanduser().resolve()
    home = src if src.is_dir() else src.parent
    for p in (out, work):
        if p == home or home in p.parents:
            print(f"error: {p} is inside the source folder; write to WORK and OUT only")
            sys.exit(1)
    first = out
    if out.exists() and not a.overwrite:             # a remake: beside it, never over it
        stem, k = re.sub(r"-v\d+$", "", out.stem), 2
        while (out := first.with_name(f"{stem}-v{k}{first.suffix}")).exists():
            k += 1
    if out.suffix.lower() != ".mp4":
        print("error: -o must end in .mp4")
        sys.exit(1)
    work.mkdir(parents=True, exist_ok=True)
    LOG = work / "make.log"
    LOG.write_text(f"make.py {' '.join(sys.argv[1:])}\n")
    t_start = time.time()
    P = Progress(work, out, a.lang, a.no_page)
    try:
        report = make(a, src, out, work)
    except Failed as e:
        P.finish(False, str(e))
        print(f"error: {e} (log: {LOG})")
        sys.exit(1)
    except BaseException:
        P.finish(False, "unexpected error (see the log)")
        raise
    poster = work / "poster.jpg"
    P.finish(True, getattr(P, "summary", ""), poster if poster.exists() else None)
    if not a.no_page and os.environ.get("BIRD2CLIP_QUIET") != "1":   # a made-up test clip is no one's choice
        remember({k: getattr(a, k) for k in KEPT if getattr(a, k) != ap.get_default(k)
                  and not (k == "fill" and getattr(a, "fill_auto", False))}, video=not src.is_dir() and src.suffix.lower() not in RAW)
    if out != first:
        report.append(f"Saved as {out.name}: {first.name} was there already and is kept")
    report.append(f"Time: {time.time() - t_start:.0f} s; log {LOG}")
    print("\n".join(report))


def converter_needed(row: dict, a) -> str:
    """bursts.py list found that LibRaw can't read this camera's RAWs and Adobe DNG Converter is
    not installed: the camera's JPEGs until it is. The check says so and plans for them; a make
    that would develop the RAWs stops before it starts."""
    if not row.get("needs_converter") or a.jpeg:
        return ""
    return (f"{row['camera']}'s RAWs need Adobe DNG Converter, which is not installed: the camera's JPEGs (--jpeg), "
            "or the user installs it (talk.md, Adobe DNG Converter)")


def fill_default(flying: bool, fps: float) -> str:
    """Skipped frames: filled by AI, but not in a flight under 15 frames a second, where AI frames break."""
    return "off" if flying and fps < _check.SLOW_FLIGHT else "on"


def burst_plan(L: str, n_: int, m_: int, f_: float, developed: bool, perched: bool, smooth: str, fill: str, lift: float,
               slow, dev: Path | None = None, again: bool = False) -> list[tuple]:
    """A burst's steps, each (key, label, seconds as estimated, count): what the page's progress and
    the check's time follow, and the workbench's, as a setting changes. again: the photos are
    developed already, for these settings (_developed.py), and are taken as they are."""
    k_ = (30 if 30 % f_ == 0 else f_ * -(-24 // f_)) // f_ if perched and f_ < 30 else 1
    if smooth == "off":
        k_ = 1
    made_ = (n_ + m_ - 1) * k_ + 1
    final_ = (made_ - 1) * (slow or 1) + 1
    plan = [("again", say(L, "again", n=n_), 0.25 * n_ + 8, None) if again else
            ("export" if developed else "jpegs", say(L, "develop" if developed else "jpegs", n=n_),   # each its own speed
             2.7 * n_ + 25 if developed else 0.25 * n_ + 8,
             (dev, n_) if developed and dev else None),
            ("frame", say(L, "hold" if perched else "follow"), 0.35 * (n_ + m_) + 6, None)]
    plan += [("fill", say(L, "fill", n=m_), 4 + 1.5 * m_, None)] if m_ and fill == "on" else []
    plan += [("smooth", say(L, "smooth", fps=f_ * k_), 0.25 * made_ + 6, None)] if k_ > 1 else []
    plan += [("dark", say(L, "dark"), 0.35 * made_ + 12, None)] if lift > 0 and not developed else []
    plan += [("slow", say(L, "slow"), 0.4 * final_ + 6, None)] if slow else []
    return plan + [("finish", say(L, "finish"), 0.08 * final_ + 5, None), ("check", say(L, "check"), 0.05 * final_ + 18, None)]


def video_plan(L: str, seconds: float, fps: float, t0, t1, still: bool, point_given: bool, lift: float, slow) -> list[tuple]:
    """A video's steps, as burst_plan's."""
    span_ = (t1 or seconds) - (t0 or 0.0)
    fr_ = span_ * fps * (slow or 1)
    plan = [("trim", say(L, "trim"), 0.02 * seconds * fps + 3, None)] if t0 is not None or t1 is not None else []
    if still:
        plan += ([] if point_given else [("bird", say(L, "bird"), 8, None)]) + [("hold", say(L, "hold"), 0.09 * span_ * fps + 5, None)]
    else:
        plan += [("bird", say(L, "bird"), 0.06 * span_ * fps + 8, None), ("follow", say(L, "follow"), 0.05 * span_ * fps + 5, None)]
    plan += [("dark", say(L, "dark"), 0.3 * span_ * fps + 12, None)] if lift > 0 else []
    plan += [("slow", say(L, "slow"), 0.4 * fr_ + 6, None)] if slow else []
    return plan + [("finish", say(L, "finish"), 0.12 * fr_ + 5, None), ("check", say(L, "check"), 0.05 * fr_ + 15, None)]


def framing(a) -> list[str]:
    """follow.py's flags for the framing chosen."""
    if a.frame == "pan":
        return ["--mode", "pan"]
    if a.frame == "as-shot":
        return ["--mode", "fixed"]
    if a.perched:
        return ["--mode", "lock"]
    return ["--body"] if a.frame == "body" else []


def point_flags(a, k: int = 0) -> list[str]:
    """follow.py's flags for where the user clicked, in frame k: a frame held still is centred there, the camera's
    pan or the photo as shot moved there; a followed bird comes from the boxes, seeded where it was clicked."""
    placed = a.frame in ("pan", "as-shot") or bool(a.perched)
    return ["--point", a.point, "--point-frame", str(k)] if a.point and placed else []


def held_still(a) -> bool:
    return bool(a.perched) and a.frame not in ("pan", "as-shot")


def framed_as(a, fr: dict | None = None) -> str:
    if fr and fr.get("pan_unmeasured"):
        return ("as shot, the middle of the photo: the camera's movement could not be measured here (moving water or "
                "many birds), so its shake stays")
    return "held steady, as if on a tripod" if held_still(a) else FRAMES[a.frame]


def clicked(a, fr: dict) -> str:
    """What the user's click on the page did, for the report."""
    if not a.point:
        return ""
    return (", moved where the user clicked" if fr.get("mode") in ("pan", "fixed") else
            ", set where the user clicked" if fr.get("mode") == "lock" else ", following the bird the user clicked")


def motion_of(fr: dict) -> str:
    bj = fr.get("background_jerk_px")
    return (f"Follow: {fr['mode']}" + ("" if fr["mode"] in ("pan", "fixed") else f", bird whole {fr['bird_whole_in_frame']}")
            + (f", background jerk {bj['median']}/{bj['max']} px" if bj else ""))


def whole_flags(fr: dict) -> list[str]:
    """What the report flags about the bird and the frame: the photo's own edge apart from the frame's."""
    if fr["mode"] in ("pan", "fixed"):
        return []
    whole, total = (int(x) for x in fr["bird_whole_in_frame"].split("/"))
    cut = fr.get("cut_by_photo_edge") or []
    out = [f"the photo's own edge cuts the bird in {len(cut)} of {total} frames (from frame {cut[0] + 1})"] if cut else []
    if fr.get("body"):
        out.append(f"body held in the middle, in a {fr['body']['window']} frame: a wing tip cut in "
                   f"{fr['body']['tips_cut']} of {total} frames")
    elif total - whole - len(cut) > 0:
        out.append(f"bird cut by the frame edge in {total - whole - len(cut)} of {total} frames")
    return out


def remember(chosen: dict, video: bool = False) -> None:
    """Keep the choices the user made, other than the defaults, for the check to offer next time. Slow motion
    only from a burst (a video's would make the next long video very slow): a video keeps the burst's."""
    f = SHARE / "settings.json"
    try:
        kept = json.loads(f.read_text()) if f.exists() else {}
    except ValueError:
        kept = {}
    before = kept.get("last") or {}
    kept["last"] = {"--" + k.replace("_", "-"): v for k, v in chosen.items() if not (video and k == "slow")}
    if video and "--slow" in before:
        kept["last"]["--slow"] = before["--slow"]
    try:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(kept, indent=1) + "\n")
    except OSError:
        pass


def check(a) -> None:
    """make.py --check: the same source, flags and plan as a make, then _check instead of the work."""
    global LOG, P
    src = Path(a.source).expanduser().resolve()
    work = Path(a.work).expanduser().resolve()
    home = src if src.is_dir() else src.parent
    if work == home or home in work.parents:
        print(f"error: {work} is inside the source folder; write to WORK only")
        sys.exit(1)
    (work / "check").mkdir(parents=True, exist_ok=True)
    for old in ("paths", "pan", "view"):                     # worked out from the last check: from this one, anew
        shutil.rmtree(work / "check" / old, ignore_errors=True)
    (work / "check" / "pan.json").unlink(missing_ok=True)
    LOG = work / "check" / "check.log"
    LOG.write_text(f"make.py {' '.join(sys.argv[1:])}\n")
    P = _check.Recorder()
    try:
        print("\n".join(make(a, src, None, work)))
        if not a.no_page:
            try:                                        # the workbench page: the preview now, the settings once offered
                import bench
                bench.checked(work, a.lang)
                print(f"Page: the preview is on the workbench page; next, bench.py offer {work}")
            except Exception as e:                      # noqa: BLE001  (no page: an error to fix, never a way round it)
                print(f"error: the page could not open ({e}; log: {work.parent / 'bench.log'}): say so plainly, "
                      "and offer to report it (SKILL.md, last section)")
                sys.exit(1)
    except Failed as e:
        print(f"error: {e} (log: {LOG})")
        sys.exit(1)


def make(a, src: Path, out: Path | None, work: Path) -> list[str]:
    shape = a.shape or ("3:4" if a.perched else "4:3")
    steps, notes, flags = [], [], []
    settings: list[str] = []                                   # every look-changing step, as applied
    scores: dict = {}
    origin: list | None = None                                 # per frame: the step that made it, and its number there
    flags_now = version_flags(sys.argv[1:])
    hold_at = holds_of(work, a.hold, flags_now) if getattr(a, "hold", "") and out else {}
    frames_before = len(json.loads((work / "frames.json").read_text()).get("origin") or []) if hold_at else 0
    motion_line = ""
    developed = False
    spot = None                                                # where the bird sits in a locked video, as shares

    L = a.lang
    row = None
    if src.is_file() and src.suffix.lower() in RAW:          # one photo of the burst wanted; --first/--last trim it
        P.start("find", say(L, "find"), 4)
        rows = json.loads(run("finding its burst", [sys.executable, BC / "bursts.py", "list", src.parent, "--json",
                                                     "--with", src.name]).stdout)
        if not rows:
            stop(f"{src.name} is not part of a burst (4 or more frames in a row)")
        row, src = rows[0], src.parent
        a.first, a.last = a.first or row["first"], a.last or row["last"]
        if (a.first, a.last) != (row["first"], row["last"]):
            row = None                                 # part of it: described below
    burst = src.is_dir()
    if burst:
        if a.t0 is not None or a.t1 is not None or a.at or a.sound or a.keep_metadata:
            stop("--from, --to, --at, --sound and --keep-metadata are for a video")
        first, last = a.first, a.last
        if row is None:
            P.start("find", say(L, "find"), 4)
            listed = lambda f, l: json.loads(run("listing the bursts", [sys.executable, BC / "bursts.py", "list", src, "--json",
                                                                        "--min-frames", "4"]
                                                 + (["--first", f, "--last", l] if f and l else [])).stdout)
            rows = listed(first, last)
            if (first or last) and not (first and last) and len(rows) == 1:   # one end given: part of the one burst
                first, last = first or rows[0]["first"], last or rows[0]["last"]
                rows = listed(first, last)
            if first and last:
                row = rows[0] if rows else None
                if row is None:
                    stop(f"no burst holds {first} to {last}, 4 frames or more; see bursts.py list")
            elif len(rows) != 1:
                stop(f"the folder holds {len(rows)} bursts: give --first and --last (bursts.py list shows them)")
            else:
                row = rows[0]
            first, last = row["first"], row["last"]
        need = converter_needed(row, a)
        if need and not a.check:
            stop(need)
        developed = not a.jpeg and not need
        b = work / "burst"
        n_, m_, f_ = row["frames"], row["missed"], row["fps"]
        if a.slow and a.flying and f_ < _check.SLOW_FLIGHT and not a.check:
            stop(f"slow motion is not offered in a flight under {_check.SLOW_FLIGHT} fps ({f_:g} here): AI frames break at "
                 "so wide a gap")
        if a.fill is None:                             # under 15 fps in flight, AI frames break: left as shot
            a.fill, a.fill_auto = fill_default(bool(a.flying), f_), True
        again = developed and _developed.ready(b, first, last, a.lift, DETAIL[a.denoise])
        P.plan(burst_plan(L, n_, m_, f_, developed, bool(a.perched), a.smooth, a.fill, a.lift, a.slow, b / "dev", again))
        if a.check:
            replan = None if not developed else lambda d: burst_plan(   # the time follows the source the photos choose
                L, n_, m_, f_, d, bool(a.perched), a.smooth, a.fill, a.lift, a.slow, b / "dev", again and d)
            lines = _check.burst(a, src, first, last, row, work, P.planned, shape, size_of(shape, a.short or 1440), run,
                                 replan)
            if need:                                   # the page offers the camera's JPEGs, or the converter
                f = work / "check" / "offer.json"
                f.write_text(json.dumps(dict(json.loads(f.read_text()), converter=row["camera"]), indent=1))
            return lines + ([f"Picture: {need}; the time above is for the JPEGs"] if need else [])
        cmd = [sys.executable, BC / "bursts.py", "export", src, "--first", first, "--last", last, "-o", b]
        cmd += ["--seed", a.point, "--seed-photo", a.point_at] if a.point and a.point_at else []
        if developed:
            cmd += ["--develop", "--lift", a.lift, "--detail", DETAIL[a.denoise]]
        P.start("again" if again else "export" if developed else "jpegs")
        r = run("exporting the burst", cmd)
        doc = json.loads((b / "burst.json").read_text())
        fps, held = doc["fps"], doc["held"]
        lift = next((l for l in r.stderr.splitlines() if l.startswith("bird lift")), None)
        steps.append("developed from the RAW, dark bird opened" if developed and lift and a.lift > 0
                     else "developed from the RAW" if developed else "camera JPEGs")
        settings.append(f"picture: developed from the RAW, noise reduction {a.denoise}" if developed else
                        "picture: the camera's own JPEGs (no noise reduction)")
        if developed:
            settings.append(brightened(lift, a.lift) if lift and a.lift > 0 else "dark bird: not brightened, as asked")
        kinds = ["missed" if not f["real"] else "real" for f in doc["frames_detail"]]
        notes.append(f"burst {first}..{last}: {doc['frames']} frames at {fps} fps, {len(held)} missed, "
                     f"bird found in {doc['boxes']}/{doc['frames']}")
        for s in doc["slowed"]:
            notes.append(f"camera slowed to {s['fps']} fps for {s['seconds']} s at the {s['where']}")
        W, H = size_of(shape, a.short or 1440)
        framed = work / "framed.mp4"
        P.start("frame")
        at = next((m["slot"] for m in doc["frames_detail"] if m["real"] and m["name"] == a.point_at), None)
        fr = json_of(run("framing", ["sh", BC / "run.sh", "follow.py", doc["clip"], "--boxes", b / "burst.json",
                                     "--size", f"{W}x{H}", "--render", framed, "--overwrite", "--json"]
                         + framing(a) + (point_flags(a, at) if at is not None else [])))
        if fr["status"] != "completed":
            stop(f"framing failed: {fr.get('render', {}).get('error')}")
        motion_line = motion_of(fr)
        flags += whole_flags(fr)
        if fr.get("upscaled"):
            notes.append("the bird is small: the window was enlarged")
        steps.append("held still" if a.perched and a.frame not in ("pan", "as-shot") else f"framed ({fr['mode']})")
        settings.append(f"framing: {framed_as(a, fr)}, {shape} at {W}x{H}{clicked(a, fr)}")
        clip = framed
        if held and a.fill == "off":
            kinds = ["repeat" if k == "missed" else k for k in kinds]
            settings.append(f"skipped frames: {len(held)}, left as a repeat of the frame before"
                            + (f" (under {_check.SLOW_FLIGHT} frames a second in flight, AI frames break)"
                               if getattr(a, "fill_auto", False) else " (--fill off)"))
        elif held:
            clip_n = work / "filled.mp4"
            P.start("fill")
            kinds, rep, scores, origin = interp("making the missed frames", clip, clip_n, ["--fill", b / "burst.json"], kinds,
                                                scores, a.judge == "on", origin, "fill", hold_at.get("fill"))
            j = rep.get("judged") or {"held": []}
            steps.append(f"{len(held)} missed frames made" + (f", {len(j['held'])} held" if j["held"] else ""))
            settings.append(f"skipped frames: {len(held)}, filled by AI" + (
                f", checked: {len(j['held'])} swapped for a real frame" if a.judge == "on" else ", not checked (--judge off)")
                + asked_of(j))
            if j.get("kept"):
                notes.append(f"cut to frames {j['kept'][0]}..{j['kept'][1]}: the made frames broke where the camera slowed")
            clip = clip_n
        if a.perched and fps < 30 and a.smooth == "off":
            settings.append(f"smoothing: off, {fps} frames a second as shot")
        elif a.perched and fps < 30:
            to = 30 if 30 % fps == 0 else fps * -(-24 // fps)
            clip_n = work / "smooth.mp4"
            P.start("smooth")
            kinds, rep, scores, origin = interp(f"smoothing to {to} fps", clip, clip_n, ["--to-fps", to, to // fps], kinds,
                                                scores, a.judge == "on", origin, "smooth", hold_at.get("smooth"))
            j = rep.get("judged") or {"held": []}
            steps.append(f"smoothed {fps} -> {to} fps" + (f", {len(j['held'])} made frames held" if j["held"] else ""))
            settings.append(f"smoothing: {fps} to {to} frames a second by AI" + (
                f", checked: {len(j['held'])} swapped for a real frame" if a.judge == "on" else ", not checked (--judge off)")
                + asked_of(j))
            clip = clip_n
    else:                                                      # a video
        if a.first or a.last or a.jpeg:
            stop("--first, --last and --jpeg are for a burst folder")
        info = probe(src)
        if info["transfer"] not in (None, "bt709", "unknown", "bt601", "smpte170m"):
            stop(f"the video is {info['transfer']} (HDR or log), which is not handled yet")
        if a.point and not (a.bird or a.at):           # where the user clicked: held still, the frame is set there
            fx, fy = (float(v) for v in a.point.split(","))
            a.bird, a.ref_time = f"{fx * info['w']:.0f},{fy * info['h']:.0f}", float(a.point_at or 0)
        clip = src
        span_ = (a.t1 or info["seconds"]) - (a.t0 or 0.0)
        P.plan(video_plan(L, info["seconds"], info["fps"], a.t0, a.t1, held_still(a), bool(a.at or a.bird), a.lift, a.slow))
        if a.check:
            return _check.video(a, src, info, work, P.planned, size_of, run, stop)
        if a.t0 is not None or a.t1 is not None:
            t0, t1 = a.t0 or 0.0, a.t1 or info["seconds"]
            clip = work / "cut" / "cut.mp4"             # its own folder: lock.py writes nothing beside its source
            clip.parent.mkdir(exist_ok=True)
            P.start("trim")
            run("trimming", ["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", t0, "-i", src, "-t", round(t1 - t0, 3),
                             "-map", "0:v:0", "-map", "0:a?", "-c:v", "libx264", "-crf", "10", "-preset", "veryfast",
                             "-c:a", "copy", clip])
            steps.append(f"trimmed {t0:g}-{t1:g} s")
            settings.append(f"trimmed: {t0:g} to {t1:g} s")
        info = probe(clip)
        rt = max(0.0, a.ref_time - (a.t0 or 0.0)) if clip != src else a.ref_time   # the source's moment, in the cut clip
        sizes = [size_of(shape, v) for v in ([a.short] if a.short else [1440, 1080])]
        sizes = [(w, h) for w, h in sizes if w <= info["w"] and h <= info["h"]]
        if not sizes:
            w, h = size_of(shape, a.short or 1080)
            stop(f"a {shape} crop at {min(w, h)} needs {w}x{h} real pixels; the video is {info['w']}x{info['h']}")
        if held_still(a):
            if a.at:
                X, Y = (int(v) for v in a.at.split(","))
                point = (X + sizes[0][0] / 2, Y + sizes[0][1] / 2)
            elif a.bird:
                point = tuple(float(v) for v in a.bird.split(","))
            else:
                ref = work / "ref.png"
                P.start("bird")
                run("reading the reference frame", ["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", rt, "-i", clip,
                                                     "-frames:v", "1", ref])
                rb = work / "ref_box.json"
                run("finding the bird", ["sh", BC / "run.sh", "detect.py", ref, "-o", rb, "--overwrite"])
                bb = json.loads(rb.read_text())["boxes"][0]
                if not bb:
                    grid = grid_of(ref, work / "ref_grid.jpg")
                    stop(f"the detector found no bird at {a.ref_time:g} s: look at {grid} (source pixels marked), then "
                         f"run the check with --bird X,Y, the bird's centre, and show the user its circle before making")
                point = ((bb[0] + bb[2]) / 2 * info["w"], (bb[1] + bb[3]) / 2 * info["h"])
            locked = work / "locked.mp4"
            for k, (W, H) in enumerate(sizes):             # 1440 first; 1080 when the camera moved past 1440's room
                X = int(min(max(point[0] - W / 2, 0), info["w"] - W)) // 2 * 2
                Y = int(min(max(point[1] - H / 2, 0), info["h"] - H)) // 2 * 2
                P.start("hold" if k == 0 else "hold2", say(L, "hold" if k == 0 else "hold2"), 0.07 * span_ * info["fps"] + 5)
                lr = json_of(run("holding still", ["sh", BC / "run.sh", "lock.py", clip, "--size", f"{W}x{H}",
                                                    "--at", f"{X},{Y}", "--ref-time", rt, "--render", locked,
                                                    "--overwrite", "--json"], ok=(0, 1)))
                if lr["status"] != "completed":
                    stop(f"holding still failed: {(lr.get('render') or {}).get('error')}")
                ck = json_of(run("checking the lock", ["sh", BC / "run.sh", "checklock.py", locked, "--json"], ok=(0, 1)))
                if (ck["status"] == "pass" and not lr["out_of_room_frames"]) or k == len(sizes) - 1:
                    break
                notes.append(f"{min(W, H)} left the camera too little room ({len(lr['out_of_room_frames'])} frames "
                             f"past the edge, lock {ck['status']}): made at {min(sizes[k + 1])}")
            motion_line = (f"Lock: {ck['status'].upper()}, largest jump {ck['largest_jump_px']} px, "
                           f"drift {ck['largest_drift_px']} px")
            if ck["status"] != "pass":
                slips = ", ".join(f"{x['t']} s" for x in ck["jumps_over_limit"][:5])
                stop(f"the lock slipped at {W}x{H} (largest jump {ck['largest_jump_px']} px"
                     f"{', at ' + slips if slips else ''}; drift {ck['largest_drift_px']} px): try another --ref-time, "
                     f"--from/--to around it, or --short 1080")
            if lr["out_of_room_frames"]:
                rr = lr["out_of_room_frames"]
                flags.append(f"{len(rr)} frames out of room ({rr[0]['t']}-{rr[-1]['t']} s): the camera moved past the window's edge")
            if lr["weak_match_frames"]:
                flags.append(f"{len(lr['weak_match_frames'])} weak matches, first at {lr['weak_match_frames'][0]['t']} s")
            spot = ((point[0] - X) / W, (point[1] - Y) / H)
            notes.append(f"window {W}x{H} at {X},{Y} of {info['w']}x{info['h']}")
            steps.append("held still")
            settings.append(f"framing: held steady, as if on a tripod, {shape} at {W}x{H}"
                            + (", set where the user clicked on the bird" if a.point else
                               ", set where the user pointed (the detector found no bird there)" if a.bird else ""))
            clip = locked
        else:
            boxes = work / "boxes.json"
            P.start("bird")
            seed = []
            if a.point:                                    # the bird the user clicked, followed from that moment
                k = round((float(a.point_at or 0) - (a.t0 or 0.0)) * info["fps"])
                seed = ["--seed", a.point, "--seed-frame", max(0, min(k, count(clip) - 1))]
            run("finding the bird", ["sh", BC / "run.sh", "detect.py", clip, "-o", boxes, "--overwrite", *seed])
            framed = work / "framed.mp4"
            W, H = sizes[0]
            P.start("follow")
            fr = json_of(run("following", ["sh", BC / "run.sh", "follow.py", clip, "--boxes", boxes, "--size", f"{W}x{H}",
                                           "--render", framed, "--overwrite", "--json"] + framing(a) + point_flags(a)))
            motion_line = motion_of(fr)
            flags += whole_flags(fr)
            if fr["mode"] not in ("pan", "fixed"):
                notes.append("follow on video is tested on burst frames only")
            steps.append(f"framed ({fr['mode']})")
            settings.append(f"framing: {framed_as(a, fr)}, {shape} at {W}x{H}{clicked(a, fr)}")
            clip = framed
        kinds = ["real"] * count(clip)

    opened_bird = developed and a.lift > 0
    if not developed and a.lift > 0:                          # a dark bird is opened on every clip, not only developed ones
        opened = work / "open.mp4"
        P.start("dark")
        r = run("opening the dark bird", ["sh", BC / "run.sh", "shadows.py", clip, "-o", opened, "--amount", a.lift,
                                          "--overwrite"], ok=(0, 1, 2))
        said = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
        m = re.match(r"bird lift ([\d.]+)", said)
        if r.returncode != 0:                                  # e.g. the bird found in too few frames to follow it
            flags.append("the dark bird could not be opened (see the log): it is as the camera took it")
            settings.append("dark bird: not brightened (it could not be followed well enough)")
            opened = clip
        elif m:
            opened_bird = True
            steps.append("dark bird opened")
            notes.append("dark bird: " + re.sub(r"^bird lift [\d.]+; bird found in [^;]*; |; [\d.]+ s -> .*$", "", said))
            settings.append(brightened(said, a.lift))
        else:
            steps.append("bird not dark: left as it is")
            settings.append("dark bird: the bird is not dark, left as it is")
        clip = opened
    elif not developed:
        settings.append("dark bird: not brightened (--lift 0)")

    if not a.slow:
        settings.append("slow motion: off")
    if a.slow:
        clip_n = work / "slow.mp4"
        P.start("slow")
        kinds, rep, scores, origin = interp(f"slowing {a.slow}x", clip, clip_n, ["--slow", a.slow, a.slow], kinds, scores,
                                            a.judge == "on", origin, "slow", hold_at.get("slow"))
        j = rep.get("judged") or {"held": []}
        steps.append(f"{a.slow}x slow motion" + (f", {len(j['held'])} made frames held" if j["held"] else ""))
        settings.append(f"slow motion: {a.slow}x, new frames made by AI" + (
            f", checked: {len(j['held'])} swapped for a real frame" if a.judge == "on" else ", not checked (--judge off)")
                + asked_of(j))
        if a.sound:
            notes.append("slow motion has no sound")
        clip = clip_n
    g, graded = work / "g.mp4", work / "graded.mp4"
    P.start("finish")
    sat = a.saturation if a.colour == "on" else 1.0
    asked = 1.0 if a.colour == "off" else a.contrast if a.contrast is not None else CONTRAST["standard"]
    con = 1.0 if opened_bird else asked              # contrast would darken a brightened bird again: none, at any step
    deep = a.colour == "on" and con != 1                                     # the gentle grade's slightly deeper blacks
    grade = ([] if sat == 1 else ["--saturation", f"{sat:g}"]) + ([] if con == 1 else ["--contrast", f"{con:g}"]) \
        + (["--lift", "-0.02"] if deep else [])
    if grade:
        run("grading", [sys.executable, FS / "color.py", clip, "--correct", *grade, "--legalize", "bt709", "--quality", "14",
                        "-o", g, "--overwrite"])
        run("fixing the colour label", [sys.executable, FS / "color.py", g, "--retag", "bt709", "-o", graded, "--overwrite"])
        steps.append("light grade")
    else:
        run("labelling the colour", [sys.executable, FS / "color.py", clip, "--retag", "bt709", "-o", graded, "--overwrite"])
        steps.append("no colour change")
    pct = lambda v: f"{(v - 1) * 100:+.0f} %"  # noqa: E731
    named = lambda v, levels: next((f" ({k.title()})" for k, x in levels.items() if abs(x - v) < 1e-6), "")  # noqa: E731
    settings.append("colour: off" if not grade else "colour: " + ", ".join(
        ([f"saturation {pct(sat)}{named(sat, SATURATION)}"] if sat != 1 else [])
        + ([f"contrast {pct(con)}{named(con, CONTRAST)}" + (" with slightly deeper blacks" if deep else "")] if con != 1 else
           ["no added contrast" + (" (the bird was brightened, and contrast would darken it again)"
                                   if opened_bird and asked != 1 else "")])))

    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and not a.overwrite:
        stop(f"{out} exists")
    has_audio = probe(graded)["audio"]
    keep = has_audio and a.sound
    run("finishing", [sys.executable, BC / "finish.py", graded, "-o", out, "--overwrite"] + (["--sound"] if a.sound else [])
        + (["--keep-metadata", "--source", src] if a.keep_metadata else []))
    settings.append("place and time filmed: none (made from photos)" if burst else
                    "place and time filmed: kept (--keep-metadata)" if a.keep_metadata else
                    "place and time filmed: removed (a nest stays hidden)")
    steps.append(("sound kept" if keep else "muted") if has_audio else "no sound")
    settings.append(sound_setting(has_audio, keep, a.slow, burst))

    P.start("check")
    st = out.stat()
    a_, b_ = SHAPES[shape]
    ch = json_of(run("checking", [sys.executable, FS / "check.py", out, "--platform", "custom", "--aspect", f"{a_}:{b_}",
                                  "--no-loudness", "--expect-identity", f"{st.st_size}:{st.st_mtime_ns}", "--json"], ok=(0, 1)))
    rows = ch.get("checks", [])
    fails = [r["check"] for r in rows if r["status"] == "FAIL"]
    warns = [r["check"] for r in rows if r["status"] == "WARN"]
    expected = {"subtitles", "audio"}
    check = (f"{len(rows)} checks: {sum(r['status'] == 'PASS' for r in rows)} pass"
             + (f", warn {', '.join(warns)}" + (" (expected)" if set(warns) <= expected else "") if warns else "")
             + (f", FAIL {', '.join(fails)}" if fails else ""))

    info = probe(out)
    P.summary = f"{info['seconds']:.1f} s · {shape} · {info['w']}×{info['h']}"
    if count(out) != len(kinds):
        flags.append(f"the clip has {count(out)} frames where {len(kinds)} were counted: real/made labels left out")
    if hold_at and len(kinds) != frames_before:
        flags.append(f"the clip has {len(kinds)} frames where the last version had {frames_before}: the frames held may not "
                     "be the ones named; look at the sheet again")
    (work / "frames.json").write_text(json.dumps(dict(fps=info["fps"], kinds=kinds, flags=flags_now,
                                                      origin=origin or [None] * len(kinds))))   # the page's timeline; --hold
    path, what, more = sheet(out, work, kinds, scores, spot)
    flags += more
    nreal = sum(k == "real" for k in kinds)
    nmade = sum(k == "made" for k in kinds)
    nheld = sum(k == "held" for k in kinds)
    nrep = sum(k == "repeat" for k in kinds)
    lines = [
        f"Done: {out} — {info['seconds']:.1f} s, {info['w']}x{info['h']}, {info['fps']:.4g} fps, {info['bytes'] / 1e6:.1f} MB",
        f"Steps: {' -> '.join(steps)}",
        "Settings: " + "; ".join(settings),
        f"Check: {check}",
    ]
    if motion_line:
        lines.append(motion_line)
    lines.append(f"Look: {path} ({what})" + (f"; flagged: {'; '.join(flags)}" if flags else ""))
    if nmade:
        lines.append(f"Made frames: look at each crop. One broken that the check kept (a ghost, a smear, a part missing or "
                     f"doubled): hold it, bench.py swap {work} FRAMES \"what you saw\" (by hand: --hold FRAMES, the same "
                     "settings); most of them broken: the AI frames cannot be made here, say so and offer the clip without them")
    held_at = [str(i) for i, k in enumerate(kinds) if k == "held"]
    lines.append(f"Notes: frames {nreal} real, {nmade} made" + (f", {nrep} repeated (skipped, not filled)" if nrep else "")
                 + (f", {nheld} held (made frames judged broken, a real frame in their place: frames {', '.join(held_at)})"
                    if nheld else "")
                 + "".join("; " + n for n in notes) + ". Measured, not watched: ask the user to watch once.")
    if fails:
        lines.append("Failed checks: " + "; ".join(f"{r['check']}: {r['value']} (expected {r['expected']})"
                                                     for r in rows if r["status"] == "FAIL"))
    return lines


if __name__ == "__main__":
    main()
