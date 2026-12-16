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
13. a download that does not match its published SHA-256 is not installed;
75. once all is ready, the first-time message is printed word for word in both languages, the
    converter's line in it only when the converter is there;
76. a download cut off halfway is taken up again where it stopped, and installed whole;
77. RIFE from a release whose files are not the ones tried is not installed.
Uninstall (setup.sh --uninstall), in a made-up home folder:
14. on its own it removes nothing, and says what goes, what stays, and asks;
15. with --yes it removes the installed skill and its tools folder, and nothing beside them, and stops
    its page if one is open;
16. a developer's checkout is never removed.
Update (setup.sh --update), from a made-up release, in a made-up home folder:
65. a newer release is offered with its title and one question; not the same or an older one, one
    the user said no to, one GitHub can't be reached for, nor to a developer's checkout; GitHub is
    asked at most every 12 hours;
66. on a yes the newer release takes the installed one's place whole: nothing of the old is left,
    the tools and the user's settings stay, its open page stops, and the new one says what is new
    from its own changelog; a download that isn't whole, or a clip being made, changes nothing.
Own Python (run.sh), with logging stand-ins for the developer-tools stubs first on the PATH;
skipped where Bird2Clip's Python is not installed, as on CI, and dev/release.sh refuses a skip:
17. scripts run on Bird2Clip's own Python and run none of them.
A step stopped (_tools.py), as the page's Stop stops it:
68. it takes its temporary folders with it (a step without the handler would leave them).
48. a script still running keeps its Python while the same script starts again and again (a check
    while the page makes a clip): its environment is made once, not anew on every run; a script with
    no packages runs as it is, saying nothing more.
Bird names (names.py), on eBird's list and made-up Macs:
18. a bird is named as eBird names it, whatever spelling or old name it is given by, and in file
    names by its English name, plain;
19. a name since split, or two names of different species, give the candidates, never one
    picked; a name not in the list is never made up;
20. names come in the language the user writes in, never from the Mac's settings, without the scientific name,
    and the user's choice is kept.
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
34. the choices the user made are offered next time as their last, never the framing or the source, nor slow motion on a video;
35. slow motion chosen on a burst is offered on the next burst, never taken over from a video.
Packages (every script), read from the scripts:
36. a script that another runs with its own Python, or imports, finds every package it asks for there.
A camera whose RAWs need Adobe DNG Converter (make.py, bursts.py), on made-up RAWs, without it:
37. a make that would develop them stops before it starts and says why; with --jpeg it goes on.
And on the made-up boxes and pages of the check above (make.py, _check.py, _progress.py):
38. a flight under 15 fps, or a bird the photo's edge cuts in the middle of a burst, is asked
    about first and alone: better posted as photos, not made by default;
39. in such a flight, slow motion and AI-filled frames are neither offered nor carried over from
    last time, and a make with --slow stops before it starts (on the made-up RAWs);
40. before the first photo is developed, the progress the page shows says what it is doing, and no
    page of its own is written.
The workbench (bench.py), its server on a made-up session, no browser:
41. it answers only on this Mac, and only its own page or a command holding its token: not another
    site, not another host name, not another Bird2Clip page;
42. a request carries only the choices a clip offers: never a path, a command or an unknown name;
43. a choice made on the page and one made in the chat change the same clip, each marked, and the
    menu Claude reads says both;
44. each choice gives make.py the flag it names, and only the ones that differ from its defaults;
    what a flight under 15 fps rules out is neither offered nor carried over from last time;
45. the page's words in English and Chinese have the same keys and options, and its script parses
    (where Node is installed, as on CI: a page whose script breaks shows nothing);
46. it stops by itself with no page open and nothing to make, and on stop; a wait then says so.
And on the whole made-up clip (skipped without the detector):
47. checked, offered, started from the page: the clip is made, its card plays it, and Claude's
    wait returns the report.
And Claude's part on the page (bench.py), on the made-up session above:
49. the page asks Claude only while it listens, and its question wakes Claude's wait with what to
    look at; its answer to "why" sits under that problem; Claude's notes and suggestions come from
    Claude alone, show where they belong, and a suggestion changes nothing until the user takes it;
74. photos marked on the page are listed for Claude, with how to clear them; a note on one clears its mark;
50. a start or an end chosen on the filmstrip leaves the photos before or after it out, never the
    end before the start, and the problem it answers shows the choice;
51. a bird chosen on the page is one of eBird's, and the clip's file is named for it;
55. Claude sees the photos it is asked about, the bird large, numbered and named as the page and the
    card name them, so it sets a start or an end without searching;
56. what no wait delivered (Claude did not wait again) comes with Claude's next command, and the page
    says Claude is not listening once it has been quiet after being told something.
And on the whole made-up clip (skipped without the detector):
52. a clip stopped halfway leaves nothing half-made and no step running, and can be started again;
53. a point given on the page is checked again there, the user's choices kept, and undone it goes back to where
    Claude put the bird;
54. a version made by hand shows on the page marked unchecked, and only if its name says so.
The page as a photographer reads it (bench.py, bench.html), on made-up clips, no browser:
57. every text on the page is at least 13 px, and at least 4.5:1 against what it sits on;
58. each clip shows which of its four steps it is at, the list in the same words, and what to do now;
59. a click on the bird is taken in any photo and any framing, checked again from there, and given
    to make.py; a check that fails there says so in plain words;
78. a click is taken only on a bird found near it, and the clip is set from that bird's middle; one
    that found no bird holds following back and says so, while held still it sets the frame there;
60. the camera's pan where its shake can't be measured is asked about first, not made by default;
    only the problems the framing chosen bears on show;
61. a page the user closed is opened again by the next check, one still open is not;
62. the page says AI, never Claude, names the model the AI said it is, and says when the AI hasn't
    looked at a version;
63. slow motion chosen last time is offered on a burst, never on a video;
64. the bird clicked in a flock is the one followed (_track.py), though a neighbour is surer, and
    where it is hidden the frame keeps its course rather than jump to another.
The page in Safari's engine (WebKit, as Playwright ships it), on a made-up burst; skipped where it is
not installed, as on CI, and dev/release.sh refuses a skip:
67. it opens with its pass, shows its steps and Make clip, wide and narrow, with no error and nothing
    wider than the window; it plays the clip made; leaving it says it closed.
87. the guide's Chinese lines end between phrases at every width from a phone's to a wide screen: never
    inside a word or a term (机内 JPEG), never before a comma, nothing wider than the window.
The clips' working files (bench.py), in a made-up work folder:
69. when the page's server stops, by itself or asked, make.py's working files go from the clips'
    folders and nothing else: not the page's photos, small files, a link or what it points at, a
    folder not a clip's, a clip's output, a linked folder.
A remake's RAW photos (_developed.py, bursts.py export), on made-up developed photos:
70. a remake with the same noise reduction and brightening, of the same photos or fewer, takes the
    photos developed before, and says how far the bird was lifted then; another setting, a photo not developed or gone, or changed developing
    code develops again, with no photo of the earlier run left for the progress to count.
In-between frames written as a clip (interp.py), on made-up frames with a gap where frames were dropped:
71. the clip holds the same frames, at the same rate and in the same colour, as sequence.py makes.
On the page, a made-up video's clip (with the workbench-clip checks above):
72. a shape changed on the page, or asked for in the chat, is checked again for that shape, the user's choices,
    the bird's place and the marks kept, and what the chat asks meanwhile taken;
73. the AI's suggestion after a version is shown, and taken on the page it sets up the next version.
A burst shot upright (bursts.py), on a made-up picture stored on its side:
79. it is stood up as its EXIF orientation says, for each turn a camera writes, as Pillow shows the same
    picture so tagged, keeping the camera's JPEG tables;
80. a burst all one way is taken; one that turns partway, or is mirrored, stops and says why;
81. the bird found on it stood up is put back where it is on the photo as stored, for each turn.
The camera JPEG on its RAW (_align.py), on a made-up textured picture and that picture moved and
stretched as a camera's lens correction does:
82. the shift is measured and fitted to within a fifth of a pixel across the picture; on a picture with
    nothing to measure, none is fitted and the JPEG stays where it was placed.
The source a burst is made from (bench.py), on a made-up check:
83. the photos are made from the source the check measured for them, the camera's JPEGs or the RAW, and a
    source or noise reduction chosen for earlier photos does not change it; without DNG Converter, JPEGs.
AI frames Claude judges (interp.py, make.py, bench.py), on made-up frames and a made-up check:
84. a made frame named is held, the real frame beside it in its place, and never cut; the rest stay as
    made; a frame that was not made is refused;
85. each made frame is traced through filling and slow motion to the step that made it, so the frames the
    sheet names are held where they were made; a real frame, or a version made with other settings, is
    refused; where it goes, its language and the frames held do not make it another version;
86. what Claude saw AI frames can't make is a problem on the page, made without them by default, the user
    free to try anyway; the frames Claude saw broken go to the next make, and any change of setting drops them.
