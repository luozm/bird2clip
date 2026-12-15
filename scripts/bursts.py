#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["rawpy==0.27.0", "pillow>=10"]
# ///
"""List a folder's bursts, or export one as a clip, straight from the RAW files (read only).

  python3 bursts.py list "SOURCE/FOLDER" --sheet WORK/bursts
  python3 bursts.py list "SOURCE/FOLDER" --with DSC00120.ARW DSC00377.ARW --sheet WORK/bursts
  python3 bursts.py export "SOURCE/FOLDER" --first DSC00101 --last DSC00151 -o WORK/b1

--first and --last name a burst, or a part of one (photos left out at either end).

A burst here is one unbroken run: frames chained at most 250 ms apart, split again wherever a
pause is over 3.5 times the run's usual interval (the camera stopped, so the next frame is
another moment). Times are the files' EXIF sub-second times (exiftool); subfolders count too.
list --sheet also crops the bird out of two frames of each burst (detect.py) onto sheets to
look at: which species, flying or perched.

Reads Sony .ARW, Canon .CR3 and Nikon .NEF. Pictures are each RAW's embedded full-size JPEG, or with --develop the RAW itself
(develop.py). Export writes only under
-o: the JPEGs, a numbered frame folder in which a missed frame is a repeat of the one before,
clip.mp4 at the run's frame rate, and burst.json (per frame: slot, file, real or repeat, the
bird's box; where the camera slowed), which follow.py and interp.py --fill read. The camera
slowing (a full buffer: several missed frames close together) is flagged wherever it falls in
the burst, in the list and in the export. A burst shot upright is stored on its side, its turn in
each file's EXIF orientation: its pictures are stood up after they are made (a RAW is developed as
it was recorded, beside its embedded JPEG, which is stored the same way); one that turns partway,
or is mirrored, is not exported. A burst with files gone from the
folder (a hole in the file numbers) is listed but not exported: those frames were taken, so
they are not made.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)
import _developed  # noqa: E402

HERE = Path(__file__).resolve().parent

FFMPEG_SKILL = Path(__file__).resolve().parents[1] / "vendor/ffmpeg-skill"
RAW = {".arw", ".cr3", ".nef"}                             # Sony, Canon, Nikon
ADOBE = Path(os.environ.get("BIRD2CLIP_DNG", "/Applications/Adobe DNG Converter.app/Contents/MacOS/Adobe DNG Converter"))


TURN = {3: 2, 6: 3, 8: 1}                                 # EXIF orientation -> quarter turns anticlockwise to stand up


def turned(run: list[dict]) -> int:
    """The EXIF orientation every frame of the run shares (1: as stored). Fails on a burst that turns or is mirrored."""
    found = {f["orientation"] or 1 for f in run}
    if len(found) > 1:
        fail("this burst turns partway (the camera was rotated while shooting): give --first and --last for "
             "the photos on one side of the turn")
    o = found.pop()
    if o != 1 and o not in TURN:
        fail(f"this burst's photos are mirrored (EXIF orientation {o}): not handled")
    return o


def stand_up(src: Path, dst: Path, o: int) -> Path:
    """src as it is seen (EXIF orientation o), saved to dst with src's own JPEG tables: no visible loss."""
    from PIL import Image, JpegImagePlugin
    with Image.open(src) as im:
        keep = {"qtables": im.quantization} if getattr(im, "quantization", None) else {"quality": 95}
        sampling = JpegImagePlugin.get_sampling(im) if im.format == "JPEG" else -1
        if sampling != -1:
            keep["subsampling"] = sampling
        up = im.transpose((None, Image.Transpose.ROTATE_90, Image.Transpose.ROTATE_180, Image.Transpose.ROTATE_270)[TURN[o]])
    tmp = dst.with_name(dst.name + ".part")
    up.save(tmp, "JPEG", **keep)
    os.replace(tmp, dst)
    return dst


