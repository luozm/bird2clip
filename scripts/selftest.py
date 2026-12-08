#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26", "pillow>=10", "rawpy==0.27.0"]
# ///
"""Check what the code alone decides, on made-up clips: no photos, no network. Says nothing
about the picture.

  uv run selftest.py                      # everything, run afresh (CI, dev/release.sh)
  uv run selftest.py --changed FILE ...   # only the groups those files reach (the commit hook)

A group reaches its scripts, every script they name or import, and vendor/ when one uses
ffmpeg-skill: read from the scripts each run, so no list goes stale. Reaching too much only
runs more. The whole clip reaches what its last run of make.py ran, and the scripts those
import: a change that makes it run another script changes one it ran, so it runs and learns.
With --changed, a group whose files are byte for byte those of an earlier pass (with the same
FFmpeg) is not run again. Passes and what the whole clip ran are kept in ~/.cache/bird2clip.
Lock (lock.py, checklock.py), on a clip with a known shake:
 1. the unlocked clip must fail checklock.py (or the check itself is broken);
 2. lock.py's path must follow the known shake to within 3 px in every frame;
 3. the locked clip must pass checklock.py.
Finish (finish.py), on a made-up video:
 4. where and when it was filmed is not in the clip;
 5. it is, from the source, when asked (--keep-metadata).
The report's words (make.py), asked directly:
 6. no sound is put down to its cause: the video, a burst, or slow motion;
28. a brightened bird is reported in stops, from the dark tones measured, never the lift amount.
A whole clip (make.py), one made-up second; skipped where the bird detector is not installed,
as on CI, and dev/release.sh refuses a skip:
 7. where and when it was filmed does not reach the clip, and the report says so;
 8. muted by default: the clip has no sound track, and the report says so.
Setup (setup.sh), on made-up downloads into a made-up tools folder, no network:
 9. on its own it only reads, and plans what is missing, with sizes and one question;
10. the question names the tools and asks, with the size and the folder, and points at no
    prompt; a converter that is not there is not brought up;
11. Adobe DNG Converter, when there, is named as ready;
12. --install puts each tool in place, checked, and then says all is ready;
13. a download that does not match its published SHA-256 is not installed.
Uninstall (setup.sh --uninstall), in a made-up home folder:
14. on its own it removes nothing, and says what goes, what stays, and asks;
15. with --yes it removes the installed skill and its tools folder, and nothing beside them;
16. a developer's checkout is never removed.
Own Python (run.sh), with logging stand-ins for the developer-tools stubs first on the PATH;
skipped where Bird2Clip's Python is not installed, as on CI, and dev/release.sh refuses a skip:
17. scripts run on Bird2Clip's own Python and run none of them.
48. a script still running keeps its Python while the same script starts again and again (a check
    while the page makes a clip): its environment is made once, not anew on every run; a script with
    no packages runs as it is, saying nothing more.
Bird names (names.py), on eBird's list and made-up Macs:
18. a bird is named as eBird names it, whatever spelling or old name it is given by, and in file
    names by its English name, plain;
19. a name since split, or two names of different species, give the candidates, never one
    picked; a name not in the list is never made up;
20. names come in the languages the user reads, and the user's choice is kept.
The check before making (make.py --check, _check.py), on made-up boxes and camera paths:
21. a bird cut by the photo's edge, or not found, is found before making, placed at the start, the
    end or the middle, with the photo to start or end on;
22. a flight under 15 fps is said to be choppy; a perched burst at that rate is not;
23. a bird that goes further than the frame can follow is found; one that stays near the middle is not;
24. a held-steady video whose camera moves past 1440's room is found, and 1080, which fits, named;
25. the time a step will take follows this Mac's earlier runs of it.
And on the whole made-up clip above:
26. make.py --check makes nothing, writes only under its work folder, and marks a bird's centre
    given by hand for the user to confirm;
27. a clip made again goes beside the first as -v2, and the first is never replaced.
Framing (follow.py), on made-up clips and the bird's boxes:
29. a bird that crosses the photo: --body holds its middle centred in a smaller frame, where the
    whole-bird frame leaves it off centre;
30. --mode pan keeps the camera's slow pan and takes out its shake;
31. a take-off, a long perched start and then spread wings: the whole bird in every frame;
32. a bird the photo's own edge cuts is not counted whole, and its frames are named.
Choices (make.py, _check.py, _progress.py):
33. a flight under 15 fps leaves skipped frames as shot; others are filled;
34. the choices the user made are offered next time as their last;
35. while Claude waits for an answer after a check, the open progress page says to answer in the chat.
Packages (every script), read from the scripts:
36. a script that another runs with its own Python, or imports, finds every package it asks for there.
A camera whose RAWs need Adobe DNG Converter (make.py, bursts.py), on made-up RAWs, without it:
37. a make that would develop them stops before it starts and says why; with --jpeg it goes on.
And on the made-up boxes and pages of the check above (make.py, _check.py, _progress.py):
38. a flight under 15 fps, or a bird the photo's edge cuts in the middle of a burst, is asked
    about first and alone: better posted as photos, not made by default;
39. in such a flight, slow motion and AI-filled frames are neither offered nor carried over from
    last time, and a make with --slow stops before it starts (on the made-up RAWs);
40. the progress page updates in place, never reloading, for as long as it is open; after a
    check, the clip's card shows the check's preview, and the check opens the page if none is.
Each need is checked once, at the cheapest level that proves it.
Writes only to a temporary folder. Exit 0 when none fails.
"""
from __future__ import annotations

import hashlib
import shutil
import io
import json
import os
import re
import time
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "bird2clip" / "selftest"
W, H, N, FPS, MARGIN = 1280, 960, 60, 30, 60
OW, OH = 480, 640
ERR_PX = 3                                        # lock's path moves in 2-pixel steps


def shake() -> np.ndarray:
    """Pixels the camera moves from frame 0: hand tremor over a slow drift."""
    rng = np.random.default_rng(7)
    t = np.arange(N) / FPS
    xy = np.stack([14 * np.sin(5.1 * t) + 10 * t, 11 * np.sin(6.7 * t + 1) - 8 * t], 1) + rng.normal(0, 2.5, (N, 2))
    return np.rint(xy - xy[0]).astype(int)