Each need is checked once, at the cheapest level that proves it.
Writes only to a temporary folder. Exit 0 when none fails.
"""
from __future__ import annotations

import hashlib
import shutil
import signal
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
    said = [brightened(log, 1), brightened(log.replace("48", "38"), .5), brightened("bird lift 2.2", 1),
            brightened(log.replace("27 -> 48", "101 -> 101"), 1)]
    want = ["dark bird: brightened, its dark tones about +1.4 EV (27 -> 48 of 255), blacks held",
            "dark bird: brightened, softer, its dark tones about +0.8 EV (27 -> 38 of 255), blacks held",
            "dark bird: brightened", "dark bird: the bird is not dark, left as it is"]
    results.append((said == want, "a brightened bird is reported in stops, from the dark tones measured, never the lift amount; "
                    "one whose tones did not rise, as not dark",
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
    # 75: the first-time message, from references/first-time.md, once nothing is left to install
    _, plain = setup(tools)
    _, conv = setup(tools, dng=src / "converter")
    doc = (HERE.parent / "references" / "first-time.md").read_text()
    part = lambda name: [x for x in doc.split(f"## {name}\n", 1)[1].split("\n## ")[0].splitlines() if x.strip()]  # noqa: E731
    en, zh, cen = part("en"), part("zh"), part("converter-en")
    said_ok = (plain.get("say-en") == en and plain.get("say-zh") == zh and "say" in " ".join(plain.get("next", []))
               and conv.get("say-en") == en[:-1] + cen + en[-1:] and len(conv.get("say-zh", [])) == len(zh) + 1)
    results.append((said_ok, "once all is ready, the first-time message is printed word for word in both languages, the "
                    "converter's line only when it is there", f"say-en {len(plain.get('say-en', []))} lines of {len(en)}; "
                    f"with the converter {len(conv.get('say-en', []))}"))
    # 76: a download cut off halfway, taken up where it stopped
    import http.server
    import threading
    blob = tmp / "cut" / "ffprobe.zip"
    blob.parent.mkdir()
    with zipfile.ZipFile(blob, "w") as z:
        info = zipfile.ZipInfo("ffprobe")
        info.external_attr = 0o755 << 16
        z.writestr(info, exe + b"exit 0\n" + os.urandom(200_000))     # big enough to cut, stored as it is; never run past exit
    data, starts = blob.read_bytes(), []

    class Cut(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            rng = self.headers.get("Range")
            start = int(rng.split("=")[1].split("-")[0]) if rng else 0
            starts.append(start)
            body = data[start:]
            self.send_response(206 if rng else 200)
            if rng:
                self.send_header("Content-Range", f"bytes {start}-{len(data) - 1}/{len(data)}")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body[:len(body) // 2] if len(starts) == 1 else body)    # the first time, cut halfway
            if len(starts) == 1:
                self.wfile.flush()
                self.connection.shutdown(2)

        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Cut)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    sha = hashlib.sha256(data).hexdigest()
    code, said = setup(f"ffprobe\tbin/ffprobe\thttp://127.0.0.1:{srv.server_port}/ffprobe.zip\t{sha}\t{len(data)}\n", "--install")
    srv.shutdown()
    ran = subprocess.run([str(share / "bin/ffprobe")], capture_output=True, text=True).stdout if (share / "bin/ffprobe").exists() else ""
    results.append((code == 0 and "made-up tool" in ran and len(starts) == 2 and starts[1] == len(data) // 2,
                    "a download cut off halfway is taken up again where it stopped, and installed whole",
                    f"exit {code}; asked from byte {starts}; error: {said.get('error')}"))
    # 77: RIFE as a release carries it, its files not the ones tried
    rel = tmp / "release"
    (rel / "rife-ncnn-vulkan" / "rife-v4.6").mkdir(parents=True)
    for f in ("rife-ncnn-vulkan", "LICENSE", "README.md", "rife-v4.6/flownet.bin", "rife-v4.6/flownet.param"):
        (rel / "rife-ncnn-vulkan" / f).write_bytes(exe)
    subprocess.run(["zip", "-qr", "rife-ncnn-vulkan-20221029-macos-v4.6.zip", "rife-ncnn-vulkan"], cwd=rel)
    dest = tmp / "rife"
    r = subprocess.run(["sh", str(HERE / "install_rife.sh")], capture_output=True, text=True,
                       env={**os.environ, "BIRD2CLIP_RIFE": str(dest), "BIRD2CLIP_RELEASES": f"file://{rel}"})
    results.append((r.returncode != 0 and not dest.exists() and "nothing was installed" in r.stdout,
                    "RIFE from a release whose files are not the ones tried is not installed",
                    f"exit {r.returncode}; {(r.stdout + r.stderr).strip()[-120:]}"))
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
    page = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", str(skill / "scripts/bench.py"), "serve", "x"])
    code, said = remove(skill / "scripts/setup.sh", "--yes")
    left = [str(f.relative_to(home)) for f in keep if not f.exists()]
    time.sleep(0.5)
    stopped = page.poll() is not None
    if not stopped:
        page.kill()
    results.append((code == 0 and not skill.exists() and not share.exists() and not left and stopped,
                    "with --yes it removes the installed skill and its tools folder, and nothing beside them, its open page stopped",
                    f"removed: {said.get('removed')}; lost: {left or 'nothing else'}; the page {'stopped' if stopped else 'still running'}"))
    share.mkdir(parents=True)
    code, said = remove(HERE / "setup.sh", "--yes")
    results.append(((HERE / "setup.sh").exists() and not share.exists(),
                    "a developer's checkout is never removed", f"removed: {said.get('removed')}"))
    return results


def update_checks(tmp: Path) -> list:
    home, rel, tools = tmp / "home", tmp / "release", tmp / "tools.txt"
    skill, share = home / ".claude/skills/bird2clip", home / ".local/share/bird2clip"

    def bundle(d: Path, version: str, changelog: str) -> None:
        shutil.copytree(HERE, d / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
        (d / "SKILL.md").write_text("made up\n")
        (d / "VERSION").write_text(version + "\n")
        (d / "CHANGELOG.md").write_text(changelog)

    bundle(skill, "v0.5.0", "## Unreleased\n")
    (skill / "references").mkdir()
    (skill / "references/gone.md").write_text("in the old version only\n")
    (share / "bin").mkdir(parents=True)
    (share / "bin/ffmpeg").write_text("made up\n")
    (share / "settings.json").write_text('{"names": "en+zh"}')
    tools.write_text("ffmpeg\tbin/ffmpeg\tfile:///nowhere\t0\t1\n")       # in place already: the plan asks nothing
    bundle(tmp / "new/bird2clip", "v0.6.0", "## Unreleased\n\n## v0.6.0 · 2026-01-01\n\nA made-up page\n一个虚构的网页\n\n"
           "### Headline\n- What it holds.\n  它有什么。\n  picture: a.jpg b.jpg\n\n### New\n- Other.\n  其他。\n")
    rel.mkdir()
    with tarfile.open(rel / "bird2clip.tar.gz", "w:gz") as tf:
        tf.add(tmp / "new/bird2clip", arcname="bird2clip")

    def latest(version: str, age_h: float = 0) -> None:        # the release's latest.txt, and how long ago it was read
        (rel / "latest.txt").write_text(f"{version}\nA made-up page\n一个虚构的网页\n")
        if (share / "latest.txt").exists():
            t = time.time() - age_h * 3600
            os.utime(share / "latest.txt", (t, t))

    arm = tmp / "arm"                                  # an Apple Silicon Mac, also where CI runs on another (its plan says stop)
    arm.mkdir()
    (arm / "uname").write_text('#!/bin/sh\n[ "$1" = -m ] && echo arm64 || exec /usr/bin/uname "$@"\n')
    (arm / "uname").chmod(0o755)

    def update(*args: str, setup: Path = skill / "scripts/setup.sh", releases: Path = rel) -> tuple[int, dict]:
        r = subprocess.run(["sh", str(setup), "--update", *args], capture_output=True, text=True,
                           env={k: v for k, v in os.environ.items() if not k.startswith("BIRD2CLIP_")}
                           | {"HOME": str(home), "BIRD2CLIP_RELEASES": f"file://{releases}", "BIRD2CLIP_TOOLS": str(tools),
                              "PATH": f"{arm}:{os.environ['PATH']}"})
        said: dict = {}
        for x in r.stdout.splitlines():
            key, _, rest = x.partition(": ")
            said.setdefault(key, []).append(rest)
        return r.returncode, said

    offered = lambda said: " ".join(said.get("update", []))  # noqa: E731
    latest("v0.6.0")
    _, first = update()
    latest("v0.7.0", age_h=1)
    _, cached = update()
    latest("v0.7.0", age_h=13)
    _, later = update()
    latest("v0.6.0", age_h=13)
    update("--skip", "v0.6.0")
    _, skipped = update()
    (share / "update-skip").unlink()
    seen = []
    for v in ("v0.5.0", "v0.4.1"):
        latest(v, age_h=13)
        seen.append(update()[1])
    latest("v0.6.0", age_h=13)
    _, away = update(releases=tmp / "nowhere")
    (skill / "VERSION").write_text("v0.6.0-rc1\n")
    latest("v0.6.0", age_h=13)
    _, rc = update()
    (skill / "VERSION").write_text("v0.5.0\n")
    _, dev = update(setup=HERE / "setup.sh")
    quiet = [skipped, *seen, away, dev]
    results = [("v0.5.0 -> v0.6.0" in offered(first) and "A made-up page / 一个虚构的网页" in offered(first)
                and len(first.get("ask", [])) == 1 and first["ask"][0].endswith("Your settings and clips stay.")
                and "--update --yes" in first["next"][0] and "--skip v0.6.0" in first["next"][0]
                and "v0.6.0" in offered(cached) and "v0.7.0" in offered(later) and "v0.6.0" in offered(rc)
                and not any(s.get("ask") for s in quiet) and "unknown" in offered(away) and "not an installed" in offered(dev),
                "a newer release is offered with its title and one question; not the same or an older one, one said no "
                "to, one GitHub can't be reached for, nor to a developer's checkout; GitHub asked at most every 12 hours",
                f"offered: {offered(first)}; within 12 h: {offered(cached)}; after: {offered(later)}; "
                f"then: {[offered(s) for s in quiet]}")]

    making = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", str(skill / "scripts/make.py")])
    code_making, while_making = update("--yes")
    making.kill()
    broken = tmp / "broken"
    broken.mkdir()
    (broken / "bird2clip.tar.gz").write_bytes(b"not a bundle")
    code_broken, half = update("--yes", releases=broken)
    unchanged = (skill / "VERSION").read_text() == "v0.5.0\n" and (skill / "references/gone.md").exists()
    page = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", str(skill / "scripts/bench.py"), "serve", "x"])
    code, said = update("--yes")
    time.sleep(0.5)
    stopped = page.poll() is not None
    if not stopped:
        page.kill()
    beside = sorted(p.name for p in skill.parent.iterdir())
    kept = (share / "bin/ffmpeg").exists() and json.loads((share / "settings.json").read_text()) == {"names": "en+zh"}
    results.append((code_making != 0 and code_broken != 0 and unchanged and "being made" in " ".join(while_making.get("error", []))
                    and code == 0 and (skill / "VERSION").read_text() == "v0.6.0\n" and not (skill / "references").exists()
                    and beside == ["bird2clip"] and kept and stopped
                    and said.get("updated") == ["v0.5.0 -> v0.6.0"] and said.get("new") == ["A made-up page"]
                    and said.get("new-zh") == ["一个虚构的网页"] and said.get("more") == ["What it holds."]
                    and said.get("more-zh") == ["它有什么。"] and "what is new" in " ".join(said.get("next", [])),
                    "on a yes the newer release takes the installed one's place whole: nothing of the old left, tools and "
                    "settings kept, its page stopped, what is new said from its changelog; a broken download or a clip "
                    "being made changes nothing",
                    f"while making: {while_making.get('error')}; broken: {half.get('error')}; then exit {code}, "
                    f"{said.get('updated')}, new {said.get('new')}, beside it {beside}, settings kept {kept}, "
                    f"page {'stopped' if stopped else 'still running'}"))
    return results


STEP = """
import sys, tempfile, time, shutil
from pathlib import Path
if sys.argv[2] == "ours":
    sys.path.insert(0, sys.argv[1])
    import _tools  # noqa: F401
with tempfile.TemporaryDirectory(prefix="bird2clip-step-") as a:
    b = tempfile.mkdtemp(prefix="bird2clip-step-")
    try:
        (Path(a) / "frame.npy").write_bytes(b"x" * 1000)
        print(a, b, flush=True)
        time.sleep(60)
    finally:
        shutil.rmtree(b, ignore_errors=True)
