#!/usr/bin/env python3
"""Make in-between frames with RIFE, keeping every real frame: smooth a low frame rate run
(--to-fps), slow a clip down (--slow), or replace a burst's missed frames (--fill).

  python3 interp.py perched_5fps.mp4 --to-fps 30 -o perched_30fps.mp4
  python3 interp.py landing.mp4 --slow 2 -o landing_slow2x.mp4
  python3 interp.py landing.mp4 --fill WORK/b06562/burst.json -o landing_filled.mp4

--fill takes bursts.py's burst.json (its "held" slots: frames the camera missed, repeated for
now) or a comma list of frame numbers, and makes each from the real frames on either side.

Every made frame is then judged (judge.py: made forward and backward, broken where the two
part). A broken one is replaced by the nearest real frame (held), except with --fill where the
camera slowed (burst.json's "slowed"): broken frames there cut the clip back to its real frames
on time, at the start or end, or keep the longer side when the slowing is in the middle,
since holding there repeats frame after frame. The report says what was held and cut;
--no-judge leaves every made frame as RIFE made it. --hold lists made frames to hold whatever
the judge says (frame numbers out, as the report's scores name them): what Claude, or the user,
saw broken; held, never cut, so the frames after keep their numbers.

RIFE (rife-ncnn-vulkan, MIT, model rife-v4.6) runs on the Mac's GPU. It is installed by
install_rife.sh into ~/.local/share/bird2clip/rife-ncnn-vulkan (or $BIRD2CLIP_RIFE).
Real frames land on whole multiples of the new rate (5 -> 30 fps: every 6th frame; --slow 2:
every other frame), so --to-fps should be a whole multiple of the clip's rate. The output is
picture only: the clip ends on its last real frame, and any sound is left out.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

RIFE = Path(os.environ.get("BIRD2CLIP_RIFE") or _tools.SHARE / "rife-ncnn-vulkan")


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def rife(binary: Path, model: Path, p: Path, q: Path, out: Path, t: float) -> None:
    r = subprocess.run([str(binary), "-0", str(p), "-1", str(q), "-o", str(out), "-s", f"{t:.4f}", "-m", str(model)],
                       capture_output=True, text=True)
    if r.returncode != 0 or not out.exists():
        fail(f"RIFE failed on {out.name}: {r.stderr.strip()[-300:]}")


def rife_each(binary: Path, model: Path, jobs: list[tuple]) -> None:
    """rife() on each (p, q, out, t), four at once: each start loads RIFE anew, about half a second,
    and side by side they overlap (22 frames: 16.8 s one at a time, 6.2 s four at once, the same
    frames; TRIALS.md, 2026-12-12)."""
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda j: rife(binary, model, *j), jobs))


def encode(frames: Path, fps: Fraction, crf: int, out: Path) -> dict:
    """The PNG frames as an H.264 clip: the command sequence.py writes for RGB frames (BT.709, the
    same scaling and tags), read in order by ffmpeg itself. sequence.py first decodes every frame to
    check it and reads them as a list, 14 s for 123 frames at 1440x2560 where this takes 3 s, the
    same frames (scripts/selftest.py). RIFE wrote them a moment ago: a broken one fails the encode."""
    first = sorted(frames.glob("*.png"))
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                         "-of", "csv=p=0", str(first[0])], capture_output=True, text=True)
    w, h = (int(v) // 2 * 2 for v in pr.stdout.strip().split(","))
    # the frames are numbered in order, with gaps where made frames were dropped: renumbered by links
    seq = frames / "seq"
    seq.mkdir()
    for k, f in enumerate(first):
        os.link(f, seq / f"{k:06d}.png")
    rate = f"{fps.numerator}/{fps.denominator}"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-protocol_whitelist", "file",
                        "-framerate", rate, "-i", str(seq / "%06d.png"),
                        "-vf", f"scale=out_color_matrix=bt709:out_range=tv,format=yuv444p,scale={w}:{h},setsar=1,fps={rate}",
                        "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", "-x264-params", "colorprim=bt709:transfer=bt709:colormatrix=bt709",
                        "-an", str(out)], capture_output=True, text=True)
    shutil.rmtree(seq, ignore_errors=True)
    if r.returncode != 0 or not out.exists():
        return {"status": "failed", "error": r.stderr[-800:]}
    return {"status": "completed", "wrote": [str(out)]}


def folder_rife(binary: Path, model: Path, src: Path, dst: Path, n: int, k: int) -> list[Path]:
    """n * k frames from a folder of n: RIFE's folder mode puts output frame i at input time i * n /
    count, so every k-th one lands exactly on a real frame (passed through untouched); asking for
    (n - 1) * k + 1 would put almost none on a real frame. The k - 1 past the last real frame go."""
    r = subprocess.run([str(binary), "-i", str(src), "-o", str(dst), "-m", str(model), "-n", str(n * k)],
                       capture_output=True, text=True)
    made = sorted(dst.glob("*.png"))
    if r.returncode != 0 or len(made) != n * k:
        fail(f"RIFE made {len(made)} of {n * k} frames: {r.stderr.strip()[-500:]}")
    for extra in made[(n - 1) * k + 1:]:
        extra.unlink()
    return made


def judge(binary: Path, model: Path, tmp: Path, made: list[dict], files: list[Path], n: int, k: int, fill: bool):
    """judge.py's verdict on each made frame, from a second copy made backward; None if it cannot run."""
    rev = tmp / "rev"
    rev.mkdir()
    if fill:
        for m in made:
            m["rev"] = rev / m["made"].name
        rife_each(binary, model, [(m["q"], m["p"], m["rev"], 1 - m["t"]) for m in made])
    else:                                        # the real frames backward: one folder run makes every copy
        back, out = rev / "in", rev / "out"
        back.mkdir(), out.mkdir()
        for j in range(n):
            os.link(files[n - 1 - j], back / f"{j:06d}.png")
        outs = folder_rife(binary, model, back, out, n, k)
        for m in made:
            a, r = divmod(m["i"], k)
            m["rev"] = outs[(n - 2 - a) * k + (k - r)]
    jobs = tmp / "judge.json"
    jobs.write_text(json.dumps({"frames": [dict(i=m["i"], made=str(m["made"]), rev=str(m["rev"]), p=str(m["p"]),
                                                 q=str(m["q"])) for m in made]}))
    try:
        r = subprocess.run(["sh", str(Path(__file__).with_name("run.sh")), "judge.py", str(jobs)],
                           stdout=subprocess.PIPE, text=True)
    except FileNotFoundError:
        return None
    if r.returncode != 0:
        return None
    v = json.loads(r.stdout)
    return {"bad": [int(i) for i in v["bad"]], "median": v["median"], "scores": v["scores"]}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", required=True)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--to-fps", type=int, help="new frame rate, a whole multiple of the clip's (5 -> 30)")
    mode.add_argument("--slow", type=int, help="slow down this many times at the same frame rate (2 = half speed)")
    mode.add_argument("--fill", help="burst.json, or frame numbers 41,42,...: remake these from their real neighbours")
    ap.add_argument("--quality", type=int, default=14, help="CRF of the encode (default 14)")
    ap.add_argument("--no-judge", action="store_true", help="keep every made frame as RIFE made it")
    ap.add_argument("--hold", default="", help="made frames to hold anyway, frame numbers out: 12,13,40")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    t0 = time.time()
    binary, model = RIFE / "rife-ncnn-vulkan", RIFE / "rife-v4.6"
    if not binary.exists() or not model.exists():
        fail(f"RIFE is not installed in {RIFE}; run {Path(__file__).with_name('install_rife.sh')}")
    out = Path(a.output)
    if out.resolve() == Path(a.input).resolve():
        fail("the output would replace the input")
    if out.exists() and not a.overwrite:
        fail(f"{out} exists (add --overwrite to replace it)")
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                         "stream=r_frame_rate", "-of", "json", a.input], capture_output=True, text=True)
    if pr.returncode != 0:
        fail(f"ffprobe could not read {a.input}")
    fps = Fraction(json.loads(pr.stdout)["streams"][0]["r_frame_rate"])

    tmp = Path(tempfile.mkdtemp(prefix="bird2clip-interp-"))
    try:
        src, dst = tmp / "in", tmp / "out"
        src.mkdir(), dst.mkdir()
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", a.input, "-map", "0:v:0", "-fps_mode", "passthrough",
                        "-pix_fmt", "rgb24", str(src / "%06d.png")], check=True)
        n = len(list(src.glob("*.png")))
        if n < 2:
            fail("the clip has fewer than two frames")
        files = sorted(src.glob("*.png"))
        made: list[dict] = []                    # each made frame: its index out, its file, its real neighbours, its time
        slowed: list[dict] = []
        if a.fill:
            doc = json.loads(Path(a.fill).read_text()) if Path(a.fill).exists() else None
            held = doc["held"] if doc else [int(v) for v in a.fill.split(",") if v.strip()]
            slowed = doc.get("slowed", []) if doc else []
            real = [i for i in range(n) if i not in set(held)]
            for i in held:
                if not (0 <= i < n):
                    fail(f"frame {i} is outside the clip's {n} frames")
                before = [r for r in real if r < i]; after = [r for r in real if r > i]
                if not before or not after:
                    fail(f"frame {i} has no real frame on one side to make it from")
                p, q = before[-1], after[0]
                made.append(dict(i=i, made=dst / f"{i:06d}.png", p=files[p], q=files[q], t=(i - p) / (q - p)))
            rife_each(binary, model, [(m["p"], m["q"], m["made"], m["t"]) for m in made])
            for i in real:
                os.link(files[i], dst / f"{i:06d}.png")
            k, out_fps, frames_out = 1, fps, n
        elif a.to_fps:
            step = Fraction(a.to_fps) / fps
            if step.denominator != 1 or step < 1:
                fail(f"--to-fps {a.to_fps} is not a whole multiple of the clip's {float(fps):g} fps")
            k, out_fps = int(step), Fraction(a.to_fps)
        else:
            if a.slow < 2:
                fail("--slow must be 2 or more")
            k, out_fps = a.slow, fps
        if not a.fill:
            frames_out = (n - 1) * k + 1
            outs = folder_rife(binary, model, src, dst, n, k)[:frames_out]
            made = [dict(i=j, made=outs[j], p=files[j // k], q=files[j // k + 1], t=(j % k) / k)
                    for j in range(frames_out) if j % k]
        judged = None if a.no_judge or not made else judge(binary, model, tmp, made, files, n, k, bool(a.fill))
        asked = {int(v) for v in a.hold.split(",") if v.strip()}
        if asked - {m["i"] for m in made}:
            fail(f"not made frames, so nothing to hold: {', '.join(map(str, sorted(asked - {m['i'] for m in made})))}")
        kept, held_frames = (0, frames_out - 1), []
        if judged is not None or asked:
            bad = set(judged["bad"]) if judged else set()
            for s in slowed:                         # broken frames where the camera slowed: cut, not hold
                inside = sorted(i for i in bad if s["from_slot"] < i < s["to_slot"])
                if not inside:
                    continue
                head = max(r for r in range(inside[0]) if r not in set(held))        # last real frame before
                tail = min(r for r in range(inside[-1], n) if r not in set(held))    # first real frame after
                if s["where"] == "end" or (s["where"] == "middle" and head - kept[0] >= kept[1] - tail):
                    kept = (kept[0], min(kept[1], head))
                else:
                    kept = (max(kept[0], tail), kept[1])
            for m in made:
                inside = kept[0] <= m["i"] <= kept[1]
                if not inside:
                    m["made"].unlink(missing_ok=True)
                elif m["i"] in bad or m["i"] in asked:   # hold: the nearer real frame in its place
                    m["made"].unlink()
                    shutil.copyfile(m["p"] if m["t"] <= 0.5 else m["q"], m["made"])
                    held_frames.append(m["i"])
            if a.fill:
                for i in range(n):
                    if not (kept[0] <= i <= kept[1]):
                        (dst / f"{i:06d}.png").unlink(missing_ok=True)
        frames_now = len(list(dst.glob("*.png")))
        doc = encode(dst, out_fps, a.quality, out)
        new = sum(1 for m in made if kept[0] <= m["i"] <= kept[1]) - len(held_frames)
        report = {"status": doc.get("status"), "output": str(out), "wrote": doc.get("wrote"),
                  "frames_in": n, "frames_out": frames_now, "new_frames": new,
                  "fps": float(out_fps), "seconds": round(time.time() - t0, 1)}
        if judged is not None:
            report["judged"] = {"made": len(made), "held": held_frames, "median": judged["median"], "scores": judged["scores"],
                                "kept": list(kept) if kept != (0, frames_out - 1) else None, "asked": sorted(asked)}
        elif asked:
            report["judged"] = {"made": len(made), "held": held_frames, "scores": {}, "kept": None, "asked": sorted(asked)}
        elif made and not a.no_judge:
            report["judged"] = {"error": "the judge did not run (its message is above): made frames are as RIFE made them"}
        if doc.get("status") != "completed":
            report["error"] = doc.get("error")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        j = report.get("judged") or {}
        note = ""
        if "error" in j:
            note = f"; not judged: {j['error']}"
        elif j:
            note = f"; judged {j['made']} made frames, held the real frame for {len(j['held'])}" + (
                f" ({', '.join(map(str, j['held']))})" if j["held"] else "")
            if j["kept"]:
                note += (f"; cut to frames {j['kept'][0]}..{j['kept'][1]} of {report['frames_in']}: "
                         f"the made frames broke where the camera slowed")
        print(f"{report['status']}: {report['frames_out'] - report['new_frames']} real frames + {report['new_frames']} RIFE frames -> {out} "
              f"({report.get('wrote')}) in {report['seconds']} s{note}")
    sys.exit(0 if report["status"] == "completed" else 1)


if __name__ == "__main__":
    main()