def scene(W: int = W, H: int = H) -> np.ndarray:
    """A still scene with detail at several sizes, larger than the frame by MARGIN each side."""
    rng = np.random.default_rng(3)
    h, w = H + 2 * MARGIN, W + 2 * MARGIN
    img = np.full((h, w), 128.0)
    for cell, strength in ((32, 30), (8, 25), (4, 15)):
        coarse = rng.normal(0, strength, (h // cell + 1, w // cell + 1))
        img += np.kron(coarse, np.ones((cell, cell)))[:h, :w]
    return np.clip(img, 16, 235)


def make(path: Path, moves: np.ndarray, W: int = W, H: int = H, extra: tuple = ()) -> None:
    """The shaking clip; extra: ffmpeg arguments after the picture's input (a sound, a location)."""
    img, rng = scene(W, H), np.random.default_rng(5)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", *extra, "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                            "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for dx, dy in moves:
        f = img[MARGIN + dy:MARGIN + dy + H, MARGIN + dx:MARGIN + dx + W] + rng.normal(0, 3, (H, W))
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("error: ffmpeg could not make the test clip")


def run(script: str, *args: str) -> tuple[int, dict]:
    r = subprocess.run([sys.executable, str(HERE / script), *args, "--json"], capture_output=True, text=True)
    try:
        return r.returncode, json.loads(r.stdout)
    except ValueError:
        sys.exit(f"error: {script} gave no report: {r.stderr.strip()[-600:]}")


LOCATION = "+12.3456+065.4321/"                    # open sea
FILMED = ("-metadata", f"location={LOCATION}", "-metadata", f"com.apple.quicktime.location.ISO6709={LOCATION}",
          "-metadata", "creation_time=2020-05-01T06:30:00Z", "-movflags", "use_metadata_tags")
SOUND = ("-f", "lavfi", "-i", "sine=frequency=440:duration=2", "-shortest", "-c:a", "aac")


def lock_checks(tmp: Path) -> list:
    moves, results = shake(), []
    src, locked = tmp / "src" / "shaking.mp4", tmp / "locked.mp4"
    src.parent.mkdir()
    make(src, moves)
    code, rep = run("checklock.py", str(src))
    results.append((code == 1 and rep["status"] == "fail", "unlocked clip fails the check",
                    f"largest jump {rep['largest_jump_px']} px, drift {rep['largest_drift_px']} px"))
    x0, y0 = (W - OW) // 2, (H - OH) // 2
    code, rep = run("lock.py", str(src), "--size", f"{OW}x{OH}", "--render", str(locked))
    if code != 0:
        sys.exit(f"error: lock.py failed: {rep.get('render')}")
    points, k, worst = json.loads(Path(rep["path"]).read_text())["points"], 0, 0.0
    for i, (dx, dy) in enumerate(moves):       # a point holds until the next one
        while k + 1 < len(points) and points[k + 1]["t"] <= i / FPS:
            k += 1
        worst = max(worst, abs(points[k]["x"] - (x0 - dx)), abs(points[k]["y"] - (y0 - dy)))
    results.append((worst <= ERR_PX, "lock follows the known shake", f"worst {worst:g} px off, {ERR_PX} allowed"))
    code, rep = run("checklock.py", str(locked))
    results.append((code == 0, "locked clip passes the check",
                    f"largest jump {rep['largest_jump_px']} px, drift {rep['largest_drift_px']} px"))
    return results


def filmed(path: Path) -> list[str]:
    """The tags that say where or when a file was filmed."""
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags", "-of", "json", str(path)],
                       capture_output=True, text=True)
    return [k for k in json.loads(r.stdout or "{}").get("format", {}).get("tags", {})
            if "location" in k.lower() or k.lower() == "creation_time"]


def finish_checks(tmp: Path) -> list:
    src = tmp / "src" / "filmed.mp4"
    src.parent.mkdir()
    make(src, shake(), 320, 240, SOUND + FILMED)
    results = []
    for keep, what in ((False, "where and when it was filmed is not in the clip"),
                       (True, "it is, from the source, when asked (--keep-metadata)")):
        out = tmp / "out" / f"{keep}.mp4"
        r = subprocess.run([sys.executable, str(HERE / "finish.py"), str(src), "-o", str(out)]
                           + (["--keep-metadata", "--source", str(src)] if keep else []), capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"error: finish.py failed: {r.stdout.strip()[-400:]}")
        tags = filmed(out)
        results.append((len(tags) == len(filmed(src)) if keep else not tags, what, f"in the clip: {', '.join(tags) or 'none'}"))
    return results


def made(tmp: Path, name: str, extra: tuple) -> tuple[Path, str]:
    """make.py's clip and report for one made-up second of 1600x1200 video, held still."""
    src, out = tmp / name / "src" / "src.mp4", tmp / name / "out" / "clip.mp4"
    src.parent.mkdir(parents=True)
    make(src, shake()[:FPS], 1600, 1200, extra)
    r = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), str(src), "--perched", "--bird", "800,600", "--lift", "0",
                        "--shape", "4:3", "--short", "1080", "-o", str(out), "--work", str(tmp / name / "work"), "--no-page"],
                       capture_output=True, text=True)
    if not out.exists():
        sys.exit(f"error: make.py made no clip: {(r.stdout + r.stderr).strip()[-600:]}")
    return out, r.stdout


def setting(report: str, name: str) -> str:
    line = next((x for x in report.splitlines() if x.startswith("Settings:")), "")
    return next((s.strip() for s in line[len("Settings:"):].split(";") if s.strip().startswith(name)), f"no {name} setting")


def imports(names: set[str]) -> set[str]:
    seen, todo = set(), list(names)
    while todo:
        name = todo.pop()
        if name in seen or not (HERE / name).is_file():
            continue
        seen.add(name)
        todo += [m + ".py" for m in re.findall(r"^\s*(?:from|import)\s+(_\w+)", (HERE / name).read_text(), re.M)]
    return seen


def learn(log: Path) -> None:
    """Keep what this run of make.py ran: the whole clip's reach next time."""
    text = log.read_text()
    ran = set(re.findall(re.escape(str(HERE)) + r"/(\w+\.py)", text)) | {"make.py"}
    paths = {"scripts/selftest.py"} | {f"scripts/{n}" for n in imports(ran)}
    if str(ROOT / "vendor") in text:
        paths.add("vendor/")
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / "reach-whole-clip.json").write_text(json.dumps(sorted(paths)))