"""


def stop_checks(tmp: Path) -> list:
    left = {}
    for how in ("ours", "plain"):
        p = subprocess.Popen([sys.executable, "-c", STEP, str(HERE), how], stdout=subprocess.PIPE, text=True,
                             start_new_session=True, env={**os.environ, "TMPDIR": str(tmp)})
        dirs = p.stdout.readline().split()
        os.killpg(p.pid, signal.SIGTERM)                       # as the page's Stop does
        p.wait(timeout=10)
        left[how] = [Path(d).name for d in dirs if Path(d).exists()]
    return [(len(left["plain"]) == 2 and not left["ours"],
             "a step stopped from the page takes its temporary folders with it",
             f"left behind: {left['ours'] or 'nothing'}; a step without it would leave {len(left['plain'])}")]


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
    M.remember({"shape": "9:16", "denoise": "lighter", "slow": 2, "frame": "body", "jpeg": True})   # framing, source: as older versions kept them
    seven = (K.last_choices()[0] == "--shape 9:16 --denoise lighter --slow 2" and K.last_choices(video=True)[0] == "--shape 9:16 --denoise lighter"
             and json.loads((tmp / "settings.json").read_text())["names"] == "en+zh" and "frame" not in M.KEPT and "jpeg" not in M.KEPT)
    unit = lambda i: f"frame {i + 1}"                                   # noqa: E731
    flight10 = K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 10, True)
    asks = [K.first_ask(q, names, unit) for q in (flight10, p, K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 30, True),
                                                  K.problems_of([still] * n, [1] * n, SW, SH, OW, OH, 10, False))]
    eleven = (bool(asks[0]) and "10 frames a second" in asks[0] and "posted as photos" in asks[0] and "the default" in asks[0]
              and bool(asks[1]) and "frame 6" in asks[1] and asks[2] is None and asks[3] is None)
    M.remember({"shape": "9:16", "slow": 2, "fill": "on"})
    twelve = K.last_choices(flight10) == ("--shape 9:16", "--slow 2 --fill on") and K.last_choices(p)[1] == ""
    dev = tmp / "session" / "4"
    dev.mkdir(parents=True)
    P = G.Progress(dev, tmp / "4-x.mp4", "zh", True)
    P.plan([("export", "用 RAW 出片（51 张）", 60, (dev / "dev", 51))])
    P.start("export")
    before = json.loads((dev / "progress.json").read_text())["steps"][0].get("extra")
    (dev / "dev").mkdir()
    (dev / "dev" / "0001.jpg").write_bytes(b"")
    P.save()
    after = json.loads((dev / "progress.json").read_text())["steps"][0].get("extra")
    P.finish(True)
    eight = before == G.say("zh", "getting_ready") and after == "1/51" and not list(tmp.glob("session/*.html"))
    M.remember({"shape": "9:16", "slow": 2})                     # a burst in slow motion, then a video in it
    M.remember({"shape": "3:4", "slow": 2, "lift": 0.5}, video=True)
    after_video = json.loads((tmp / "settings.json").read_text())["last"]
    M.remember({"shape": "3:4"}, video=True)
    thirteen = after_video == {"--shape": "3:4", "--lift": 0.5, "--slow": 2} \
        and json.loads((tmp / "settings.json").read_text())["last"].get("--slow") == 2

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
            (seven, "the choices the user made are offered next time as their last; never the framing, nor slow motion "
                    "on a video", f"offered: {K.last_choices()}; on a video: {K.last_choices(video=True)}"),
            (eight, "before the first photo is developed, the progress the page shows says what it is doing; no page "
                    "of its own is written", f"developing, before the first photo: {before}, then {after}"),
            (eleven, "a flight under 15 fps, or a bird the photo's edge cuts in the middle of a burst, is asked about first "
                     "and alone: better posted as photos, not made by default", f"asked first: {[bool(x) for x in asks]}"),
            (twelve, "in a flight under 15 fps, slow motion and AI-filled frames are not carried over from last time",
             f"offered, not carried over: {K.last_choices(flight10)}"),
            (thirteen, "slow motion chosen on a burst is offered on the next burst, never taken over from a video, and a "
                       "video does not lose the burst's", f"after a video: {after_video}"),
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

    picks = [N.language(None, None, None), N.language(None, None, "en"), N.language(None, None, "zh"),
             N.language("en", None, "zh"), N.language(None, "en", "zh")]
    spy = tmp / "spy"                                  # stands in for macOS's `defaults`: the Mac's languages are never read
    spy.mkdir()
    (spy / "defaults").write_text(f"#!/bin/sh\ntouch {tmp / 'read-the-mac'}\n")
    (spy / "defaults").chmod(0o755)
    env = {**os.environ, "BIRD2CLIP_MODELS": str(tmp / "share"), "PATH": f"{spy}:{os.environ['PATH']}"}
    cli = [subprocess.run([sys.executable, str(HERE / "names.py"), "Osprey", *extra], capture_output=True, text=True,
                          env=env).stdout for extra in (["--lang", "en"], ["--names", "zh+en"], ["--lang", "en"])]
    three = ([p[0] for p in picks] == ["en", "en", "zh+en", "en", "en"] and not (tmp / "read-the-mac").exists()
             and cli[0].splitlines()[0] == "Osprey" and "you write English" in cli[0]
             and cli[2].splitlines()[0] == "鹗（Osprey）" and "file name: osprey" in cli[2] and "your last choice" in cli[2])
    return [(one, "a bird is named as eBird names it, whatever spelling or old name it is given by",
             f"wrong: {wrong or 'none'}; forms: {forms}; in file names: {slugs}"),
            (two, "a name since split, or two names of different species, give the candidates; none made up",
             "; ".join(f"{g}: {v or 'none'}" for g, v in sci.items() if len(v) <= N.MANY)),
            (three, "names come in the language the user writes in, never from the Mac's settings, without the scientific "
                    "name, and the user's choice is kept", f"picks: {[p[0] for p in picks]}; the Mac read: "
             f"{(tmp / 'read-the-mac').exists()}; English: {cli[0].splitlines()[:1]}; after a choice: {cli[2].splitlines()[:1]}")]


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


def http(port: int, method: str, path: str, body: dict | None = None, **headers) -> tuple[int, dict, str]:
    """One request to a workbench server: status, headers, text."""
    import http.client
    c = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    data = json.dumps(body).encode() if body is not None else None
    hs = {"Host": f"127.0.0.1:{port}", **({"Content-Type": "application/json"} if data else {}),
          **{k.replace("_", "-"): v for k, v in headers.items()}}
    c.request(method, path, body=data, headers=hs)
    r = c.getresponse()
    out = (r.status, {k.lower(): v for k, v in r.getheaders()}, r.read().decode(errors="replace"))
    c.close()
    return out


def made_up_offer(d: Path, **extra) -> dict:
    """A checked burst as make.py --check leaves it, with no photos behind it."""
    from PIL import Image
    (d / "check" / "seq").mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (160, 120), (90, 120, 150)).save(d / "check" / "sheet.jpg")
    names = [f"DSC{100 + i}" for i in range(20)]
    for i in range(20):                                # the photos the check looked at, and the bird in each
        Image.new("RGB", (160, 120), (90, 120, 150)).save(d / "check" / "seq" / f"{i + 1:04d}.jpg")
    (d / "check" / "boxes.json").write_text(json.dumps({"boxes": [[0.4, 0.4, 0.5, 0.5]] * 19 + [[0.9, 0.4, 1.0, 0.5]]}))
    offer = dict(kind="burst", source=str(d / "photos"), first=names[0], last=names[-1], names=names, frames=20, missed=4,
                 fps=30, shot="2026-01-01 08:00", size=[4000, 3000], camera="c", flying=True, slow_flight=False,
                 times=[round(i / 30, 3) for i in range(20)],
                 ask_first=None, sheet=str(d / "check" / "sheet.jpg"),
                 problems=[dict(kind="edge", where="end", at="20", n=1, choices=[dict(id="leave", set={"last": names[-2]}),
                                                                                    dict(id="keep", set={"last": None})])])
    offer.update(extra)
    (d / "check" / "offer.json").write_text(json.dumps(offer))
    return offer


def bench_up(work: Path, env: dict) -> dict:
    r = subprocess.run([sys.executable, str(HERE / "bench.py"), "offer", str(work / "1"), "-o",
                        str(work.parent / "out" / "1-osprey-x.mp4"), "--flying", "--bird-name", "Osprey"], capture_output=True,
                       text=True, env=env)
    if r.returncode:
        sys.exit(f"error: bench.py offer failed: {(r.stdout + r.stderr).strip()[-400:]}")
    return json.loads((work / "bench.json").read_text()) | {"said": r.stdout}


def bench_checks(tmp: Path) -> list:
    sys.path.insert(0, str(HERE))
    import bench as Bn
    import socket
    env = {**os.environ, "BIRD2CLIP_QUIET": "1", "BIRD2CLIP_BENCH_IDLE": "15", "BIRD2CLIP_MODELS": str(tmp / "share")}
    work, other = tmp / "session", tmp / "other"
    made_up_offer(work / "1")
    made_up_offer(other / "1")
    i, j = bench_up(work, env), bench_up(other, env)
    port, token = i["port"], i["token"]
    o = f"http://127.0.0.1:{port}"
    try:
        lan = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        lan.connect(("10.255.255.255", 1))
        ip = lan.getsockname()[0]
        lan.close()
    except OSError:
        ip = None
    try:
        socket.create_connection((ip, port), timeout=2).close() if ip and not ip.startswith("127.") else None
        reach = "answers on " + ip if ip and not ip.startswith("127.") else "no other address here"
    except OSError:
        reach = "not on " + ip
    opened = http(port, "GET", f"/open?t={token}")
    cookie = opened[1].get("set-cookie", "").split(";")[0]
    page = dict(Cookie=cookie, Origin=o)
    other_cookie = http(j["port"], "GET", f"/open?t={j['token']}")[1].get("set-cookie", "").split(";")[0]
    asked = {
        "no cookie": http(port, "GET", "/state")[0],
        "wrong token": http(port, "GET", "/open?t=x" + token[1:])[0],
        "another host name": http(port, "GET", "/state", Cookie=cookie, Host=f"evil.example:{port}")[0],
        "another site's post": http(port, "POST", "/clip/1/start", {}, Cookie=cookie, Origin="https://evil.example")[0],
        "a post with no origin": http(port, "POST", "/clip/1/start", {}, Cookie=cookie)[0],
        "the other page's cookie": http(port, "GET", "/state", Cookie=other_cookie.replace(f"b2c_{j['port']}", f"b2c_{port}"))[0],
        "Claude's words from a page": http(port, "POST", "/clip/1/told", {"text": "x"}, **page)[0],
    }
    one = (all(v == 403 for v in asked.values()) and "HttpOnly" in opened[1].get("set-cookie", "")
           and "SameSite=Strict" in opened[1].get("set-cookie", "") and http(port, "GET", "/state", Cookie=cookie)[0] == 200
           and not reach.startswith("answers") and other_cookie.split("=")[0] != cookie.split("=")[0])
    bad = {
        "a path as a value": http(port, "POST", "/clip/1/set", {"key": "picture", "value": "/etc/passwd"}, **page)[0],
        "the clip's output": http(port, "POST", "/clip/1/set", {"key": "out", "value": "/tmp/x.mp4"}, **page)[0],
        "the source": http(port, "POST", "/clip/1/set", {"key": "source", "value": "/"}, **page)[0],
        "a photo not in the burst": http(port, "POST", "/clip/1/set", {"key": "last", "value": "../../x"}, **page)[0],
        "slow motion 3x": http(port, "POST", "/clip/1/set", {"key": "slow", "value": "3"}, **page)[0],
        "a file by path": http(port, "GET", "/file/1/../../bench.json", Cookie=cookie)[0],
        "a clip not made": http(port, "GET", "/file/1/clip/0", Cookie=cookie)[0],
        "a command": http(port, "POST", "/clip/1/run", {"cmd": "rm"}, **page)[0],
    }
    two = all(v in (400, 404) for v in bad.values()) and "/etc/passwd" not in (work / "1" / "clip.json").read_text()

    a = http(port, "POST", "/clip/1/set", {"key": "shape", "value": "3:4"}, **page)[0]
    r = subprocess.run([sys.executable, str(HERE / "bench.py"), "set", str(work / "1"), "slow=2"], capture_output=True, text=True, env=env)
    clip = json.loads((work / "1" / "clip.json").read_text())
    said = r.stdout
    three = (a == 200 and r.returncode == 0 and clip["chosen"]["shape"] == "3:4" and clip["chosen"]["slow"] == "2"
             and clip["by"].get("shape") == "page" and clip["by"].get("slow") == "chat" and "[shape=3:4 " in said
             and "[slow=2 " in said and "(from the chat)" in said)

    offer = made_up_offer(tmp / "pure" / "1")
    claude = dict(out="/x/1.mp4", motion="flying", bird="", gone=[], set={})
    c = Bn.fresh(offer, claude, {})
    base = Bn.flags_of(c)
    Bn.set_one(c, "p0", "keep", "page")
    kept = Bn.flags_of(c)
    for k, v in (("framing", "body"), ("picture", "jpeg"), ("dark", "softer"), ("saturation", "off"), ("fill", "as-shot"),
                 ("slow", "2"), ("judge", "off"), ("size", "1080"), ("shape", "9:16")):
        Bn.set_one(c, k, v, "page")
    every = Bn.flags_of(c)
    still = Bn.fresh(dict(offer, fps=5, missed=0), dict(claude, motion="perched"), {})
    Bn.set_one(still, "smooth", "as-shot", "page")
    slowf = Bn.fresh(dict(offer, fps=10, slow_flight=True), claude, {"--slow": 2, "--shape": "9:16", "--fill": "on"})
    helptext = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), "--help"], capture_output=True, text=True).stdout
    flags = {x for x in every + Bn.flags_of(still) if x.startswith("--")}
    four = (base == ["--flying", "--first", "DSC100", "--last", "DSC118"] and kept[-1] == "DSC119"
            and every == ["--flying", "--frame", "body", "--shape", "9:16", "--short", "1080", "--first", "DSC100", "--last",
                          "DSC119", "--jpeg", "--fill", "off", "--lift", "0.5", "--saturation", "1", "--slow", "2", "--judge", "off"]
            and Bn.flags_of(still)[0] == "--perched" and "--smooth" in Bn.flags_of(still)
            and all(f in helptext for f in flags)
            and slowf["chosen"].get("slow") == "off" and slowf["chosen"]["shape"] == "9:16" and slowf["by"].get("shape") == "last"
            and "--slow" not in Bn.flags_of(slowf) and "--fill" not in Bn.flags_of(slowf)
            and not Bn.set_one(slowf, "slow", "2", "page") and not Bn.set_one(slowf, "fill", "ai", "page"))

    en, zh = Bn.WORDS["en"], Bn.WORDS["zh"]
    script = tmp / "page.js"
    script.write_text(re.search(r"<script>(.*)</script>", (HERE / "bench.html").read_text(), re.S).group(1))
    node = shutil.which("node")
    parsed = subprocess.run([node, "--check", str(script)], capture_output=True, text=True) if node else None
    five = (set(en) == set(zh) and set(Bn.UI["en"]) == set(Bn.UI["zh"])
            and all(set(Bn.LABELS["en"][k][1]) == set(Bn.LABELS["zh"][k][1]) == set(Bn.SETTINGS[k]) for k in Bn.SETTINGS)
            and all(set(Bn.SHORT["en"][k][1]) == set(Bn.SHORT["zh"][k][1]) for k in Bn.SHORT["en"])
            and (parsed is None or parsed.returncode == 0))

    # 49: asking Claude, and what Claude puts on the page; first, Claude quiet for a minute (no wait, no command)
    for quiet in (work / "bench-claude.at", work / "bench-events.seen"):
        if quiet.exists():
            os.utime(quiet, (time.time() - 60, time.time() - 60))
    ask_away = http(port, "POST", "/clip/1/ask", {"what": "suggest"}, **page)[0]
    pidf = work / "bench-wait.pid"
    waiter = subprocess.Popen([sys.executable, str(HERE / "bench.py"), "wait", str(work)], stdout=subprocess.PIPE, text=True, env=env)
    for _ in range(50):
        if pidf.exists():
            break
        time.sleep(0.1)
    listening = json.loads(http(port, "GET", "/state", Cookie=cookie)[2])["listening"]
    asked49 = http(port, "POST", "/clip/1/ask", {"what": "why", "problem": 0}, **page)[0]
    woke = waiter.communicate(timeout=20)[0]
    cli = lambda *a: subprocess.run([sys.executable, str(HERE / "bench.py"), *a], capture_output=True, text=True, env=env)  # noqa: E731
    from_page = http(port, "POST", "/clip/1/note", {"text": "x"}, **page)[0]
    answered = cli("note", str(work / "1"), "the last photos cut the bird", "--problem", "0").returncode
    # 74: photos marked on the page, read by Claude, and a mark gone once Claude answered on that photo
    marked = [http(port, "POST", "/clip/1/mark", {"frame": k, "on": True}, **page)[0] for k in (2, 5)]
    listed = cli("marks", str(work)).stdout
    noted = cli("note", str(work / "1"), "the bird is behind a branch here", "--frame", "3").returncode
    bad_note = cli("note", str(work / "1"), "x", "--frame", "99").returncode
    bad_sug = cli("suggest", str(work / "1"), "slow=3", "why").returncode
    cli("suggest", str(work / "1"), "dark=softer", "the bird is not very dark")
    st = lambda: [c for c in json.loads(http(port, "GET", "/state", Cookie=cookie)[2])["clips"] if c["id"] == "1"][0]  # noqa: E731
    before = st()
    row = lambda c, k: next(r for g in c["groups"] for r in g["rows"] if r["key"] == k)  # noqa: E731
    unchanged = row(before, "dark")["hint"] and next(o for o in row(before, "dark")["options"] if o["on"])["value"] == "on"
    took = http(port, "POST", "/clip/1/set", {"key": "dark", "value": "softer", "accept": True}, **page)[0]
    after = st()
    marks_after = after.get("marks")
    cleared = cli("marks", str(work), "--clear", "1").returncode
    seventy4 = (marked == [200, 200] and "photos 3" in listed and "6" in listed and "--clear 1" in listed
                and marks_after == [5] and cleared == 0 and st().get("marks") == [])
    nine = (ask_away == 409 and listening == "listening" and asked49 == 200 and "asks why" in woke and "--problem 0" in woke
            and answered == 0 and any(n.get("problem") == 0 for n in after["notes"]) and "why:0" not in after["asking"]
            and from_page == 403 and noted == 0 and bad_note and bad_sug and unchanged and row(before, "dark").get("suggest")
            and took == 200 and row(after, "dark")["mark_kind"] == "suggest" and not row(after, "dark").get("suggest")
            and any(n["frame"] == 3 for n in after["notes"]))
    # 50: the filmstrip's start and end
    set_ = lambda k, v: http(port, "POST", "/clip/1/set", {"key": k, "value": v}, **page)[0]  # noqa: E731
    a50 = [set_("first", "DSC104"), set_("last", "DSC105"), set_("last", "DSC118")]
    c50 = st()
    outs = [k for k, f in enumerate(c50["frames"]) if f["out"]]
    p0 = json.loads((work / "1" / "clip.json").read_text())["chosen"].get("p0")
    a50.append(set_("last", "DSC116"))
    p0b = json.loads((work / "1" / "clip.json").read_text())["chosen"].get("p0")
    fifty = a50[:3] == [200, 400, 200] and outs == [0, 1, 2, 3, 19] and p0 == "leave" and a50[3] == 200 and p0b is None
    # 51: a bird chosen on the page
    found = json.loads(http(port, "GET", "/birds?clip=1&q=snail%20k", Cookie=cookie)[2])
    picked = http(port, "POST", "/clip/1/bird", {"sci": "Rostrhamus sociabilis"}, **page)[0]
    made_up = http(port, "POST", "/clip/1/bird", {"sci": "Avis inventa"}, **page)[0]
    clip51 = json.loads((work / "1" / "clip.json").read_text())
    fifty1 = (found[:1] == [{"sci": "Rostrhamus sociabilis", "label": "Snail Kite"}] and picked == 200 and made_up == 400
              and Path(clip51.get("out_pick", "")).name == "1-snail-kite-x.mp4")

    # 55: what Claude sees, and the names it sets photos by
    from PIL import Image
    seen = cli("look", str(work / "1"), "--photos", "2-5")
    sheet = Path(seen.stdout.split(" (")[0]) if seen.returncode == 0 else None
    beyond = cli("look", str(work / "1"), "--photos", "40").returncode
    said55 = cli("set", str(work / "1"), "slow=off").stdout
    fifty5 = (sheet is not None and sheet.parent == (work / "1").resolve() and Image.open(sheet).width <= 1568 and beyond != 0
              and "first=NAME" in said55 and "DSC100 to DSC119" in said55)

    # 56: told late rather than never; and the page's word for a Claude gone quiet
    http(port, "POST", "/clip/1/bird", {"sci": "Pandion haliaetus"}, **page)        # an event no wait is running for
    late = cli("status", str(work)).stdout
    for quiet in (work / "bench-claude.at", work / "bench-events.seen"):
        if quiet.exists():
            os.utime(quiet, (time.time() - 30, time.time() - 30))
    gone_quiet = json.loads(http(port, "GET", "/state", Cookie=cookie)[2])["listening"]
    again = cli("status", str(work)).stdout
    fifty6 = "not yet told to you" in late and "Pandion haliaetus" in late and "not yet told" not in again and gone_quiet == "away"

    stop = subprocess.run([sys.executable, str(HERE / "bench.py"), "stop", str(other)], capture_output=True, text=True, env=env)
    t0 = time.time()
    while time.time() - t0 < 60 and Bn.info_of(work):
        time.sleep(0.5)
    idle = time.time() - t0
    w = subprocess.run([sys.executable, str(HERE / "bench.py"), "wait", str(work)], capture_output=True, text=True, env=env,
                       timeout=30)
    six = (Bn.info_of(work) is None and Bn.info_of(other) is None and "stopped" in stop.stdout
           and "stopped" in w.stdout and not (work / "bench.json").exists())
    return [(one, "the workbench answers only on this Mac, and only its own page or a command holding its token",
             f"refused: {asked}; LAN: {reach}"),
            (two, "a request carries only the choices a clip offers: never a path, a command or an unknown name", f"{bad}"),
            (three, "a choice made on the page and one made in the chat change the same clip, each marked, and the menu says both",
             f"page 3:4 -> {a}; chat slow=2 -> {r.returncode}; chosen {clip['chosen'].get('shape')}, {clip['chosen'].get('slow')}"),
            (four, "each choice gives make.py the flag it names, only those off its defaults; a flight under 15 fps rules "
                   "out slow motion and AI frames, and they are not carried over", f"{' '.join(every)}"),
            (five, "the page's words in English and Chinese have the same keys and options",
             f"missing in zh: {set(en) - set(zh)}; in en: {set(zh) - set(en)}; script: "
             f"{'no Node here' if parsed is None else 'parses' if parsed.returncode == 0 else parsed.stderr.strip()[-160:]}"),
            (six, "the workbench stops by itself with no page open and nothing to make, and on stop; a wait then says so",
             f"stopped by itself after {idle:.0f} s; wait: {w.stdout.strip()[:60]}"),
            (seventy4, "photos marked on the page are listed for Claude, with how to clear them; a note on one clears its mark",
             f"marked {marked}; listed: {listed.strip()[:80]}; after a note on photo 3: {marks_after}; cleared {cleared}"),
            (nine, "the page asks Claude only while it listens, and wakes its wait; its answer to why sits under that problem; "
                   "Claude's notes and suggestions come from Claude alone, and a suggestion changes nothing until the user takes it",
             f"asked while away {ask_away}, listening {listening}, woke: {woke.strip()[:60]}; a note from the page {from_page}, "
             f"from Claude {noted}, bad {bad_note} {bad_sug}; unchanged {bool(unchanged)}, suggested {bool(row(before, 'dark').get('suggest'))}, "
             f"took {took}, marked {row(after, 'dark')['mark_kind']}, notes {[n['frame'] for n in after['notes']]}"),
            (fifty, "a start or an end chosen on the filmstrip leaves photos out, never the end before the start, and the "
                    "problem it answers shows it", f"set {a50}; left out {outs}; the problem's choice {p0}, then {p0b}"),
            (fifty1, "a bird chosen on the page is one of eBird's, and the clip's file is named for it",
             f"search: {found[:1]}; picked {picked}, a made-up one {made_up}; saved as {Path(clip51.get('out_pick', '')).name}"),
            (fifty6, "what no wait delivered comes with Claude's next command, and the page says Claude is not listening once "
                     "it has gone quiet", f"next command said it: {'not yet told to you' in late}; once only: "
                     f"{'not yet told' not in again}; the page: {gone_quiet}"),
            (fifty5, "Claude sees the photos it is asked about, the bird large, numbered and named as the page and the card name "
                     "them", f"sheet {sheet.name if sheet else seen.stdout.strip()[:80]}; photo 40 of 20: exit {beyond}; card: {said55.strip().splitlines()[-2:] if said55 else None}")]


def tidy_checks(tmp: Path) -> list:
    sys.path.insert(0, str(HERE))
    import bench as Bn
    outside = tmp / "elsewhere"
    outside.mkdir()
    (outside / "photo.jpg").write_text("the user's")
    (outside / "clip.json").write_text("{}")
    (outside / "framed.mp4").write_text("not Bird2Clip's to delete")
    results = []
    for how in ("idle", "stop"):
        work = tmp / how
        env = {**os.environ, "BIRD2CLIP_QUIET": "1", "BIRD2CLIP_BENCH_IDLE": "3" if how == "idle" else "600",
               "BIRD2CLIP_MODELS": str(tmp / "share")}
        made_up_offer(work / "1")
        bench_up(work, env)
        c1 = work / "1"
        for name in Bn.SCRATCH:                               # what make.py leaves, files and folders
            if name in ("burst", "sheet_frames", "cut"):
                (c1 / name / "frames").mkdir(parents=True)
                (c1 / name / "frames" / "0001.png").write_bytes(b"x" * 1000)
            elif name != "g.mp4":
                (c1 / name).write_bytes(b"x" * 1000)
        (c1 / "burst" / "link.jpg").symlink_to(outside / "photo.jpg")     # a link inside: the link goes, not what it points at
        (c1 / "g.mp4").symlink_to(outside / "framed.mp4")                 # a link by a working file's name: left alone
        for small in ("poster.jpg", "frames.json", "make.log"):
            (c1 / small).write_text("kept")
        (work / "2" / "burst").mkdir(parents=True)                        # a folder that is not a clip's
        (work / "2" / "framed.mp4").write_text("kept")
        (work / "3").mkdir()                                              # a clip whose output sits where a working file would
        c3 = json.loads((c1 / "clip.json").read_text())
        c3["versions"] = [dict(out=str(work / "3" / "slow.mp4"))]
        (work / "3" / "clip.json").write_text(json.dumps(c3))
        (work / "3" / "slow.mp4").write_text("the user's clip")
        (work / "4").symlink_to(outside)                                  # a clip folder that is a link
        if how == "idle":
            t0 = time.time()
            while (work / "bench.json").exists() and time.time() - t0 < 30:
                time.sleep(0.5)
        else:
            subprocess.run([sys.executable, str(HERE / "bench.py"), "stop", str(work)], capture_output=True, env=env)
            time.sleep(1)
        gone = sorted(n for n in Bn.SCRATCH if not (c1 / n).exists() and not (c1 / n).is_symlink())
        kept = {
            "check": (c1 / "check" / "offer.json").exists() and any((c1 / "check" / "seq").iterdir()),
            "small files": all((c1 / f).read_text() == "kept" for f in ("poster.jpg", "frames.json", "make.log")),
            "a link by its name": (c1 / "g.mp4").is_symlink() and (outside / "framed.mp4").exists(),
            "what a link pointed at": (outside / "photo.jpg").read_text() == "the user's",
            "a folder not a clip's": (work / "2" / "burst").is_dir() and (work / "2" / "framed.mp4").exists(),
            "a clip's output": (work / "3" / "slow.mp4").read_text() == "the user's clip",
            "a linked clip folder": (outside / "framed.mp4").exists() and (outside / "clip.json").exists(),
        }
        results.append((gone == sorted(n for n in Bn.SCRATCH if n != "g.mp4") and all(kept.values()), how,
                        f"deleted {len(gone)} of make.py's {len(Bn.SCRATCH) - 1} working files; kept: "
                        f"{[k for k, v in kept.items() if v]}; lost: {[k for k, v in kept.items() if not v] or 'nothing'}"))
    return [(all(ok for ok, _, _ in results),
             "when the page's server stops, by itself or asked, make.py's working files go from the clips' folders and "
             "nothing else: not the page's photos, small files, a link or what it points at, a folder not a clip's, a "
             "clip's output, a linked folder",
             "; ".join(f"{how}: {d}" for _, how, d in results))]


def made_up_video(d: Path, **extra) -> dict:
    """A checked video as make.py --check leaves it, with no video behind it: several birds, followed by default."""
    from PIL import Image
    (d / "check" / "seq").mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (160, 90), (90, 120, 150)).save(d / "check" / "sheet.jpg")
    for i in range(8):
        Image.new("RGB", (160, 90), (90, 120, 150)).save(d / "check" / "seq" / f"{i + 1:04d}.jpg")
    (d / "check" / "boxes.json").write_text(json.dumps({"boxes": [[0.4, 0.4, 0.5, 0.5]] * 8}))
    offer = dict(kind="video", source=str(d / "v.mov"), seconds=8.0, fps=30.0, size=[3840, 2160], audio=True, shot="2026-01-01",
                 flying=None, t0=None, t1=None, ref_time=0.0, bird=None, times=[0.5 + i for i in range(8)], point_pic=None,
                 slow_flight=False, ask_first=None, sheet=str(d / "check" / "sheet.jpg"), problems=[
                     dict(kind="room", pinned=5, of=8, tips=0, tips_of=8, smaller="1200x900", enlarged=1, body=True,
                          choices=[dict(id="body", set={"framing": "body"}), dict(id="whole", set={"framing": "follow"})]),
                     dict(kind="several", n=6, of=8, choices=[dict(id="pan", set={"framing": "pan"}),
                                                               dict(id="follow", set={"framing": "follow"})])])
    offer.update(extra)
    (d / "check" / "offer.json").write_text(json.dumps(offer))
    return offer


def contrast(a: str, b: str) -> float:
    """WCAG's contrast ratio of two #rrggbb colours."""
    def lum(c):
        v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def page_checks(tmp: Path) -> list:
    """The page as a photographer reads it: big enough, clear enough, where each clip is, and what it says the AI
    can and can't hear; on made-up clips, the server running, no browser."""
    sys.path.insert(0, str(HERE))
    import bench as Bn
    css = re.search(r"<style>(.*)</style>", (HERE / "bench.html").read_text(), re.S).group(1)
    var = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", css))
    full = lambda v: var.get(v[6:-1], v) if v.startswith("var(") else v      # noqa: E731
    small = [(sel.strip()[:40], float(px)) for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", css)
             for px in re.findall(r"font-size:\s*([\d.]+)px", body) if float(px) < 13]
    worst_bg = "#2c2c2c"                                # the lightest panel text sits on, where a rule gives none
    faint = []
    for sel, body in re.findall(r"([^{}]+)\{([^}]*)\}", css):
        col = re.search(r"(?<![-\w])color:\s*(var\(--[\w-]+\)|#[0-9a-fA-F]{6})", body)
        if not col or "::" in sel:
            continue
        bg = re.search(r"background(?:-color)?:\s*(var\(--[\w-]+\)|#[0-9a-fA-F]{6})", body)
        fg, back = full(col.group(1)), full(bg.group(1)) if bg else worst_bg
        if fg.startswith("#") and back.startswith("#") and contrast(fg, back) < 4.5:
            faint.append(f"{sel.strip()[:40]} {fg} on {back}: {contrast(fg, back):.1f}")
    fifty7 = not small and not faint

    env = {**os.environ, "BIRD2CLIP_QUIET": "1", "BIRD2CLIP_BENCH_IDLE": "60", "BIRD2CLIP_MODELS": str(tmp / "share")}
    work = tmp / "session"
    made_up_offer(work / "1")
    made_up_video(work / "2")
    (work / "2" / "check" / "pan.json").write_text(json.dumps({"ok": False}))       # its shake can't be measured
    cli = lambda *a: subprocess.run([sys.executable, str(HERE / "bench.py"), *a], capture_output=True, text=True, env=env)  # noqa: E731
    o1 = cli("offer", str(work / "1"), "-o", str(tmp / "out" / "1-osprey-x.mp4"), "--flying", "--bird-name", "Osprey", "--lang", "zh",
             "--ai", "Claude Opus 5.5")
    o2 = cli("offer", str(work / "2"), "-o", str(tmp / "out" / "2-sanderling-x.mp4"), "--flying", "--bird-name", "Sanderling")
    i = json.loads((work / "bench.json").read_text())
    port = i["port"]
    cookie = http(port, "GET", f"/open?t={i['token']}")[1].get("set-cookie", "").split(";")[0]
    page = dict(Cookie=cookie, Origin=f"http://127.0.0.1:{port}")
    state = lambda: json.loads(http(port, "GET", "/state", Cookie=cookie)[2])           # noqa: E731
    clip = lambda k: next(c for c in state()["clips"] if c["id"] == k)                    # noqa: E731
    U = Bn.UI["zh"]
    # 58: where each clip is, of its four steps, the list in the same words, what to do now
    c1 = clip("1")
    set_up = (c1["stage"], c1["state"], c1["now"])
    started = http(port, "POST", "/clip/1/start", {}, **page)[0]       # its photos aren't there: it stops
    t0 = time.time()
    while time.time() - t0 < 60 and clip("1")["status"] in ("queued", "making"):
        time.sleep(0.5)
    c1 = clip("1")
    fifty8 = (o1.returncode == 0 and set_up == (1, U["st_set"], U["now_set"]) and started == 200
              and (c1["stage"], c1["state"], c1["bad"]) == (2, U["st_stopped"], True) and c1["now"] == U["now_stopped"]
              and all(c["state"] in (U["st_check"], U["st_set"], U["st_done"], U["st_stopped"], U["st_skipped"])
                      or c["state"].startswith(U["st_make"]) for c in state()["clips"]))
    # 59: a click on the bird, in any photo and any framing; the click goes to make.py, and back on the page
    http(port, "POST", "/clip/1/again", {}, **page)
    pointable = []
    for fr in ("follow", "pan", "still"):
        http(port, "POST", "/clip/1/set", {"key": "framing", "value": fr}, **page)
        pointable.append(clip("1")["can_point"])
    pointed = http(port, "POST", "/clip/1/point", {"frame": 3, "x": 2000, "y": 1500}, **page)[0]
    outside = http(port, "POST", "/clip/1/point", {"frame": 3, "x": 9000, "y": 1500}, **page)[0]
    t0 = time.time()
    while time.time() - t0 < 120 and clip("1")["status"] == "rechecking":
        time.sleep(0.5)
    failed = clip("1")
    probe = Bn.fresh(dict(json.loads((work / "1" / "check" / "offer.json").read_text()),
                          point=dict(x=0.5, y=0.5, at="DSC103", k=3)), dict(out="/x/1.mp4", motion="flying", gone=[], set={}), {})
    vprobe = Bn.fresh(dict(json.loads((work / "2" / "check" / "offer.json").read_text()), point=dict(x=0.25, y=0.5, at=3.5, k=3)),
                      dict(out="/x/2.mp4", motion="flying", gone=[], set={}), {})
    helptext = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), "--help"], capture_output=True, text=True).stdout
    fifty9 = (pointable == [True] * 3 and pointed == 200 and outside == 400 and failed["status"] == "offered" and failed["now"] == U["now_recheck_failed"]
              and Bn.flags_of(probe)[-4:] == ["--point", "0.5000,0.5000", "--point-at", "DSC103"]
              and Bn.flags_of(vprobe)[-4:] == ["--point", "0.2500,0.5000", "--point-at", "3.5"]
              and "--point-at" in helptext and "--point " in helptext)
    # 78: a click is taken only on a bird found near it; one that found none holds following back, and says so
    import _track as Tk
    one = [{"box": [0.70, 0.40, 0.80, 0.50], "conf": 0.9, "class": "bird", "i": 0, "centre": [0.75, 0.45]}]
    reach = (Tk.clicked(one, 0.2, 0.45) is None and Tk.clicked(one, 0.84, 0.45) is not None
             and Tk.choose([one, one], (0.2, 0.45, 0))[0]["box"] == one[0]["box"])     # as found, not taken for the click
    base = json.loads((work / "1" / "check" / "offer.json").read_text())
    who = dict(out="/x/1.mp4", motion="flying", gone=[], set={})
    offered = lambda pt, w: dict(Bn.fresh(dict(base, point=pt), w, {}), status="offered")  # noqa: E731
    missed = offered(dict(x=0.2, y=0.45, at="DSC103", k=3, hit=False), who)
    still = offered(dict(x=0.2, y=0.45, at="DSC103", k=3, hit=False), dict(who, motion="perched"))
    hit = offered(dict(x=0.72, y=0.41, at="DSC103", k=3, hit=True, cx=0.75, cy=0.45), who)
    missed_issue = [p["kind"] for p in missed["problems"] if Bn.relevant(p, missed)]
    seventy8 = (reach and missed["chosen"]["framing"] == "follow" and Bn.blocked(missed) and "pick_missed" in missed_issue
                and still["chosen"]["framing"] == "still" and not Bn.blocked(still)
                and Bn.flags_of(still)[-4:] == ["--point", "0.2000,0.4500", "--point-at", "DSC103"]
                and Bn.flags_of(hit)[-4:] == ["--point", "0.7500,0.4500", "--point-at", "DSC103"] and not Bn.blocked(hit))
    # 60: the camera's pan chosen where its shake can't be measured: asked first, not made by default; only the
    # problems the framing bears on
    c2 = clip("2")
    asked = c2.get("ask") or {}
    kinds = [p["title"] for p in c2["issues"]]
    skipped = http(port, "POST", "/clip/2/start", {}, **page)[0]
    st_skip = clip("2")["status"]
    http(port, "POST", "/clip/2/again", {}, **page)
    http(port, "POST", "/clip/2/set", {"key": "shake", "value": "make"}, **page)
    label = clip("2")["make_label"]
    http(port, "POST", "/clip/2/set", {"key": "framing", "value": "follow"}, **page)
    followed = [p["title"] for p in clip("2")["issues"]]
    zh = Bn.ISSUE["zh"]
    sixty = (o2.returncode == 0 and asked.get("title") == Bn.w("zh", "shake") and [x["value"] for x in asked["choices"] if x["on"]] == ["skip"]
             and c2["make_label"] == U["skip_make"] and skipped == 200 and st_skip == "skipped"
             and label == U["make"] and kinds == [zh["several"]] and followed == [zh["room"], zh["several"]]
             and "Camera's pan" in cli("set", str(work / "2"), "framing=pan").stdout)
    # 61: a page closed is opened again by the next check; one still open is not
    seen0 = json.loads(http(port, "GET", "/page", X_Bird2Clip_Token=i["token"])[2])
    bye = http(port, "POST", "/bye", {}, **page)[0]
    closed = json.loads(http(port, "GET", "/page", X_Bird2Clip_Token=i["token"])[2])
    http(port, "GET", "/state", Cookie=cookie)                           # reloaded: asks again
    back = json.loads(http(port, "GET", "/page", X_Bird2Clip_Token=i["token"])[2])
    sixty1 = (not seen0["closed"] and bye == 200 and closed["closed"] and not back["closed"]
              and http(port, "GET", "/page", Cookie=cookie)[0] == 404)
    # 62: the page says "AI", names the model, and says when the AI hasn't looked at a version
    words = [v for d in (Bn.UI, Bn.WORDS) for lang in d for v in d[lang].values()] + \
            [t for d in (Bn.SHORT, Bn.LABELS) for lang in d for t, opts in d[lang].values() for t in [t, *opts.values()]] + \
            [v for lang in Bn.ISSUE for v in Bn.ISSUE[lang].values()]
    named = state().get("ai")
    c = json.loads((work / "1" / "clip.json").read_text())
    view = Bn.clip_view(dict(c, versions=[dict(out="/x/1.mp4", chosen=c["chosen"])], notes=[]), "zh", None, [], work)
    told = Bn.clip_view(dict(c, versions=[dict(out="/x/1.mp4", chosen=c["chosen"])],
                             notes=[dict(text="x", general=True, version=0)]), "zh", None, [], work)
    sixty2 = (not [x for x in words if "Claude" in x] and named == "Claude Opus 5.5" and not view["versions"][0]["seen"]
              and told["versions"][0]["seen"])
    # 63: slow motion carries over between bursts only
    last = {"--slow": 2}
    sixty3 = (Bn.fresh(json.loads((work / "1" / "check" / "offer.json").read_text()), dict(out="/x", motion="flying", gone=[], set={}),
                       last)["chosen"]["slow"] == "2"
              and Bn.fresh(json.loads((work / "2" / "check" / "offer.json").read_text()), dict(out="/x", motion="flying", gone=[], set={}),
                           last)["chosen"]["slow"] == "off")
    cli("stop", str(work))
    # 64: the bird clicked in a flock is the one followed, though a neighbour is surer
    import _track as Dt
    bird = lambda x, conf: {"box": [x, 0.4, x + 0.1, 0.5], "conf": conf, "class": "bird", "i": 0, "centre": [x + 0.05, 0.45]}  # noqa: E731
    flock = [[bird(0.20 + 0.01 * k, 0.6), bird(0.32 + 0.01 * k, 0.95)] for k in range(10)]
    held = [round(r["box"][0], 2) for r in Dt.choose(flock, (0.25, 0.45, 5))]
    free = [round(r["box"][0], 2) for r in Dt.choose(flock, None)]
    gone = Dt.choose([[bird(0.2, 0.6)], [bird(0.8, 0.9)], [bird(0.22, 0.6)]], (0.25, 0.45, 0))
    sixty4 = (held == [round(0.20 + 0.01 * k, 2) for k in range(10)] and free[0] == 0.32
              and gone[1] is None and gone[2]["box"][0] == 0.22)
    return [(fifty7, "every text on the page is at least 13 px, and at least 4.5:1 against what it sits on",
             f"smaller: {small}; fainter: {faint[:4]}"),
            (fifty8, "each clip shows which of its four steps it is at, in the list's words too, and what to do now; one that "
                     "stopped says so", f"set up: {set_up}; after a start with no photos: {c1['stage']} {c1['state']} {c1['now']}"),
            (fifty9, "a click on the bird is taken in any photo and any framing, checked again from there, and given to make.py; "
                     "a check that fails there says so in plain words", f"click {pointed}, outside the photo {outside}; after: "
                     f"{failed['now']}; flags {Bn.flags_of(probe)[-4:]} {Bn.flags_of(vprobe)[-4:]}"),
            (seventy8, "a click is taken only on a bird found near it, and the clip is set from that bird's middle; one that "
                       "found no bird holds following back and says so, while held still it sets the frame where clicked",
             f"reach {reach}; missed, followed: blocked {Bn.blocked(missed)}, {missed_issue}; held still: blocked "
             f"{Bn.blocked(still)}, {Bn.flags_of(still)[-3]}; found: {Bn.flags_of(hit)[-3]}"),
            (sixty, "the camera's pan where its shake can't be measured is asked about first, not made by default; only the "
                    "problems the framing chosen bears on show", f"asked: {asked.get('title')}; start: {skipped} -> {st_skip}; "
                    f"then {label}; shown with the pan: {kinds}, followed: {followed}"),
            (sixty1, "a page the user closed is opened again by the next check, one still open is not",
             f"before {seen0}, after closing {closed}, asked again {back}"),
            (sixty2, "the page says AI, never Claude, names the model the AI said it is, and says so when the AI hasn't "
                     "looked at a version", f"Claude in {len([x for x in words if 'Claude' in x])} words; model {named}"),
            (sixty3, "slow motion chosen last time is offered on a burst, never on a video", "burst/video"),
            (sixty4, "the bird clicked in a flock is the one followed, though a neighbour is surer, and where it is hidden "
                     "the frame keeps its course rather than jump to another", f"held {held[:4]}…, unclicked {free[:2]}…")]