def stood_up(run: list[dict], jpgs: list[Path], out: Path) -> list[Path]:
    """The run's pictures as they are seen: stood up under out when it was shot upright, else jpgs as they are."""
    turn = turned(run)
    if turn == 1:
        return jpgs
    out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(8) as ex:
        return list(ex.map(lambda p: stand_up(p, out / p.name, turn), jpgs))


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def outside(out: Path, folder: Path) -> Path:
    out = out.resolve()
    if out == folder or folder in out.parents:
        fail("write outside the photo folder")
    return out


def shot_at(s: str) -> datetime | None:
    m = re.match(r"(\d{4}:\d\d:\d\d \d\d:\d\d:\d\d)\.(\d+)", s)
    if not m:
        return None
    return datetime.strptime(m[1], "%Y:%m:%d %H:%M:%S") + timedelta(seconds=float("0." + m[2]))


def frames_of(folder: Path) -> list[dict]:
    if not folder.is_dir():
        fail(f"{folder} is not a folder")
    files = []
    for d, subs, names in os.walk(folder):
        subs[:] = [s for s in subs if not s.startswith(".")]
        files += [os.path.join(d, n) for n in names if Path(n).suffix.lower() in RAW and not n.startswith(".")]
    if not files:
        fail(f"no Sony .ARW, Canon .CR3 or Nikon .NEF files in {folder}")

    def read(part: list[str]) -> list[dict]:
        r = subprocess.run(["exiftool", "-fast2", "-n", "-json", "-SubSecDateTimeOriginal", "-Orientation", "-Model",
                            "-charset", "filename=utf8", "-@", "-"], input="\n".join(part), capture_output=True, text=True)
        return json.loads(r.stdout or "[]")

    def read_all(paths: list[str]) -> dict[str, dict]:
        k = min(8, len(paths))
        with ThreadPoolExecutor(8) as ex:
            return {row["SourceFile"]: row for part in ex.map(read, [paths[i::k] for i in range(k)]) for row in part}

    # From a copy of each file's first 256 KB: a few seconds, where exiftool on whole CR3s on a
    # network drive took two minutes. A file whose time is not in there is read whole.
    with tempfile.TemporaryDirectory(prefix="bird2clip-times-") as tmp:
        def head(i: int) -> str:
            copy = os.path.join(tmp, f"{i:06d}{Path(files[i]).suffix}")
            with open(files[i], "rb") as src, open(copy, "wb") as dst:
                dst.write(src.read(256 * 1024))
            return copy

        with ThreadPoolExecutor(16) as ex:
            heads = list(ex.map(head, range(len(files))))
        got = read_all(heads)
    rows = [dict(got.get(h, {}), SourceFile=f) for h, f in zip(heads, files)]
    late = [r["SourceFile"] for r in rows if not shot_at(str(r.get("SubSecDateTimeOriginal", "")))]
    if late:
        whole = read_all(late)
        rows = [whole.get(r["SourceFile"], r) for r in rows]
    out = [dict(name=os.path.basename(r["SourceFile"]), path=r["SourceFile"], t=t, orientation=r.get("Orientation"),
                camera=str(r.get("Model", ""))) for r in rows if (t := shot_at(str(r.get("SubSecDateTimeOriginal", ""))))]
    if not out:
        fail(f"none of the {len(files)} RAWs record fractions of a second, so bursts cannot be timed from them")
    if len(out) < len(files):
        print(f"note: {len(files) - len(out)} of {len(files)} files have no sub-second time and are left out", file=sys.stderr)
    return sorted(out, key=lambda f: (f["camera"], f["t"], f["name"]))    # two cameras in one folder never mix


def libraw_knows(path: str) -> bool:
    """Whether LibRaw reads this camera's RAWs, colour and all; if not, they go through Adobe DNG Converter."""
    import rawpy
    try:
        with rawpy.imread(path) as r:
            return bool(r.rgb_xyz_matrix.any())      # all zero: LibRaw opens it but does not know the camera's colour
    except rawpy.LibRawError:
        return False


def gaps_of(run: list[dict]) -> list[float]:
    return [(b["t"] - a["t"]).total_seconds() for a, b in zip(run, run[1:])]