def clip_checks(tmp: Path) -> list:
    out, report = made(tmp, "sound", SOUND + FILMED)
    learn(tmp / "sound" / "work" / "make.log")
    src = tmp / "sound" / "src" / "src.mp4"
    before = sorted(p.name for p in src.parent.iterdir())
    work = tmp / "check-work"
    ck = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), str(src), "--perched", "--bird", "800,600", "--shape", "4:3",
                        "--short", "1080", "--check", "--work", str(work), "--no-page"], capture_output=True, text=True)
    written = sorted(str(p.relative_to(tmp)) for p in tmp.rglob("*") if p.is_file() and not str(p).startswith(str(work))
                     and "sound" not in p.relative_to(tmp).parts[:1])
    point = next((l for l in ck.stdout.splitlines() if l.startswith("Bird point:")), "")
    checked = (ck.returncode == 0 and "Time: about" in ck.stdout and point and Path(point.split()[2]).exists()
               and sorted(p.name for p in src.parent.iterdir()) == before and not written)
    first = hashlib.sha256(out.read_bytes()).hexdigest()
    again = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), str(src), "--perched", "--bird", "800,600", "--lift", "0",
                            "--shape", "4:3", "--short", "1080", "-o", str(out), "--work", str(tmp / "again"), "--no-page"],
                           capture_output=True, text=True)
    v2 = out.with_name(f"{out.stem}-v2{out.suffix}")
    kept = v2.exists() and hashlib.sha256(out.read_bytes()).hexdigest() == first and "Saved as" in again.stdout
    tags, said = filmed(out), setting(report, "place and time filmed")
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0",
                        str(out)], capture_output=True, text=True)
    results = [(not tags and "removed" in said, "where and when it was filmed does not reach the clip, and the report says so",
                f"in the clip: {', '.join(tags) or 'none'}; said: {said}"),
               (not r.stdout.strip() and "muted" in setting(report, "sound"),
                "muted by default: the clip has no sound track, and the report says so",
                f"{len(r.stdout.split())} sound track(s); said: {setting(report, 'sound')}"),
               (kept, "a clip made again goes beside the first as -v2; the first is never replaced",
                f"{v2.name}: {'made' if v2.exists() else 'not made'}; first unchanged: "
                f"{hashlib.sha256(out.read_bytes()).hexdigest() == first}"),
               (checked, "make.py --check makes nothing, writes only under its work folder, and marks a bird's centre "
                "given by hand", f"exit {ck.returncode}; {point or (ck.stdout + ck.stderr).strip()[-200:]}; elsewhere: {written or 'nothing'}")]
    return results


def words_checks(tmp: Path) -> list:
    sys.path.insert(0, str(HERE))
    what = "no sound is put down to its cause: the video, a burst, or slow motion"
    try:
        from make import sound_setting
    except ImportError as e:
        return [(False, what, str(e))]
    said = [sound_setting(False, False, None, False), sound_setting(False, False, None, True), sound_setting(False, False, 2, False)]
    want = ["sound: none (the video has none)", "sound: none (a burst has none)", "sound: none (slow motion has none)"]
    results = [(said == want, what, f"said: {'; '.join(said)}")]
    from make import brightened
    log = "bird lift 1.7; bird found in 62/62 frames; the dark of its box, median tone 27 -> 48 of 255; 28 s -> clip.mp4"
    said = [brightened(log, 1), brightened(log.replace("48", "38"), .5), brightened("bird lift 2.2", 1)]
    want = ["dark bird: brightened, its dark tones about +1.4 EV (27 -> 48 of 255), blacks held",
            "dark bird: brightened, softer, its dark tones about +0.8 EV (27 -> 38 of 255), blacks held",
            "dark bird: brightened"]
    results.append((said == want, "a brightened bird is reported in stops, from the dark tones measured, never the lift amount",
                    f"said: {' | '.join(said)}"))
    return results


def setup_checks(tmp: Path) -> list:
    src, share = tmp / "src", tmp / "share"
    src.mkdir()
    exe = b"#!/bin/sh\necho made-up tool\n"
    with zipfile.ZipFile(src / "ffmpeg.zip", "w") as z:          # as the ffmpeg build ships: the program alone
        info = zipfile.ZipInfo("ffmpeg")
        info.external_attr = 0o755 << 16
        z.writestr(info, exe)
    with tarfile.open(src / "exiftool.tar.gz", "w:gz") as tf:    # as ExifTool ships: a folder with the script
        ti = tarfile.TarInfo("Image-ExifTool-0/exiftool")
        ti.size, ti.mode = len(exe), 0o755
        tf.addfile(ti, io.BytesIO(exe))

    def line(name: str, f: Path, sha: str = "") -> str:
        return f"{name}\tbin/{name}\tfile://{f}\t{sha or hashlib.sha256(f.read_bytes()).hexdigest()}\t{f.stat().st_size}\n"

    def setup(tools: str, *args: str, dng: Path = tmp / "no-converter") -> tuple[int, dict]:
        (tmp / "tools.txt").write_text("# made up\n" + tools)
        r = subprocess.run(["sh", str(HERE / "setup.sh"), *args], capture_output=True, text=True,
                           env={**os.environ, "BIRD2CLIP_MODELS": str(share), "BIRD2CLIP_TOOLS": str(tmp / "tools.txt"),
                                "BIRD2CLIP_DNG": str(dng)})
        said: dict = {}
        for x in r.stdout.splitlines():
            key, _, rest = x.partition(": ")
            said.setdefault(key, []).append(rest)
        return r.returncode, said

    tools = line("ffmpeg", src / "ffmpeg.zip") + line("exiftool", src / "exiftool.tar.gz")
    _, said = setup(tools)
    plan, ask = " ".join(said.get("install", [])), " ".join(said.get("ask", []))
    results = [("ffmpeg" in plan and "exiftool" in plan and " MB" in plan and len(said.get("ask", [])) == 1
                and "--install" in " ".join(said.get("next", [])) and not share.exists(),
                "the check only reads, and plans what is missing, with sizes and one question", f"install: {plan}"),
               (ask.endswith("?") and "ffmpeg" in ask and "exiftool" in ask and str(share) in ask and " MB" in ask
                and "Allow" not in ask and not any("Adobe" in x for v in said.values() for x in v),
                "the question names the tools and asks, with the size and the folder, and points at no prompt; "
                "a converter not there is not brought up",
                f"ask: {ask}")]
    (src / "converter").write_bytes(exe)                        # stands in for Adobe DNG Converter
    (src / "converter").chmod(0o755)
    _, said = setup(tools, dng=src / "converter")
    results.append(("Adobe DNG Converter" in " ".join(said.get("ready", [])),
                    "Adobe DNG Converter, when there, is named as ready", f"ready: {said.get('ready')}"))
    code, said = setup(tools, "--install")
    ran = subprocess.run([str(share / "bin/ffmpeg")], capture_output=True, text=True).stdout if (share / "bin/ffmpeg").exists() else ""
    results.append((code == 0 and "made-up tool" in ran and (share / "bin/exiftool").exists() and not said.get("install"),
                    "--install puts each tool in place, checked, and then says all is ready", f"exit {code}; ready: {said.get('ready')}"))
    code, said = setup(line("ffprobe", src / "ffmpeg.zip", "0" * 64), "--install")
    results.append((code != 0 and not (share / "bin/ffprobe").exists() and "SHA-256" in " ".join(said.get("error", [])),
                    "a download that does not match its published SHA-256 is not installed", f"exit {code}; error: {said.get('error')}"))
    return results