def bench_clip_checks(tmp: Path) -> list:
    """The whole loop on one made-up second of video: check, offer, Start on the page, wait."""
    src = tmp / "src" / "src.mp4"
    src.parent.mkdir()
    make(src, shake()[:FPS], 1600, 1200)
    work = tmp / "session"
    env = {**os.environ, "BIRD2CLIP_QUIET": "1"}
    ck = subprocess.run(["uv", "run", "-q", str(HERE / "make.py"), str(src), "--perched", "--bird", "800,600", "--check",
                         "--work", str(work / "1")], capture_output=True, text=True, env=env)
    out = tmp / "out" / "1-x.mp4"
    of = subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "offer", str(work / "1"), "-o", str(out), "--perched",
                         "dark=off", "shape=4:3", "size=1080"], capture_output=True, text=True, env=env)
    i = json.loads((work / "bench.json").read_text()) if (work / "bench.json").exists() else {}
    if not i:
        return [(False, "checked, offered and started from the page, the clip is made and Claude's wait returns its report",
                 f"no server: {(ck.stdout + ck.stderr + of.stdout + of.stderr).strip()[-300:]}")]
    port = i["port"]
    cookie = http(port, "GET", f"/open?t={i['token']}")[1].get("set-cookie", "").split(";")[0]
    t0 = time.time()                    # the shape asked for in the offer is checked again first (72), the bird kept
    while time.time() - t0 < 120 and json.loads(http(port, "GET", "/state", Cookie=cookie)[2])["clips"][0]["status"] != "offered":
        time.sleep(1)
    rechecked = json.loads((work / "1" / "check" / "offer.json").read_text())
    started = http(port, "POST", "/clip/1/start", {}, Cookie=cookie, Origin=f"http://127.0.0.1:{port}")[0]
    w = subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "wait", str(work)], capture_output=True, text=True, env=env,
                       timeout=600)
    state = http(port, "GET", "/state", Cookie=cookie)[2]
    video = http(port, "GET", "/file/1/clip/0", Cookie=cookie, Range="bytes=0-99")
    page, thumb = http(port, "GET", "/", Cookie=cookie), http(port, "GET", "/file/1/frame/0/t", Cookie=cookie)
    clip = (json.loads(state).get("clips") or [{}])[0] if state.startswith("{") else {}
    pg = dict(Cookie=cookie, Origin=f"http://127.0.0.1:{port}")
    # 73: the AI's suggestion after a version, taken on the page: the next version is set up with it
    suggested = subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "suggest", str(work / "1"), "saturation=off",
                                "the colour is strong enough as shot"], capture_output=True, text=True, env=env).returncode
    rows = [r for g in json.loads(http(port, "GET", "/state", Cookie=cookie)[2])["clips"][0].get("groups", []) for r in g["rows"]]
    shown = next((r.get("suggest") for r in rows if r["key"] == "saturation"), None)
    taken = http(port, "POST", "/clip/1/set", {"key": "saturation", "value": "off", "accept": True}, **pg)[0]
    st3 = json.loads((work / "1" / "clip.json").read_text())
    seventy3 = (suggested == 0 and bool(shown) and taken == 200 and st3["status"] == "offered" and st3["chosen"].get("saturation") == "off"
                and st3["by"].get("saturation") == "suggest")
    # 52: stopped halfway
    http(port, "POST", "/clip/1/again", {}, **pg)
    restarted = http(port, "POST", "/clip/1/start", {}, **pg)[0]
    time.sleep(3)
    cancelled = http(port, "POST", "/clip/1/cancel", {}, **pg)[0]
    time.sleep(2)
    running = subprocess.run(["pgrep", "-f", str(work / "1")], capture_output=True, text=True).stdout.split()
    left = sorted(p.name for p in out.parent.iterdir())
    st = json.loads((work / "1" / "clip.json").read_text())
    fifty2 = (restarted == 200 and cancelled == 200 and not running and left == [out.name] and st["status"] == "offered"
              and len(st["versions"]) == 1)
    # 53: a point given on the page, checked again there
    pointed = http(port, "POST", "/clip/1/point", {"frame": 0, "x": 700, "y": 500}, **pg)[0]
    t0 = time.time()
    while time.time() - t0 < 120 and json.loads((work / "1" / "clip.json").read_text())["status"] != "offered":
        http(port, "GET", "/state", Cookie=cookie)
        time.sleep(1)
    http(port, "GET", "/state", Cookie=cookie)
    st = json.loads((work / "1" / "clip.json").read_text())
    offer = json.loads((work / "1" / "check" / "offer.json").read_text())
    fifty3 = (pointed == 200 and st["status"] == "offered" and offer.get("bird") == "700,500" and st["chosen"].get("size") == "1080"
              and st["chosen"].get("dark") == "off")
    # 53, undone: the pick taken back, checked again from where Claude put the bird
    undone = http(port, "POST", "/clip/1/unpoint", {}, **pg)[0]
    t0 = time.time()
    while time.time() - t0 < 120 and json.loads((work / "1" / "clip.json").read_text())["status"] != "offered":
        http(port, "GET", "/state", Cookie=cookie)
        time.sleep(1)
    http(port, "GET", "/state", Cookie=cookie)
    back = json.loads((work / "1" / "check" / "offer.json").read_text())
    fifty3 = fifty3 and undone == 200 and not back.get("point") and back.get("bird") == "800,600"
    # 72: a shape changed on the page, checked again for it; a photo marked stays marked
    marked = http(port, "POST", "/clip/1/mark", {"frame": 2, "on": True}, **pg)[0]
    shaped = http(port, "POST", "/clip/1/set", {"key": "shape", "value": "9:16"}, **pg)[0]
    during = json.loads((work / "1" / "clip.json").read_text())["status"]
    chatted = subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "set", str(work / "1"), "slow=2"],   # asked meanwhile
                             capture_output=True, text=True, env=env).returncode
    t0 = time.time()
    while time.time() - t0 < 120 and json.loads((work / "1" / "clip.json").read_text())["status"] != "offered":
        http(port, "GET", "/state", Cookie=cookie)
        time.sleep(1)
    http(port, "GET", "/state", Cookie=cookie)
    st2 = json.loads((work / "1" / "clip.json").read_text())
    offer2 = json.loads((work / "1" / "check" / "offer.json").read_text())
    seventy2 = (shaped == 200 and during == "rechecking" and st2["status"] == "offered" and offer2.get("checked_shape") == "9:16"
                and st2["chosen"].get("shape") == "9:16" and st2["chosen"].get("dark") == "off"
                and rechecked.get("checked_shape") == "4:3" and rechecked.get("bird") == "800,600"
                and offer2.get("bird") == "800,600" and marked == 200 and st2.get("marks") == [2]
                and chatted == 0 and st2["chosen"].get("slow") == "2")
    # 54: a version made by hand
    hand = out.with_name("1-x-unchecked.mp4")
    shutil.copy(out, hand)
    shutil.copy(out, out.with_name("1-x-by-hand.mp4"))
    refused = subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "adopt", str(work / "1"), str(out.with_name("1-x-by-hand.mp4")),
                              "made by hand"], capture_output=True, text=True, env=env).returncode
    adopted = subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "adopt", str(work / "1"), str(hand), "made by hand"],
                             capture_output=True, text=True, env=env).returncode
    vers = [c for c in json.loads(http(port, "GET", "/state", Cookie=cookie)[2])["clips"] if c["id"] == "1"][0]["versions"]
    fifty4 = refused == 1 and adopted == 0 and len(vers) == 2 and vers[1]["unchecked"] and not vers[0]["unchecked"]
    subprocess.run(["uv", "run", "-q", str(HERE / "bench.py"), "stop", str(work)], capture_output=True, env=env)
    ok = (started == 200 and out.exists() and "Clip 1 done (started on the page" in w.stdout and "Done: " in w.stdout
          and "Settings:" in w.stdout and "/file/1/clip/0" in state and video[0] == 206 and len(video[2].encode("latin-1", "replace")) > 0
          and video[1].get("content-range", "").startswith("bytes 0-99/")
          and page[0] == 200 and "/state" in page[2] and thumb[0] == 200 and thumb[1].get("content-type") == "image/jpeg"
          and len(clip.get("crops") or []) == len(clip.get("frames") or [None]) and clip["versions"][0]["kinds"])
    return [(ok, "checked, offered and started from the page, the clip is made, its card plays it, and Claude's wait returns "
                 "the report", f"start {started}; wait: {(w.stdout.strip().splitlines() or [''])[0][:80]}; video range {video[0]}; "
                 f"page {page[0]}, a frame {thumb[0]}, {len(clip.get('crops') or [])} frames drawn"),
            (fifty2, "a clip stopped halfway leaves nothing half-made and no step running, and can be started again",
             f"start {restarted}, stop {cancelled}; still running: {len(running)}; in its folder: {left}"),
            (fifty3, "a point given on the page is checked again there, the user's choices kept, and undone it goes back to "
                     "where Claude put the bird",
             f"point {pointed}; the check's point {offer.get('bird')}; size {st['chosen'].get('size')}, dark bird {st['chosen'].get('dark')}; "
             f"undone {undone}: point {back.get('point')}, Claude's bird {back.get('bird')}"),
            (seventy3, "the AI's suggestion after a version is shown, and taken on the page it sets up the next version",
             f"suggest exit {suggested}, shown beside its setting {bool(shown)}, take {taken}; then {st3['status']}, saturation {st3['chosen'].get('saturation')} by "
             f"{st3['by'].get('saturation')}"),
            (seventy2, "a shape changed on the page is checked again for that shape, the user's choices kept",
             f"set {shaped}, then {during}; checked for {offer2.get('checked_shape')}, shape {st2['chosen'].get('shape')}; "
             f"the offer's 4:3: checked for {rechecked.get('checked_shape')}, Claude's bird {rechecked.get('bird')}, then "
             f"{offer2.get('bird')}; marks kept {st2.get('marks')}; asked in the chat meanwhile: exit {chatted}, "
             f"slow motion {st2['chosen'].get('slow')}"),
            (fifty4, "a version made by hand shows on the page marked unchecked, and only if its name says so",
             f"not named -unchecked: exit {refused}; named so: exit {adopted}; versions {[v['unchecked'] for v in vers]}")]