def runs_of(frames: list[dict]) -> list[list[dict]]:
    chains, cur = [], []
    for f in frames:
        if cur and (f["camera"] != cur[-1]["camera"] or (f["t"] - cur[-1]["t"]).total_seconds() > 0.25):
            chains.append(cur); cur = []
        cur.append(f)
    if cur:
        chains.append(cur)
    runs = []
    for c in chains:
        if len(c) < 2:
            continue
        gaps = gaps_of(c)
        usual = sorted(gaps)[len(gaps) // 2]
        cur = [c[0]]
        for f, g in zip(c[1:], gaps):
            if g > 3.5 * usual:
                runs.append(cur); cur = []
            cur.append(f)
        runs.append(cur)
    return [r for r in runs if len(r) >= 4]


def rate_of(run: list[dict]) -> int:
    gaps = sorted(gaps_of(run))
    # the mean of the ordinary gaps: times to 10 ms (Canon, Nikon) read a 25 ms gap as 20 or 30
    usual = [g for g in gaps if g <= 1.6 * gaps[len(gaps) // 2]]
    usual = sum(usual) / len(usual)
    rates = (1, 2, 3, 5, 6, 8, 10, 12, 15, 20, 24, 25, 30, 40, 50, 60, 120)   # what cameras shoot
    return min(rates, key=lambda r: abs(r * usual - 1))


def slots_of(run: list[dict], fps: int) -> list[int]:
    """Each frame's place in the clip; two real frames never share one."""
    out: list[int] = []
    for f in run:
        s = round((f["t"] - run[0]["t"]).total_seconds() * fps)
        out.append(max(s, out[-1] + 1) if out else s)
    return out


def removed_from(run: list[dict]) -> int:
    """Files gone from inside the run: holes in numbers that otherwise go up by one."""
    nums = [int(m[0]) for f in run if (m := re.search(r"\d+$", Path(f["name"]).stem))]
    steps = [b - a for a, b in zip(nums, nums[1:])]
    if len(nums) < len(run) or sorted(steps)[len(steps) // 2] != 1:
        return 0
    return sum(s - 1 for s in steps if 1 < s < 1000)


def slowed_of(run: list[dict], fps: int) -> list[dict]:
    """Where the camera fell behind its rate: two or more gaps of a missed frame or more, at most
    two ordinary gaps apart (a full buffer: 30 fps fell to about 12). One lone missed frame is not one."""
    slots = slots_of(run, fps)
    late = [k for k, (a, b) in enumerate(zip(slots, slots[1:])) if b - a > 1]
    groups: list[list[int]] = []
    for k in late:
        if groups and k - groups[-1][-1] <= 3:
            groups[-1].append(k)
        else:
            groups.append([k])
    out = []
    for g in groups:
        if len(g) < 2:
            continue
        a, b = g[0], g[-1] + 1                        # frames a..b: the stretch, from the last frame on time
        where = "end" if b >= len(run) - 3 else "start" if a <= 2 else "middle"
        if where == "end":
            b = len(run) - 1
        if where == "start":
            a = 0
        secs = (run[b]["t"] - run[a]["t"]).total_seconds()
        out.append(dict(where=where, first=Path(run[a]["name"]).stem, last=Path(run[b]["name"]).stem,
                        from_slot=slots[a], to_slot=slots[b], seconds=round(secs, 2),
                        fps=round((b - a) / secs) if secs else fps))
    return out


def part(runs: list[list[dict]], first: str, last: str) -> list[dict] | None:
    """The frames from FIRST to LAST of one burst: all of it, or part, as when photos are left out
    at either end (a bird cut by the photo's edge)."""
    for r in runs:
        stems = [Path(f["name"]).stem for f in r]
        if first in stems and last in stems and stems.index(first) <= stems.index(last):
            return r[stems.index(first): stems.index(last) + 1]
    return None


def slowed_text(s: dict) -> str:
    span = {"end": f"the last {s['seconds']} s", "start": f"the first {s['seconds']} s"}.get(
        s["where"], f"{s['seconds']} s from {s['first']}")
    return f"camera slowed to {s['fps']} fps for {span}"


def describe(run: list[dict]) -> dict:
    fps = rate_of(run)
    slots = slots_of(run, fps)[-1] + 1
    gone = removed_from(run)
    return dict(first=Path(run[0]["name"]).stem, last=Path(run[-1]["name"]).stem, camera=run[0]["camera"], frames=len(run),
                date=run[0]["t"].strftime("%Y-%m-%d"), start=run[0]["t"].strftime("%H:%M:%S"), seconds=round(slots / fps, 2), fps=fps,
                missed=max(0, slots - len(run) - gone), removed=gone, slowed=[] if gone else slowed_of(run, fps))


def save_jpegs(run: list[dict], out: Path) -> list[Path]:
    """Each frame's embedded full-size JPEG, under out."""
    out.mkdir(parents=True, exist_ok=True)

    def save(f: dict) -> Path | None:
        jpg = out / (Path(f["name"]).stem + ".jpg")
        if not jpg.exists() or jpg.stat().st_size == 0:
            with open(jpg, "wb") as fh:
                r = subprocess.run(["exiftool", "-b", "-JpgFromRaw", f["path"]], stdout=fh, stderr=subprocess.DEVNULL)
            if r.returncode != 0 or jpg.stat().st_size == 0:
                return None
        return jpg

    with ThreadPoolExecutor(8) as ex:
        made = list(ex.map(save, run))
    bad = [f["name"] for f, p in zip(run, made) if p is None]
    if bad:
        fail(f"no embedded full-size JPEG could be read from {', '.join(bad[:5])}")
    return made


def detect(*args: str) -> subprocess.Popen:
    try:
        return subprocess.Popen(["sh", str(HERE / "run.sh"), "detect.py", *args],
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    except FileNotFoundError:
        fail("uv is not installed (the bird detector runs with it)")


def cmd_list(a) -> None:
    folder = Path(a.folder).resolve()
    frames = frames_of(folder)
    runs = runs_of(frames)
    if a.first and a.last:                            # only that part of a burst
        runs = [p for p in [part(runs, a.first, a.last)] if p]
    pairs = [(describe(r), r) for r in runs]
    if a.with_:                                       # only the bursts these photos belong to
        want = {Path(w).name for w in a.with_}
        pairs = [(d, r) for d, r in pairs if any(f["name"] in want for f in r)]
        for w in sorted(want - {f["name"] for _, r in pairs for f in r}):
            print(f"note: {w} is not part of a burst (4 or more frames in a row)", file=sys.stderr)
    else:
        pairs = [(d, r) for d, r in pairs if d["frames"] >= a.min_frames]
    rows = [d for d, _ in pairs]
    cameras = len({d["camera"] for d in rows}) > 1
    first = {}                                        # one RAW per camera, to ask LibRaw
    for d, r in pairs:
        first.setdefault(d["camera"], r[0]["path"])
    need = set() if ADOBE.exists() else {c for c, f in first.items() if not libraw_knows(f)}
    for d in rows:
        d["needs_converter"] = d["camera"] in need
    pages: list[str] = []
    if a.sheet and pairs:
        sheet = outside(Path(a.sheet), folder)
        sheet.mkdir(parents=True, exist_ok=True)
        proc = detect("-", "--sheet", "-o", str(sheet / "sheet.jpg"))    # loads its model while the pictures come out
        with tempfile.TemporaryDirectory(prefix="bird2clip-list-") as tmp, ThreadPoolExecutor(8) as ex:
            # a folder per burst: two cameras or two subfolders can use the same file names
            def two(n: int) -> list[Path]:                # a quarter and three quarters in, each stood up as it was shot
                fs = [pairs[n][1][len(pairs[n][1]) * q // 4] for q in (1, 3)]
                return [stand_up(p, p, f["orientation"]) if f["orientation"] in TURN else p
                        for f, p in zip(fs, save_jpegs(fs, Path(tmp) / f"{n:03d}"))]
            pics = list(ex.map(two, range(len(pairs))))
            jobs = [dict(label=f"{d['first']}-{d['last'][-4:]}  {d['start']}", pictures=[str(p) for p in ps]) for d, ps in zip(rows, pics)]
            pages = [p for p in proc.communicate(json.dumps(jobs))[0].split("\n") if p]
        if proc.returncode != 0:
            fail("the bird detector failed (its message is above)")
    if a.json:
        print(json.dumps(rows, indent=1))
        print("\n".join(pages), file=sys.stderr)
        return
    for r in rows:
        print(f"{r['first']}-{r['last'][-4:]}  {r['start']}  {r['frames']:3d} frames  {r['seconds']:4.1f} s  "
              f"{r['fps']:2d} fps  missed {r['missed']:2d}"
              + "".join(f"  {slowed_text(s)}" for s in r["slowed"])
              + (f"  {r['removed']} files gone: not exportable" if r["removed"] else "")
              + (f"  {r['camera']}" if cameras else ""))
    print(f"{len(rows)} bursts")
    for c in sorted(need):
        print(f"develop: {c or 'this camera'}'s RAWs need Adobe DNG Converter, not installed: camera JPEGs, "
              "or the user installs it (talk.md)")
    for p in pages:
        print(f"sheet: {p}")


def cmd_export(a) -> None:
    folder = Path(a.folder).resolve()
    out = outside(Path(a.output), folder)
    runs = runs_of(frames_of(folder))
    run = part(runs, a.first, a.last)
    if run is None or len(run) < 4:
        fail(f"no burst holds {a.first} to {a.last}, 4 frames or more; see `bursts.py list`")
    o = turned(run)                                        # one that turns partway stops here, before developing
    d = describe(run)
    if d["removed"]:
        fail(f"{d['removed']} of this burst's RAWs are gone from the folder (set aside or deleted)")
    fps = d["fps"]
    jpgs = save_jpegs(run, out / "jpg")
    if a.develop:
        dev = out / "dev"
        made = [dev / p.name for p in jpgs]
        names = [Path(f["name"]).stem for f in run]
        if _developed.ready(out, names[0], names[-1], a.lift, a.detail):
            print(f"developed before: {len(made)} photos, the same settings", file=sys.stderr)
            said = _developed.said(out)                    # how far the bird was lifted then, for the report
            if said:
                print(said, file=sys.stderr)
        else:
            _developed.forget(out)
            dev.mkdir(exist_ok=True)
            (out / "develop.json").write_text(json.dumps(dict(lift=a.lift, detail=a.detail, turn=TURN.get(o, 0), frames=[
                dict(raw=f["path"], jpeg=str(p), out=str(m)) for f, p, m in zip(run, jpgs, made)])))
            r = subprocess.run(["sh", str(HERE / "run.sh"), "develop.py", str(out / "develop.json")],
                               stderr=subprocess.PIPE, text=True)
            sys.stderr.write(r.stderr)
            if r.returncode != 0:
                fail("developing the RAWs failed (the message is above); without --develop the camera's JPEGs are used")
            _developed.record(out, names, a.lift, a.detail,
                              next((l for l in r.stderr.splitlines() if l.startswith("bird lift")), ""))
        jpgs = made
    jpgs = stood_up(run, jpgs, out / "up")                 # shot upright: stood up, from whichever pictures were made
    frames_dir = out / "frames"
    frames_dir.mkdir(exist_ok=True)
    slots = {s: i for i, s in enumerate(slots_of(run, fps))}
    manifest, last = [], None
    for s in range(max(slots) + 1):
        real = s in slots
        last = slots[s] if real else last
        dst = frames_dir / f"{s:04d}.jpg"
        dst.unlink(missing_ok=True)                        # it may be the other kind, from an earlier export
        os.link(jpgs[last], dst)
        manifest.append(dict(slot=s, name=Path(run[last]["name"]).stem, real=real, box=None))
    probe = subprocess.run(["exiftool", "-s3", "-ImageWidth", "-ImageHeight", str(frames_dir / "0000.jpg")],
                           capture_output=True, text=True).stdout.split()
    # the detector runs beside the encode, on the same pictures
    boxes = out / "boxes.json"
    seed = []
    if a.seed and a.seed_photo:                            # the bird the user clicked, in that photo: followed from there
        k = next((m["slot"] for m in manifest if m["real"] and m["name"] == a.seed_photo), None)
        seed = ["--seed", a.seed, "--seed-frame", str(k)] if k is not None else []   # a photo left out: as found
    det = detect(str(frames_dir / "%04d.jpg"), "-o", str(boxes), "--overwrite", *seed)
    clip = out / "clip.mp4"
    seq = subprocess.run([sys.executable, str(FFMPEG_SKILL / "scripts" / "sequence.py"), "--dir", str(frames_dir),
                          "--pattern", "%04d.jpg", "--fps", str(fps), "--quality", "14", "--preset", "veryfast",
                          "-o", str(clip), "--overwrite", "--json-brief"], capture_output=True, text=True)
    det.communicate()
    if seq.returncode != 0:
        fail(f"sequence.py failed: {seq.stdout[-600:]} {seq.stderr[-600:]}")
    if det.returncode != 0:
        fail("the bird detector failed (its message is above)")
    det_doc = json.loads(boxes.read_text())
    found, centres = det_doc["boxes"], det_doc.get("centres") or [None] * len(det_doc["boxes"])
    if len(found) != len(manifest):
        fail(f"the detector read {len(found)} of {len(manifest)} frames")
    for m, b, c in zip(manifest, found, centres):
        m["box"] = b if m["real"] else None
        m["centre"] = c if m["real"] and b else None
    with_bird = sum(1 for m in manifest if m["box"])
    doc = dict(d, boxes=with_bird, folder=str(folder), clip=str(clip), width=int(probe[0]), height=int(probe[1]),
               held=[m["slot"] for m in manifest if not m["real"]], frames_detail=manifest)
    (out / "burst.json").write_text(json.dumps(doc, indent=1))
    print(json.dumps({k: v for k, v in doc.items() if k != "frames_detail"}, indent=1) if a.json else
          f"exported {d['first']}..{d['last']}: {d['frames']} frames, {len(manifest)} slots at {fps} fps "
          f"({len(doc['held'])} missed, repeated for now), {probe[0]}x{probe[1]}, bird found in {with_bird}/{d['frames']} -> {clip}"
          + "".join(f"\n{slowed_text(s)} ({s['first']}..{s['last']}): interp.py --fill judges its made frames, "
                    f"and cuts it off if they break" for s in d["slowed"]))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("list"); l.add_argument("folder")
    l.add_argument("--sheet", help="a folder for sheets of each burst's bird (needs the bird detector)")
    l.add_argument("--min-frames", type=int, default=8); l.add_argument("--json", action="store_true")
    l.add_argument("--first"); l.add_argument("--last", help="with --first: only that part of a burst")
    l.add_argument("--with", dest="with_", nargs="+", metavar="PHOTO",
                   help="only the bursts these photos belong to (one photo per burst the user wants)")
    e = sub.add_parser("export"); e.add_argument("folder"); e.add_argument("--first", required=True)
    e.add_argument("--last", required=True); e.add_argument("-o", "--output", required=True)
    e.add_argument("--develop", action="store_true", help="develop the RAWs (AI denoise, bird opened up) instead of their JPEGs: develop.py")
    e.add_argument("--lift", type=float, default=1.0, help="with --develop: how far to open a dark bird, 0 to 1 (default 1)")
    e.add_argument("--detail", type=float, default=0.6,
                   help="with --develop: how much of the camera's fine detail goes back after the denoise: 0.6 (default), "
                        "1 lighter noise reduction (more feather detail and grain), 0.3 stronger (smoother)")
    e.add_argument("--seed", help="FX,FY, shares of the photo: where the user clicked on the bird to follow (with --seed-photo)")
    e.add_argument("--seed-photo", help="the photo --seed was given in, its name without extension")
    e.add_argument("--json", action="store_true")
    a = ap.parse_args()
    cmd_list(a) if a.cmd == "list" else cmd_export(a)


if __name__ == "__main__":
    main()