def uninstall_checks(tmp: Path) -> list:
    home = tmp / "home"
    skill, share = home / ".claude/skills/bird2clip", home / ".local/share/bird2clip"
    keep = [home / "Movies/Bird2Clip/2026-01-01-place/1-snail-kite-landing.mp4", home / "Movies/RedNote/2026-01-01-place-kite/1-landing.mp4", home / ".claude/skills/other/SKILL.md",
            home / ".local/share/other/file", home / ".cache/uv/file"]
    for f in [skill / "VERSION", share / "bin/ffmpeg", share / "uv-cache/file", *keep]:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("made up\n")
    shutil.copytree(HERE, skill / "scripts", ignore=shutil.ignore_patterns("__pycache__"))

    def remove(setup: Path, *args: str) -> tuple[int, dict]:
        r = subprocess.run(["sh", str(setup), "--uninstall", *args], capture_output=True, text=True,
                           env={k: v for k, v in os.environ.items() if not k.startswith("BIRD2CLIP_")} | {"HOME": str(home)})
        said: dict = {}
        for x in r.stdout.splitlines():
            key, _, rest = x.partition(": ")
            said.setdefault(key, []).append(rest)
        return r.returncode, said

    code, said = remove(skill / "scripts/setup.sh")
    results = [(code == 0 and skill.exists() and share.exists() and "clips" in " ".join(said.get("keep", []))
                and len(said.get("ask", [])) == 1 and "--yes" in " ".join(said.get("next", [])),
                "on its own it removes nothing, and says what goes, what stays, and asks", f"remove: {said.get('remove')}")]
    code, said = remove(skill / "scripts/setup.sh", "--yes")
    left = [str(f.relative_to(home)) for f in keep if not f.exists()]
    results.append((code == 0 and not skill.exists() and not share.exists() and not left,
                    "with --yes it removes the installed skill and its tools folder, and nothing beside them",
                    f"removed: {said.get('removed')}; lost: {left or 'nothing else'}"))
    share.mkdir(parents=True)
    code, said = remove(HERE / "setup.sh", "--yes")
    results.append(((HERE / "setup.sh").exists() and not share.exists(),
                    "a developer's checkout is never removed", f"removed: {said.get('removed')}"))
    return results


STUBS = ["python3", "python", "install_name_tool", "xcrun", "cc", "clang", "git", "make"]


def python_checks(tmp: Path) -> list:
    from _tools import SHARE
    what = "scripts run on Bird2Clip's own Python and run none of the developer-tools stubs"
    if not (SHARE / "bin/python").exists():
        return [(None, what, "Bird2Clip's Python is not installed here: sh scripts/setup.sh --install")]
    stubs, log, share = tmp / "stubs", tmp / "called.log", tmp / "share"
    stubs.mkdir()
    for name in STUBS:                                # on a Mac without the developer tools, each pops up their installer
        (stubs / name).write_text(f"#!/bin/sh\necho \"{name} $*\" >> {log}\nexit 1\n")
        (stubs / name).chmod(0o755)
    (share / "bin").mkdir(parents=True)               # its tools folder, but nothing uv has cached or installed before
    (share / "bin/python").symlink_to(SHARE / "bin/python")
    uv = SHARE / "bin/uv" if (SHARE / "bin/uv").exists() else Path(shutil.which("uv") or "uv")
    env = {k: v for k, v in os.environ.items() if k in ("HOME", "TMPDIR")}     # as on a clean Mac: no conda, no venv
    env |= {"BIRD2CLIP_MODELS": str(share), "UV_PYTHON_INSTALL_DIR": str(tmp / "no-pythons"),
            "PATH": os.pathsep.join([str(stubs), str(uv.parent), "/usr/bin", "/bin", "/usr/sbin", "/sbin"])}
    runs = [subprocess.run(["sh", str(HERE / "run.sh"), *s, "--help"], capture_output=True, text=True, env=env)
            for s in (["finish.py"], ["fs.py", "look"])]   # no packages to fetch: no network
    called = log.read_text().splitlines() if log.exists() else []
    return [(all(r.returncode == 0 for r in runs) and not called, what,
             f"exit {[r.returncode for r in runs]}; called: {[c[:40] for c in called] or 'none'}")]


RACE = """# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
import subprocess, sys, time
if sys.argv[1:] != ["quick"]:
    n, bad, t0 = 0, 0, time.time()
    while time.time() - t0 < 6:
        n += 1
        try:
            bad += subprocess.run([sys.executable, "-c", "pass"]).returncode != 0
        except OSError:
            bad += 1
    print(f"{n} {bad}")
"""


def environment_checks(tmp: Path) -> list:
    """uv made a script's environment anew on every run, under a run of it still going (TRIALS.md)."""
    from _tools import SHARE
    what = "a script still running keeps its Python while the same script starts again and again"
    here, share = tmp / "scripts", tmp / "share"
    here.mkdir()
    shutil.copy(HERE / "run.sh", here / "run.sh")
    (here / "race.py").write_text(RACE)
    (share / "bin").mkdir(parents=True)
    if (SHARE / "bin/python").exists():
        (share / "bin/python").symlink_to(SHARE / "bin/python")
    elif sys.platform == "darwin":
        return [(None, what, "Bird2Clip's Python is not installed here: sh scripts/setup.sh --install")]
    env = {**os.environ, "BIRD2CLIP_MODELS": str(share)}
    subprocess.run(["sh", str(here / "run.sh"), "race.py", "quick"], env=env, capture_output=True)   # made once
    long = subprocess.Popen(["sh", str(here / "run.sh"), "race.py"], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True)
    starts = 0
    while long.poll() is None:
        subprocess.run(["sh", str(here / "run.sh"), "race.py", "quick"], env=env, capture_output=True)
        starts += 1
    out = long.stdout.read().strip().splitlines()
    n, bad = (int(x) for x in out[-1].split()) if out and re.fullmatch(r"\d+ \d+", out[-1]) else (0, -1)
    (here / "plain.py").write_text("print('plain')\n")                # no packages, no header: nothing to make for it
    plain = subprocess.run(["sh", str(here / "run.sh"), "plain.py"], env=env, capture_output=True, text=True)
    return [(bad == 0 and n > 0 and starts >= 5 and plain.stdout.strip() == "plain" and not plain.stderr.strip(), what
             + "; one with no packages runs as it is, saying nothing more",
             f"{starts} starts beside it; its steps: {n}, failed: "
             f"{bad if bad >= 0 else (out[-1] if out else 'no output')[:120]}; no packages: {(plain.stdout + plain.stderr).strip()[:80]}")]