PLAYWRIGHT, WEBKIT = "playwright==1.65.3", "webkit-2388"     # WebKit, Safari's engine, as that Playwright ships it
SAFARI = r"""
import json, sys
from playwright.sync_api import sync_playwright
o, token, out = sys.argv[1], sys.argv[2], {}
PLAYS = '''() => new Promise(r => { const v = document.getElementById("vid");
    const ok = () => r({ok: true, seconds: v.duration}); if (v.readyState >= 1) return ok();
    v.addEventListener("loadedmetadata", ok); v.addEventListener("error", () => r({ok: false, error: v.error && v.error.code}));
    setTimeout(() => r({ok: false, error: "timeout"}), 10000); })'''
with sync_playwright() as p:
    b = p.webkit.launch()
    for w in (1440, 720):
        page, errors = b.new_page(viewport={"width": w, "height": 900}), []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto(f"{o}/open?t={token}")
        page.wait_for_selector("button.make", timeout=15000)
        seen = dict(make=page.is_visible("button.make"), steps=page.is_visible("#steps"),
                    wider=page.evaluate("document.documentElement.scrollWidth > innerWidth"))
        if w == 1440:
            page.click('[data-view="0"]')
            page.wait_for_selector("#vid", timeout=5000)
            seen["video"] = page.evaluate(PLAYS)
        page.goto("about:blank")                       # leaving the page: it says it closed
        page.wait_for_timeout(500)
        seen["errors"] = errors
        out[w] = seen
    b.close()
print(json.dumps(out))
"""


def webkit() -> bool:
    """That WebKit build, on the Mac that releases; nowhere else needed (not in the bundle, skipped on CI)."""
    return (Path.home() / "Library/Caches/ms-playwright" / WEBKIT).is_dir()


def safari_checks(tmp: Path) -> list:
    env = {**os.environ, "BIRD2CLIP_QUIET": "1", "BIRD2CLIP_BENCH_IDLE": "60", "BIRD2CLIP_MODELS": str(tmp / "share")}
    work = tmp / "session"
    made_up_offer(work / "1")
    i = bench_up(work, env)
    clip = tmp / "out" / "1-osprey-x-unchecked.mp4"
    clip.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "lavfi", "-i", "testsrc=size=320x240:rate=30", "-t", "1",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(clip)], check=True)
    subprocess.run([sys.executable, str(HERE / "bench.py"), "adopt", str(work / "1"), str(clip), "made by hand"],
                   capture_output=True, env=env, check=True)
    r = subprocess.run(["uv", "run", "-q", "--no-project", "--with", PLAYWRIGHT, "python", "-c", SAFARI,
                        f"http://127.0.0.1:{i['port']}", i["token"]], capture_output=True, text=True, timeout=300)
    page = json.loads(http(i["port"], "GET", "/page", X_Bird2Clip_Token=i["token"])[2] or "{}")
    subprocess.run([sys.executable, str(HERE / "bench.py"), "stop", str(work)], capture_output=True, env=env)
    try:
        seen = json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return [(False, "in Safari's engine, the page opens, plays the clip and says when it closes", (r.stdout + r.stderr)[-400:])]
    wide, narrow = seen.get("1440", {}), seen.get("720", {})
    return [(all(v.get("make") and v.get("steps") and not v.get("wider") and not v.get("errors") for v in (wide, narrow))
             and wide.get("video", {}).get("ok") and page.get("closed") is True,
             "in Safari's engine (WebKit), the page opens with its pass, shows its steps and Make clip, wide and narrow, "
             "with no error and nothing wider than the window; it plays the clip made; leaving it says it closed",
             f"wide {wide}; narrow {narrow}; closed: {page.get('closed')}")]