def follow_on(tmp: Path, name: str, moves: np.ndarray, boxes: list, *flags: str) -> dict:
    """follow.py on a made-up clip with the bird's boxes given (shares of the frame)."""
    src = tmp / name / "clip.mp4"
    src.parent.mkdir(parents=True)
    make(src, moves)
    bj = tmp / name / "boxes.json"
    bj.write_text(json.dumps({"boxes": boxes, "centres": [[(b[0] + b[2]) / 2, (b[1] + b[3]) / 2] for b in boxes]}))
    code, rep = run("follow.py", str(src), "--boxes", str(bj), "--size", f"{OW}x{OH}", "--render", str(tmp / name / "out.mp4"), *flags)
    if code != 0:
        sys.exit(f"error: follow.py failed on {name}: {rep.get('render')}")
    return rep


def framing_checks(tmp: Path) -> list:
    still = np.zeros((N, 2), int)
    across = [[0.10 + 0.70 * i / (N - 1), 0.40, 0.20 + 0.70 * i / (N - 1), 0.55] for i in range(N)]
    whole, body = (follow_on(tmp, k, still, across, *f) for k, f in (("whole", ()), ("body", ("--body",))))
    one = (body["body"] and int(body["window"].split("x")[0]) < int(whole["window"].split("x")[0])
           and whole["bird_off_centre_max_px"] > 20 and body["bird_off_centre_max_px"] < 8)

    pan = np.stack([np.linspace(0, 50, N), np.zeros(N)], 1).astype(int) + shake() * [1, 0] // 2
    pan[:, 1] = np.clip(shake()[:, 1], -40, 40)
    centre = [[0.45, 0.45, 0.55, 0.55]] * N
    rep = follow_on(tmp, "pan", pan, centre, "--mode", "pan")
    raw = np.hypot(*np.diff(pan.astype(float), 2, axis=0).T)
    xs = [q["x"] for q in json.loads(Path(rep["path"]).read_text())["points"]]
    two = (rep["background_jerk_px"] is not None and rep["background_jerk_px"]["median"] < float(np.median(raw)) / 3
           and max(xs) - min(xs) < 30)                    # the window rides the shake, not the 50 px pan: the pan stays

    perched = [[0.46, 0.50, 0.52, 0.56]] * 40
    spread = [[0.46 - 0.12 * k / 19 + 0.10 * k / 19, 0.50 - 0.15 * k / 19, 0.52 + 0.12 * k / 19 + 0.10 * k / 19, 0.56]
              for k in range(20)]
    off = follow_on(tmp, "takeoff", still, perched + spread)
    three = off["bird_whole_in_frame"] == f"{N}/{N}"

    edge = [[0.0, 0.40, 0.08, 0.50]] * 3 + [[0.40, 0.40, 0.50, 0.50]] * (N - 3)
    cut = follow_on(tmp, "edge", still, edge)
    four = cut["cut_by_photo_edge"] == [0, 1, 2] and cut["bird_whole_in_frame"] == f"{N - 3}/{N}"
    return [(one, "a bird that crosses the photo: --body holds its middle centred, in a smaller frame",
             f"whole: {whole['window']}, up to {whole['bird_off_centre_max_px']} px off; body: {body['window']}, "
             f"up to {body['bird_off_centre_max_px']} px off, {body['body']}"),
            (two, "--mode pan keeps the camera's slow pan and takes out its shake",
             f"background jerk {rep['background_jerk_px']}, the shake's own {float(np.median(raw)):.1f} px; "
             f"the window moved {max(xs) - min(xs)} px against a 50 px pan"),
            (three, "a take-off, a long perched start then spread wings: the whole bird in every frame",
             f"bird whole {off['bird_whole_in_frame']}"),
            (four, "a bird the photo's own edge cuts is not counted whole, and its frames are named",
             f"cut by the photo's edge: {cut['cut_by_photo_edge']}; whole {cut['bird_whole_in_frame']}")]


def check_checks(tmp: Path) -> list:
    sys.path.insert(0, str(HERE))
    import _check as K
    import _progress as G
    SW, SH, OW, OH, n = 4000, 3000, 1920, 1440, 12
    still = [0.45, 0.45, 0.55, 0.55]
    boxes = [[0.0, 0.40, 0.1, 0.5], [0.0, 0.40, 0.1, 0.5]] + [still] * 3 + [[0.5, 0.0, 0.6, 0.1]] + [still] * 4 + [None, None]
    p = K.problems_of(boxes, [1] * n, SW, SH, OW, OH, 30, True)
    names = [f"DSC{100 + i}" for i in range(n)]
    ends = {"start": lambda s: f"--first {names[s['last'] + 1]}", "end": lambda s: f"--last {names[s['first'] - 1]}"}
    said = K.lines_of(p, names, lambda i: f"frame {i + 1}", ends)
    places = [(s["first"], s["last"], s["where"]) for s in p["edge"]] + [(s["first"], s["last"], s["where"]) for s in p["missing"]]
    one = (places == [(0, 1, "start"), (5, 5, "middle"), (10, 11, "end")]
           and any("--first DSC102" in x for x in said) and any("--last DSC109" in x for x in said)
           and not any("frame 6" in x for x in said) and "frame 6" in (K.first_ask(p, names, lambda i: f"frame {i + 1}") or ""))

    slow = [K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, fps, fl)["slow"] for fps, fl in ((10, True), (10, False), (30, True))]
    two = slow == [10, None, None]

    across = [[0.02 + 0.07 * i, 0.3, 0.12 + 0.07 * i, 0.4] for i in range(n)]       # from one side of the photo to the other
    far, near = (K.problems_of(b, [1] * n, SW, SH, OW, OH, 30, True)["room"] for b in (across, [still] * n))
    spread = [still] * 6 + [[0.1, 0.2, 0.9, 0.8]] * 2 + [still] * 4                  # wings opened wider than the frame
    wings = K.problems_of(spread, [1] * n, SW, SH, OW, OH, 30, True)["wide"]
    three = far is not None and far["pinned"] >= 4 and near is None and wings == [6, 7] \
        and K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 30, True)["wide"] == []

    D = np.stack([np.zeros(40), np.linspace(0, 300, 40)], 1)                        # the camera drifts 300 px down
    room = {s: K.drift_room(D, (1920, 1080), 3840, 2160, *s) for s in ((1440, 1920), (1080, 1440))}
    four = len(room[(1440, 1920)]) > 0 and room[(1080, 1440)] == []

    G.TIMES = tmp / "times.json"
    G.learn([dict(key="export", raw=10.0, t0=100.0, t1=130.0), dict(key="export", raw=10.0, t0=200.0, t1=230.0)])
    five = abs(G.tuned("export", 20) - 60) < 0.01 and G.tuned("follow", 20) == 20

    import make as M
    fills = [M.fill_default(fl, fps) for fl, fps in ((True, 10), (True, 30), (False, 5))]
    six = fills == ["off", "on", "on"]
    M.SHARE = K.TOOLS = tmp
    (tmp / "settings.json").write_text(json.dumps({"names": "en+zh"}))
    M.remember({"shape": "9:16", "jpeg": True, "slow": 2})
    seven = K.last_choices()[0] == "--shape 9:16 --jpeg --slow 2" and json.loads((tmp / "settings.json").read_text())["names"] == "en+zh"
    unit = lambda i: f"frame {i + 1}"                                   # noqa: E731
    flight10 = K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 10, True)
    asks = [K.first_ask(q, names, unit) for q in (flight10, p, K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 30, True),
                                                  K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 10, False))]
    eleven = (bool(asks[0]) and "10 frames a second" in asks[0] and "posted as photos" in asks[0] and "the default" in asks[0]
              and bool(asks[1]) and "frame 6" in asks[1] and asks[2] is None and asks[3] is None)
    M.remember({"shape": "9:16", "slow": 2, "fill": "on"})
    twelve = K.last_choices(flight10) == ("--shape 9:16", "--slow 2 --fill on") and K.last_choices(p)[1] == ""
    page, clip = tmp / "session" / "progress.html", tmp / "session" / "3"
    clip.mkdir(parents=True)
    page.write_text("old")
    G.waiting(clip, "zh")
    eight = "等你在对话里回复 Claude" in page.read_text() and json.loads((clip / "progress.json").read_text())["status"] == "waiting"
    dev = tmp / "session" / "4"
    dev.mkdir()
    P = G.Progress(dev, tmp / "4-x.mp4", "zh", True)
    P.plan([("export", "用 RAW 出片（51 张）", 60, (dev / "dev", 51))])
    P.start("export")
    before = json.loads((dev / "progress.json").read_text())["steps"][0].get("extra")
    (dev / "dev").mkdir()
    (dev / "dev" / "0001.jpg").write_bytes(b"")
    P.save()
    after = json.loads((dev / "progress.json").read_text())["steps"][0].get("extra")
    P.finish(True)
    eight = eight and before == G.say("zh", "getting_ready") and after == "1/51"
    from PIL import Image
    fresh = tmp / "fresh" / "1"
    (fresh / "check").mkdir(parents=True)
    Image.new("RGB", (160, 120)).save(fresh / "check" / "sheet.jpg")
    G.waiting(fresh, "zh", quiet=True)
    shell, state = [(fresh.parent / f).read_text() if (fresh.parent / f).exists() else "" for f in ("progress.html", "progress-state.js")]
    live = json.loads(state[state.index("(") + 1:state.rindex(")")]) if state else {}
    thirteen = ("http-equiv" not in shell and "progress-state.js" in shell and "location.reload" in shell
                and [c[0] for c in live.get("cards", [])] == ["c-1"] and 'src="1/check/sheet.jpg"' in live["cards"][0][2]
                and "http-equiv" not in page.read_text())

    import bursts as B                                 # need one's choices, as make.py passes them to bursts.py
    from datetime import datetime, timedelta
    shot = [dict(name=f"{x}.NEF", t=datetime(2026, 1, 1) + timedelta(seconds=i / 10), camera="c") for i, x in enumerate(names)]
    first, last = (re.search(rf"--{e} (\w+)", " ".join(said)).group(1) for e in ("first", "last"))
    kept = B.part(B.runs_of(shot), first, last)
    d = B.describe(kept) if kept else {}
    nine = (d.get("first"), d.get("last"), d.get("frames"), d.get("fps")) == ("DSC102", "DSC109", 8, 10) \
        and B.part(B.runs_of(shot), last, first) is None

    from PIL import Image
    pics, bx = [], []
    for i in range(6):                                 # an 80 px bird in a 4000 px photo, crossing it
        im = np.full((3000, 4000, 3), 120, np.uint8)
        x = 3908 if i == 5 else 1000 + 300 * i      # the last one 12 px from the edge: the photo's edge cuts it
        im[1400:1480, x:x + 80] = 0
        pics.append(tmp / f"photo{i}.jpg")
        Image.fromarray(im).save(pics[-1], quality=92)
        bx.append([x / 4000, 1400 / 3000, (x + 80) / 4000, 1480 / 3000])
    bx[2] = None                                       # the detector missed it
    rgb = np.asarray(Image.open(K.sheet(pics, bx, [str(i + 1) for i in range(6)], tmp / "sheet.jpg")).convert("RGB")).astype(int)
    sh = rgb.mean(2)
    big = int((sh[:585, :780] < 40).sum())             # the bird in the first large picture, in sheet pixels
    k = K.shown_large(bx).index(5) if 5 in K.shown_large(bx) else 0
    part = rgb[k // 2 * 588:k // 2 * 588 + 584, k % 2 * 784:k % 2 * 784 + 780]
    red = int(((part[..., 0] > 180) & (part[..., 1] < 80)).sum())   # its box red, as the photo's edge cuts it
    ten = {0, 2, 5} <= set(K.shown_large(bx)) and len(K.shown_large(bx)) == 4 and red > 100 and big > 80 * 80 * 1.4 and sh.shape[1] == 1568
    return [(one, "a bird cut by the photo's edge, or not found, is found before making, at the start, end or middle",
             f"found: {places}; said: {[x[:60] for x in said]}"),
            (two, "a flight under 15 fps is said to be choppy; a perched burst at that rate is not", f"slow: {slow}"),
            (three, "a bird that goes further than the frame can follow, or spreads its wings wider than it, is found; "
                    "one near the middle is not", f"across: {far}; near the middle: {near}; wings wider in frames {wings}"),
            (four, "a held-steady video whose camera moves past 1440's room is found, and 1080 named",
             f"samples out of room: 1440 {len(room[(1440, 1920)])}, 1080 {len(room[(1080, 1440)])}"),
            (five, "the time a step will take follows this Mac's earlier runs of it",
             f"export estimated 20 s, ran 3x: {G.tuned('export', 20):.0f} s"),
            (six, "a flight under 15 fps leaves skipped frames as shot; others are filled", f"fill: {fills}"),
            (seven, "the choices the user made are offered next time as their last", f"offered: {K.last_choices()}"),
            (eight, "while Claude waits for an answer after a check, the open progress page says to answer in the chat; "
                    "before the first photo is developed, it says what it is doing",
             f"page: {'says so' if eight else page.read_text()[:120]}; developing, before the first photo: {before}, then {after}"),
            (eleven, "a flight under 15 fps, or a bird the photo's edge cuts in the middle of a burst, is asked about first "
                     "and alone: better posted as photos, not made by default", f"asked first: {[bool(x) for x in asks]}"),
            (twelve, "in a flight under 15 fps, slow motion and AI-filled frames are not carried over from last time",
             f"offered, not carried over: {K.last_choices(flight10)}"),
            (thirteen, "the progress page updates in place, never reloading; after a check, the card shows its preview, "
                       "and a check with no page yet makes one", f"cards: {[c[0] for c in live.get('cards', [])]}"),
            (nine, "photos the check offers to leave out at either end are left out, the rest made as a burst",
             f"--first {first} --last {last}: {d or 'refused'}"),
            (ten, "the preview shows the bird large from the full-size photo, where the edge cuts it and where the detector "
                  "missed it among them", f"shown large: frames {K.shown_large(bx)}; an 80 px bird covers {big} px of the sheet; the cut one's box red: {red} px")]


def names_checks(tmp: Path) -> list:
    sys.path.insert(0, str(HERE))
    import names as N
    book = N.Names(N.load())

    def named(given: str, form: str = "en+zh") -> str:
        r = book.look(given)
        return N.show(book.birds[r["bird"]], form) if "bird" in r else f"{r['why']}: {len(r['candidates'])}"

    said = {g: named(g) for g in ["Snail Kite", "snail kite", "Rostrhamus sociabilis", "食螺鸢",
                                  "Everglade Kite / Rostrhamus sociabilis", "Grey Heron", "Black-crowned Night-Heron",
                                  "Annas Hummingbird", "Osprey / Pandion haliaetus haliaetus"]}
    want = {g: "Snail Kite (食螺鸢)" for g in list(said)[:5]} | {
        "Grey Heron": "Gray Heron (苍鹭)", "Black-crowned Night-Heron": "Black-crowned Night Heron (夜鹭)",
        "Annas Hummingbird": "Anna's Hummingbird (安氏蜂鸟)", "Osprey / Pandion haliaetus haliaetus": "Osprey (鹗)"}
    forms = [N.show(book.birds[book.look("Snail Kite")["bird"]], f) for f in N.FORMS]
    slugs = [N.slug(e) for e in ("Snail Kite", "Anna's Hummingbird", "Black-crowned Night Heron", "Rüppell's Vulture")]
    one = (said == want and forms == ["Snail Kite", "Snail Kite (食螺鸢)", "食螺鸢（Snail Kite）"]
           and slugs == ["snail-kite", "annas-hummingbird", "black-crowned-night-heron", "ruppells-vulture"])
    wrong = {g: v for g, v in said.items() if v != want[g]}

    asks = {g: book.look(g) for g in ["Barn Owl / Tyto alba", "Northern Harrier / Circus cyaneus", "Kingfisher",
                                      "Everglade Kite", "白头鹰"]}
    sci = {g: sorted(book.birds[i][0] for i in r.get("candidates", [])) for g, r in asks.items()}
    two = (all("bird" not in r for r in asks.values())
           and sci["Barn Owl / Tyto alba"] == ["Tyto alba", "Tyto furcata", "Tyto javanica"]
           and sci["Northern Harrier / Circus cyaneus"] == ["Circus cyaneus", "Circus hudsonius"]
           and len(sci["Kingfisher"]) > N.MANY and not sci["Everglade Kite"] and not sci["白头鹰"])

    en_mac = ('(\n    "en-US"\n)', '({ InputSourceKind = "Keyboard Layout"; "KeyboardLayout Name" = "U.S."; })')
    zh_langs = ('(\n    "en-US",\n    "zh-Hans-US"\n)', en_mac[1])
    zh_input = (en_mac[0], '({ "Bundle ID" = "com.apple.inputmethod.SCIM"; "Input Mode" = "com.apple.inputmethod.SCIM.ITABC"; })')
    macs = [N.mac_reads_chinese(*m) for m in (en_mac, zh_langs, zh_input)]
    picks = [N.language(None, None, None, macs[0]), N.language(None, None, None, macs[2]),
             N.language(None, None, "zh", macs[0]), N.language("en", None, "zh", macs[1]),
             N.language(None, "en", "zh", macs[1])]
    env = {**os.environ, "BIRD2CLIP_MODELS": str(tmp / "share")}
    cli = [subprocess.run([sys.executable, str(HERE / "names.py"), "Osprey", *extra], capture_output=True, text=True,
                          env=env).stdout for extra in (["--names", "zh+en"], ["--lang", "en"])]
    three = (macs[0] is None and "languages" in macs[1] and "input" in macs[2]
             and [p[0] for p in picks] == ["en", "en+zh", "zh+en", "en", "en"]
             and cli[1].startswith("鹗（Osprey）") and "file name: osprey" in cli[1] and "your last choice" in cli[1])
    return [(one, "a bird is named as eBird names it, whatever spelling or old name it is given by",
             f"wrong: {wrong or 'none'}; forms: {forms}; in file names: {slugs}"),
            (two, "a name since split, or two names of different species, give the candidates; none made up",
             "; ".join(f"{g}: {v or 'none'}" for g, v in sci.items() if len(v) <= N.MANY)),
            (three, "names come in the languages the user reads, and the user's choice is kept",
             f"Macs: {macs}; picks: {[p[0] for p in picks]}; next run: {cli[1].splitlines()[:1]}")]


def packages_of(name: str) -> set[str]:
    """The packages a script's own header asks uv for, by name."""
    head = re.search(r"^# /// script\n(.*?)^# ///$", (HERE / name).read_text(), re.M | re.S)
    deps = re.search(r"dependencies\s*=\s*\[(.*?)\]", re.sub(r"(?m)^#", "", head[1]), re.S) if head else None
    return {re.split(r"[<>=!~\[ ;]", d, maxsplit=1)[0].lower() for d in re.findall(r'"([^"]+)"', deps[1])} if deps else set()


def on_its_python(name: str) -> set[str]:
    """Our scripts this one runs with its own Python (sys.executable), or imports."""
    text = (HERE / name).read_text()
    ran = re.findall(r"sys\.executable,\s*(?:str\()?\w+\s*/\s*\"(\w+\.py)\"", text)
    imported = [m + ".py" for m in re.findall(r"^\s*(?:from|import)\s+(\w+)", text, re.M)]
    return {n for n in ran + imported if n != name and (HERE / n).is_file()}


def packages_checks(tmp: Path) -> list:
    """bursts.py asked for rawpy, and make.py ran it with its own Python, which had none (TRIALS.md)."""
    lacking = []
    for p in sorted(HERE.glob("*.py")):
        if not packages_of(p.name) and "# /// script" not in p.read_text():
            continue                                  # not run by uv itself: on another script's Python, checked from there
        seen, todo = set(), list(on_its_python(p.name))
        while todo:
            t = todo.pop()
            if t not in seen:
                seen.add(t)
                todo += on_its_python(t)
        need = set().union(*(packages_of(t) for t in seen)) if seen else set()
        lacking += [f"{p.name} lacks {x}" for x in sorted(need - packages_of(p.name))]
    return [(not lacking, "a script that another runs with its own Python, or imports, finds every package it asks for there",
             "; ".join(lacking) or f"{len(list(HERE.glob('*.py')))} scripts read")]


def converter_checks(tmp: Path) -> list:
    """Six made-up RAWs a tenth of a second apart, which LibRaw cannot read; no Adobe DNG Converter."""
    raws = tmp / "raws"
    raws.mkdir()
    base = tmp / "base.tif"
    from PIL import Image
    Image.new("RGB", (64, 48), (90, 120, 150)).save(base)
    for i in range(6):
        f = raws / f"DSC10{i}.NEF"
        shutil.copy(base, f)
        subprocess.run(["exiftool", "-q", "-overwrite_original", "-Model=c", "-DateTimeOriginal=2026:01:01 00:00:00",
                        f"-SubSecTimeOriginal={i}00", str(f)], check=True)
    env = {**os.environ, "BIRD2CLIP_DNG": str(tmp / "no-converter")}

    def make(*extra: str) -> tuple[float, str]:
        t0 = time.time()
        r = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), str(raws), "--flying", "-o", str(tmp / "out" / "1.mp4"),
                            "--work", str(tmp / "work" / str(len(extra))), "--no-page", *extra], capture_output=True, text=True, env=env)
        return time.time() - t0, (r.stdout + r.stderr).strip().splitlines()[-1]

    took, said = make()
    _, jpeg = make("--jpeg")
    _, slow = make("--jpeg", "--slow", "2")
    ok = ("c's RAWs need Adobe DNG Converter" in said and "--jpeg" in said and "ModuleNotFoundError" not in said + jpeg
          and "Adobe DNG Converter" not in jpeg and not (tmp / "out" / "1.mp4").exists())
    return [(ok, "a make that would develop RAWs only Adobe DNG Converter reads, without it, stops before it starts and "
                 "says why; with --jpeg it goes on", f"{said[:120]} ({took:.0f} s); --jpeg: {jpeg[:90]}"),
            ("slow motion is not offered" in slow and not (tmp / "out" / "1.mp4").exists(),
             "a make with --slow on a flight under 15 fps stops before it starts", slow[:110])]