GUIDE_LINES = r"""
import json, sys
from playwright.sync_api import sync_playwright
SCAN = '''() => { const bad = [], ends = /[，。；：、？！）」”→\u200b\u2063]$/, starts = /^[\u200b\u2060\s]*[，。；：、？！）」”]/,
  opens = /^[\u200b\u2060\s]*[（©]/;
  document.querySelectorAll('[data-zh]').forEach(el => {
    if (el.closest('.paste') || el.offsetParent === null || el.querySelector('[data-zh]')) return;
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), chars = [];
    for (let n; (n = w.nextNode());) {
      if (n.previousSibling && n.previousSibling.nodeName === 'BR' && chars.length)   // a <br>: the line ends there by design
        chars.push(['\u2063', chars[chars.length - 1][1], 0]);
      for (let i = 0; i < n.length; i++) {
      const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1); const b = r.getClientRects()[0];
      if (b) chars.push([n.nodeValue[i], Math.round(b.top), b.right]); } }
    const lines = []; let cur = '', top = null;
    for (const [c, t] of chars) { if (top !== null && t > top + 4) { lines.push(cur); cur = ''; } top = t; cur += c; }
    if (cur) lines.push(cur);
    for (let i = 0; i < lines.length - 1; i++)
      if ((!ends.test(lines[i].trimEnd()) && !opens.test(lines[i + 1])) || starts.test(lines[i + 1]))   // a bracket or © starts a phrase
        bad.push(lines[i] + ' / ' + lines[i + 1]);
    if (chars.some(c => c[2] > innerWidth + 1)) bad.push('wider than the window: ' + el.textContent.slice(0, 30));
  }); return bad; }'''
out = {}
with sync_playwright() as p:
    b = p.webkit.launch()
    for w in (360, 390, 430, 768, 1024, 1280, 1440):
        page = b.new_page(viewport={"width": w, "height": 900})
        page.goto(sys.argv[1] + "?lang=zh")
        page.wait_for_timeout(800)
        out[w] = page.evaluate(SCAN)
        page.close()
    b.close()
print(json.dumps(out, ensure_ascii=False))
"""


def guide_line_checks(tmp: Path) -> list:
    """The guide in Chinese, in Safari's engine, from a phone's width to a wide screen."""
    r = subprocess.run(["uv", "run", "-q", "--no-project", "--with", PLAYWRIGHT, "python", "-c", GUIDE_LINES,
                        (ROOT / "assets/guide/index.html").as_uri()], capture_output=True, text=True, timeout=300)
    try:
        seen = json.loads(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return [(False, "the guide's Chinese lines end between phrases", (r.stdout + r.stderr)[-400:])]
    bad = {w: v for w, v in seen.items() if v}
    return [(not bad, "the guide's Chinese lines end between phrases, at every width from a phone's to a wide screen: never "
                      "inside a word or a term (机内 JPEG), never before a comma, nothing wider than the window",
             f"{len(seen)} widths; " + ("; ".join(f"{w}: {' | '.join(v[:3])}" for w, v in bad.items()) if bad else "every line"))]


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


def upright_checks(tmp: Path) -> list:
    """A made-up picture stored on its side, a red mark in its top-left corner, stood up for each turn."""
    import contextlib
    import bursts as B
    from PIL import Image, ImageOps

    def mark(a) -> tuple:
        a = a.convert("RGB")
        red = [(x, y) for x in range(a.width) for y in range(a.height) if a.getpixel((x, y))[0] > 180]
        return round(sum(x for x, _ in red) / len(red)), round(sum(y for _, y in red) / len(red))

    side = tmp / "side.jpg"
    im = Image.new("RGB", (64, 40), (30, 30, 30))
    im.paste((250, 30, 30), (0, 0, 10, 10))
    im.save(side, quality=90)
    got, tables = {}, True
    for o in (3, 6, 8):
        mine = Image.open(B.stand_up(side, tmp / f"up{o}.jpg", o))
        tagged, exif = tmp / f"tagged{o}.jpg", Image.open(side).getexif()
        exif[0x0112] = o
        Image.open(side).save(tagged, exif=exif, quality=90)
        shown = ImageOps.exif_transpose(Image.open(tagged))
        got[o] = (mine.size, mark(mine), shown.size, mark(shown))
        tables &= mine.quantization == Image.open(side).quantization
    same = all(a == c and abs(b[0] - d[0]) <= 1 and abs(b[1] - d[1]) <= 1 for a, b, c, d in got.values())

    def said(run: list) -> str:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            try:
                return f"taken: {B.turned(run)}"
            except SystemExit:
                return err.getvalue().strip()
    one, turns, mirrored = (said([dict(orientation=o) for o in os]) for os in ([8] * 6, [1, 1, 8, 8], [2] * 4))

    import numpy as np
    import _align as A
    stored = np.zeros((40, 64), np.uint8)
    stored[5:12, 40:58] = 1                                     # the bird, as stored: x 40..58, y 5..12 of 64x40
    back = {}
    for k in (1, 2, 3):
        ys, xs = np.nonzero(np.rot90(stored, k))                # found on the photo stood up
        h, w = np.rot90(stored, k).shape
        back[k] = [round(v * n) for v, n in zip(A.unturn((xs.min() / w, ys.min() / h, (xs.max() + 1) / w, (ys.max() + 1) / h), k),
                                                (64, 40, 64, 40))]
    return [(same and tables,
             "a burst stored on its side is stood up as its EXIF orientation says, for each turn, as Pillow shows it, "
             "keeping the camera's JPEG tables",
             f"{ {o: (v[0], v[1]) for o, v in got.items()} } against Pillow { {o: (v[2], v[3]) for o, v in got.items()} }; "
             f"tables kept: {tables}"),
            (one == "taken: 8" and "turns partway" in turns and "mirrored" in mirrored,
             "a burst all one way is taken; one that turns partway, or is mirrored, stops and says why",
             f"{one}; {turns[:60]}; {mirrored[:60]}"),
            (all(b == [40, 5, 58, 12] for b in back.values()),
             "the bird found on a photo stood up is put back where it is on the photo as stored, for each turn",
             f"{back} (the bird: [40, 5, 58, 12])")]


def align_checks(tmp: Path) -> list:
    """A made-up textured picture, and the same moved and stretched as a lens correction does."""
    import numpy as np
    import _align as A
    rng = np.random.default_rng(7)
    W, H = 2048, 1536
    a = A.blur(rng.random((H, W)).astype(np.float32), 2)
    true = np.array([2.3, -1.7, 2.2e-3, -2.6e-3, 4e-4])
    dx, dy = A.field(true, W, H)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sx, sy = np.clip(xx - dx, 0, W - 1.001), np.clip(yy - dy, 0, H - 1.001)   # jpeg(x + d) = picture(x)
    x0, y0 = sx.astype(int), sy.astype(int)
    fx, fy = sx - x0, sy - y0
    j = (a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy) + a[y0 + 1, x0] * (1 - fx) * fy
         + a[y0 + 1, x0 + 1] * fx * fy).astype(np.float32)
    s = A.shifts(a, j)
    p = A.fit(s, W, H)
    ex, ey = (np.abs(f - g) for f, g in zip(A.field(p, W, H, 16), A.field(true, W, H, 16))) if p is not None else (None, None)
    inner = (slice(4, -4), slice(4, -4))                        # a tile in from the edges, where tiles were measured
    off = float(max(ex[inner].max(), ey[inner].max())) if p is not None else None
    flat = A.fit(A.shifts(np.full((H, W), .5, np.float32), np.full((H, W), .5, np.float32)), W, H)
    return [(off is not None and off < .2 and flat is None,
             "a camera JPEG's shift on its RAW is measured and fitted to within a fifth of a pixel across the picture; "
             "on a picture with nothing to measure none is fitted",
             f"{len(s)} tiles; fitted field off by {off if off is None else round(off, 3)} px at most; flat picture: {flat}")]


def source_checks(tmp: Path) -> list:
    """A made-up check of a burst, measured clean, noisy or with a dark bird."""
    sys.path.insert(0, str(HERE))
    import bench as Bn
    claude = dict(out="/x/1.mp4", motion="perched", bird="", gone=[], set={})
    clean = dict(noise=.3, lift=1.7, source="jpeg", why="clean")
    noisy = dict(noise=6.1, lift=0.0, source="raw", why="noise")
    dark = dict(noise=.4, lift=3.4, source="raw", why="dark")
    pic = lambda ex, last=None, **kw: Bn.fresh(made_up_offer(tmp / "s", exposure=ex, **kw), claude, last or {})["chosen"]["picture"]  # noqa: E731
    got = dict(clean=pic(clean), noisy=pic(noisy), dark=pic(dark),
               clean_after_raw=pic(clean, {"--denoise": "lighter"}), noisy_after_jpeg=pic(noisy, {"--jpeg": True}),
               noisy_after_lighter=pic(noisy, {"--denoise": "lighter"}), dark_no_converter=pic(dark, converter=True))
    want = dict(clean="jpeg", noisy="raw", dark="raw", clean_after_raw="jpeg", noisy_after_jpeg="raw",
                noisy_after_lighter="raw-lighter", dark_no_converter="jpeg")
    hint = Bn.control("picture", Bn.fresh(made_up_offer(tmp / "s", exposure=dark), claude, {}), "zh", False, "source")["hint"]
    return [(got == want and hint == Bn.UI["zh"]["src_dark"],
             "a burst is made from the source its check measured, JPEGs or RAW, whatever earlier photos were made from; "
             "the page says why; without DNG Converter, JPEGs",
             f"{got}; hint: {hint}")]