GROUPS = [("lock", ["lock.py", "checklock.py"], lock_checks, 3),
          ("setup", ["setup.sh"], setup_checks, 5),
          ("uninstall", ["setup.sh"], uninstall_checks, 3),
          ("own-python", ["run.sh"], python_checks, 1),
          ("environments", ["run.sh"], environment_checks, 1),
          ("finish", ["finish.py"], finish_checks, 2),
          ("report-words", ["make.py"], words_checks, 2),
          ("whole-clip", ["make.py"], clip_checks, 4),
          ("check", ["_check.py", "_progress.py", "make.py", "bursts.py"], check_checks, 13),
          ("framing", ["follow.py"], framing_checks, 4),
          ("names", ["names.py"], names_checks, 3),
          ("packages", sorted(p.name for p in HERE.glob("*.py")), packages_checks, 1),
          ("made-up-raws", ["make.py", "bursts.py"], converter_checks, 2)]


def reach(entries: list[str]) -> set[str]:
    """The repo paths a group's scripts reach: themselves, what they name or import, vendor/."""
    seen, todo, paths = set(), list(entries), {"scripts/selftest.py"}
    while todo:
        name = todo.pop()
        if name in seen or not (HERE / name).is_file():
            continue
        seen.add(name)
        text = (HERE / name).read_text()
        todo += re.findall(r"\b(\w+\.(?:py|sh|txt|tsv))\b", text) + [m + ".py" for m in re.findall(r"^\s*(?:from|import)\s+(_\w+)", text, re.M)]
        if "ffmpeg-skill" in text or "FS /" in text:
            paths.add("vendor/")
    return paths | {f"scripts/{n}" for n in seen}