def developed_checks(tmp: Path) -> list:
    import _developed as D
    out = tmp / "burst"
    (out / "dev").mkdir(parents=True)
    names = [f"DSC{i:05d}" for i in range(100, 110)]
    for n in names:
        (out / "dev" / f"{n}.jpg").write_bytes(b"made up")
    lifted = "bird lift 1.7; its dark tones, median tone 27 -> 52 of 255"
    D.record(out, names, 1.0, 0.6, lifted)
    told = D.said(out)
    same = D.ready(out, names[0], names[-1], 1.0, 0.6) and D.ready(out, names[2], names[7], 1.0, 0.6)
    other = [D.ready(out, names[0], names[-1], 0.5, 0.6), D.ready(out, names[0], names[-1], 1.0, 0.3),
             D.ready(out, "DSC00099", names[-1], 1.0, 0.6), D.ready(out, names[5], names[2], 1.0, 0.6)]
    (out / "dev" / f"{names[4]}.jpg").unlink()
    other.append(D.ready(out, names[0], names[-1], 1.0, 0.6))
    (out / "dev" / f"{names[4]}.jpg").write_bytes(b"made up")
    r = json.loads((out / D.RECORD).read_text())
    (out / D.RECORD).write_text(json.dumps(dict(r, code="an older developer")))
    other.append(D.ready(out, names[0], names[-1], 1.0, 0.6))
    D.forget(out)
    left = sorted(p.name for p in (out / "dev").iterdir())
    return [(same and told == lifted and not any(other) and not left and not (out / D.RECORD).exists(),
             "a remake with the same settings, of the same photos or fewer, takes the photos developed before, and how "
             "far the bird was lifted then; "
             "another setting, a photo not developed or gone, or changed code develops again, from an empty folder",
             f"same: {same}; others taken: {sum(other)} of {len(other)}; left after forget: {left or 'none'}")]


def inbetween_checks(tmp: Path) -> list:
    import interp
    from fractions import Fraction
    frames = tmp / "frames"
    frames.mkdir()
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc2=size=322x240:rate=30", "-frames:v", "12",
                    "-pix_fmt", "rgb24", str(frames / "%06d.png")], check=True)
    for k in (4, 5):                                   # made frames dropped: a gap in the numbering
        (frames / f"{k:06d}.png").unlink()
    ours, theirs = tmp / "ours.mp4", tmp / "theirs.mp4"
    doc = interp.encode(frames, Fraction(30), 14, ours)
    subprocess.run([sys.executable, str(ROOT / "vendor/ffmpeg-skill/scripts/sequence.py"), "--dir", str(frames),
                    "--pattern", "*.png", "--fps", "30", "--quality", "14", "-o", str(theirs), "--overwrite"],
                   capture_output=True, check=True)

    def frames_of(f: Path) -> list[str]:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "framemd5", "-"], capture_output=True, text=True)
        return [l.split(",")[-1].strip() for l in r.stdout.splitlines() if l and not l.startswith("#")]

    def tags(f: Path) -> str:
        return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                               "stream=width,height,r_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,color_range",
                               "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip()
    a, b = frames_of(ours), frames_of(theirs)
    left = sorted(p.name for p in frames.iterdir() if not p.name.endswith(".png"))
    return [(doc.get("status") == "completed" and a == b and len(a) == 10 and tags(ours) == tags(theirs) and not left,
             "in-between frames written as a clip: the same frames, rate and colour as sequence.py makes",
             f"{len(a)} frames, {'the same' if a == b else 'not the same'}; {tags(ours)} against {tags(theirs)}")]


def ai_frame_checks(tmp: Path) -> list:
    """84-86: made frames held as named, traced to where they were made, and Claude's part on the page."""
    sys.path.insert(0, str(HERE))
    out = []
    # 84: interp.py --hold, with a stand-in RIFE that paints every made frame red
    from PIL import Image
    rife = tmp / "rife"
    (rife / "rife-v4.6").mkdir(parents=True)
    red = tmp / "red.png"
    Image.new("RGB", (64, 48), (255, 0, 0)).save(red)
    (rife / "rife-ncnn-vulkan").write_text('#!/bin/sh\nwhile [ $# -gt 0 ]; do [ "$1" = -o ] && o=$2; shift; done\n'
                                           f'cp "{red}" "$o"\n')
    (rife / "rife-ncnn-vulkan").chmod(0o755)
    src = tmp / "five.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc2=size=64x48:rate=10", "-frames:v", "5",
                    "-c:v", "libx264", "-qp", "0", "-pix_fmt", "yuv444p", str(src)], check=True)

    def interp(hold: str):
        o = tmp / f"held-{hold or 'none'}.mp4"
        r = subprocess.run([sys.executable, str(HERE / "interp.py"), str(src), "--fill", "1,2,3", "-o", str(o), "--no-judge",
                            "--json", "--overwrite"] + (["--hold", hold] if hold else []),
                           capture_output=True, text=True, env={**os.environ, "BIRD2CLIP_RIFE": str(rife)})
        reds = []
        if r.returncode == 0:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(o), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                 capture_output=True).stdout
            size = 64 * 48 * 3
            reds = [sum(raw[k * size:(k + 1) * size:3]) > 200 * size // 3 and sum(raw[k * size + 1:(k + 1) * size:3]) < 60 * size // 3
                    for k in range(len(raw) // size)]                # the whole frame red: made by the stand-in
        return r, reds
    r0, reds0 = interp("")
    r1, reds1 = interp("2")
    r2, _ = interp("4")
    j1 = json.loads(r1.stdout).get("judged", {}) if r1.returncode == 0 else {}
    out.append((reds0 == [False, True, True, True, False] and reds1 == [False, True, False, True, False]
                and j1.get("asked") == [2] and j1.get("held") == [2] and r2.returncode != 0,
                "a made frame named is held, the real frame beside it, never cut; the rest as made; a real frame is refused",
                f"made red: {reds0} -> holding 2: {reds1}, {j1}; holding 4: exit {r2.returncode}"))
    # 85: make.py's trace of each made frame, and --hold read back from it
    import make as M
    reps = iter([dict(judged={"held": [], "scores": {"1": .02}}, frames_out=4),
                 dict(judged={"held": [], "scores": {"1": .03, "3": .01, "5": .02}}, frames_out=7)])
    run_, json_ = M.run, M.json_of
    M.run, M.json_of = (lambda *a, **k: None), (lambda r: next(reps))
    try:
        kinds, _, _, origin = M.interp("fill", Path("a"), Path("b"), ["--fill", "x"], ["real", "missed", "real", "real"], {},
                                       True, None, "fill")
        kinds, _, _, origin = M.interp("slow", Path("b"), Path("c"), ["--slow", 2, 2], kinds, {}, True, origin, "slow")
    finally:
        M.run, M.json_of = run_, json_
    flags = M.version_flags(["SRC", "--perched", "--slow", "2", "-o", "/o/1-v2.mp4", "--hold", "3", "--lang", "zh",
                             "--overwrite", "--work", "W"])
    w = tmp / "work"
    w.mkdir()
    (w / "frames.json").write_text(json.dumps(dict(kinds=kinds, origin=origin, flags=flags)))
    held = M.holds_of(w, "2,3", flags)
    refused = []
    for frames, fl in (("0", flags), ("3", flags + ["--shape", "9:16"])):
        try:
            M.holds_of(w, frames, fl)
        except M.Failed as e:
            refused.append(str(e)[:40])
    want = [None, ["slow", 1], ["fill", 1], ["slow", 3], None, ["slow", 5], None]
    out.append((origin == want and held == {"fill": [1], "slow": [3]} and len(refused) == 2
                and flags == ["SRC", "--perched", "--slow", "2", "--work", "W"],
                "each made frame is traced to the step that made it, so the frames named are held there; a real frame or "
                "other settings refused; where it goes, its language and the frames held don't make another version",
                f"traced {origin}; held {held}; refused {len(refused)}; version {flags}"))
    # 86: the page
    import bench as Bn
    claude = dict(out="/x/1.mp4", motion="perched", bird="", gone=[], set={}, cannot={"smooth": "转了头"})
    c = Bn.fresh(made_up_offer(tmp / "p", fps=5, missed=0), claude, {})
    i = next(k for k, p in enumerate(c["problems"]) if p["kind"] == "cannot")
    without = c["chosen"].get("smooth"), "--smooth" in Bn.flags_of(c)
    text = Bn.problem_text(c["problems"][i], "zh", c["offer"])
    title = Bn.issue_view(c["problems"][i], i, c, "zh")["title"]
    Bn.set_one(c, f"p{i}", "anyway", "page")
    anyway = c["chosen"].get("smooth")
    c["chosen"]["hold"] = [3, 5]
    holds = Bn.flags_of(c)[-2:]
    Bn.set_one(c, "shape", "9:16", "page")
    out.append((without == ("as-shot", True) and text == "此组无法用 AI 补帧：转了头" and title == Bn.ISSUE["zh"]["cannot_smooth"]
                and anyway == "ai" and holds == ["--hold", "3,5"] and "hold" not in c["chosen"]
                and "--hold" not in Bn.flags_of(c),
                "what Claude saw AI frames can't make is a problem, made without them by default, tried anyway at the user's "
                "word; the frames Claude saw broken go to the next make, any change of setting drops them",
                f"default {without}; {text}; anyway {anyway}; {holds}; after a change: {c['chosen'].get('hold')}"))
    return out


GROUPS = [("lock", ["lock.py", "checklock.py"], lock_checks, 3),
          ("setup", ["setup.sh", "install_rife.sh", "_get.sh"], setup_checks, 8),
          ("uninstall", ["setup.sh"], uninstall_checks, 3),
          ("update", ["setup.sh"], update_checks, 2),
          ("own-python", ["run.sh"], python_checks, 1),
          ("environments", ["run.sh"], environment_checks, 1),
          ("stop-cleanup", ["_tools.py"], stop_checks, 1),
          ("finish", ["finish.py"], finish_checks, 2),
          ("report-words", ["make.py"], words_checks, 2),
          ("whole-clip", ["make.py"], clip_checks, 4),
          ("check", ["_check.py", "_progress.py", "make.py", "bursts.py"], check_checks, 13),
          ("framing", ["follow.py"], framing_checks, 4),
          ("names", ["names.py"], names_checks, 3),
          ("packages", sorted(p.name for p in HERE.glob("*.py")), packages_checks, 1),
          ("made-up-raws", ["make.py", "bursts.py"], converter_checks, 2),
          ("workbench", ["bench.py"], bench_checks, 12),
          ("workbench-page", ["bench.py", "bench.html", "_track.py"], page_checks, 9),
          ("workbench-clip", ["bench.py", "make.py"], bench_clip_checks, 6),
          ("workbench-safari", ["bench.py", "bench.html"], safari_checks, 1),
          ("workbench-tidy", ["bench.py"], tidy_checks, 1),
          ("developed-before", ["_developed.py", "bursts.py"], developed_checks, 1),
          ("upright", ["bursts.py", "_align.py"], upright_checks, 3),
          ("raw-alignment", ["_align.py", "develop.py"], align_checks, 1),
          ("source", ["bench.py", "shadows.py", "_check.py"], source_checks, 1),
          ("in-between", ["interp.py"], inbetween_checks, 1),
          ("ai-frames", ["interp.py", "make.py", "bench.py"], ai_frame_checks, 3),
          ("guide-lines", ["assets/guide/index.html"], guide_line_checks, 1)]


def reach(entries: list[str]) -> set[str]:
    """The repo paths a group's scripts reach: themselves, what they name or import, vendor/."""
    seen, todo, paths = set(), list(entries), {"scripts/selftest.py"}
    paths |= {e for e in entries if "/" in e}                  # a file outside scripts/, by its repo path
    while todo:
        name = todo.pop()
        if name in seen or not (HERE / name).is_file():
            continue
        seen.add(name)
        text = (HERE / name).read_text()
        todo += re.findall(r"\b(\w+\.(?:py|sh|txt|tsv|html))\b", text) + [m + ".py" for m in re.findall(r"^\s*(?:from|import)\s+(_\w+)", text, re.M)]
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
        if checks in (clip_checks, bench_clip_checks) and not detector():
            results.append((None, f"{n} {name} check(s)", "no bird detector here"))
            continue
        if checks in (safari_checks, guide_line_checks) and not webkit():
            results.append((None, f"{n} {name} check(s)", f"no WebKit, Safari's engine, here; once, about 100 MB: "
                                                            f"uv run --with {PLAYWRIGHT} python -m playwright install webkit"))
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