def measured(name: str) -> set[str] | None:
    f = CACHE / f"reach-{name}.json"
    return set(json.loads(f.read_text())) if f.exists() else None


def fingerprint(name: str, paths: set[str]) -> str:
    """The group, FFmpeg's version and every byte of the files it reaches."""
    h = hashlib.sha256(name.encode())
    h.update(subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.split("\n")[0].encode())
    files = sorted(str(f.relative_to(ROOT)) for p in paths for f in ([ROOT / p] if not p.endswith("/") else
                   (ROOT / p).rglob("*")) if f.is_file() and "__pycache__" not in f.parts)
    for f in files:
        h.update(f.encode() + b"\0" + (ROOT / f).read_bytes())
    return h.hexdigest()


def detector() -> bool:
    return (_tools.SHARE / "yolo11l-seg.pt").exists()


def main() -> None:
    changed = sys.argv[sys.argv.index("--changed") + 1:] if "--changed" in sys.argv else None
    results = []
    for name, entries, checks, n in GROUPS:
        paths = measured(name) or reach(entries)
        if changed is not None and not any(c.startswith(r) for c in changed for r in paths):
            results.append((None, f"{n} {name} check(s)", "nothing they reach changed"))
            continue
        if checks is clip_checks and not detector():
            results.append((None, f"{n} {name} check(s)", "no bird detector here"))
            continue
        passed = CACHE / f"pass-{fingerprint(name, paths)}"
        if changed is not None and passed.exists():
            results.append((True, f"{n} {name} check(s)", f"these files passed at {passed.read_text()}; not run again"))
            continue
        with tempfile.TemporaryDirectory(prefix="bird2clip-selftest-") as tmp:
            group = checks(Path(tmp))
        results += group
        if all(ok for ok, _, _ in group):            # under what it reaches now: a first run has just learned it
            CACHE.mkdir(parents=True, exist_ok=True)
            (CACHE / f"pass-{fingerprint(name, measured(name) or reach(entries))}").write_text(time.strftime("%Y-%m-%d %H:%M"))
    for ok, what, detail in results:
        print(f"{'SKIP' if ok is None else 'PASS' if ok else 'FAIL'}: {what} ({detail})")
    sys.exit(0 if all(ok is not False for ok, _, _ in results) else 1)


if __name__ == "__main__":
    main()
