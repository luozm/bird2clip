#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26", "pillow>=10", "rawpy==0.27.0"]
# ///
"""The workbench: one page in the user's browser where each clip is set up, started, followed and
played, served by a small web server on this Mac. The chat stays for handing over files and
talking; a choice made in either shows in both (DECISIONS.md).

  make.py SRC --check --work WORK/2                 # starts the server if none, opens the page: the preview
  bench.py offer WORK/2 -o OUT/2-snail-kite-landing.mp4 --flying --bird-name "Snail Kite (食螺鸢)" [KEY=VALUE ...]
  bench.py wait WORK                                # in the background: returns when Claude must act
  bench.py set WORK/2 shape=3:4 slow=2              # a choice made in the chat, shown on the page
  bench.py start WORK/2                             # as if Start were pressed on the page
  bench.py told WORK/2 "what Claude said"           # shown on the clip's card
  bench.py open WORK                                # the page again, when the user closed it
  bench.py marks WORK                               # the photos the user marked, when they speak of "these"
  bench.py status WORK | bench.py stop WORK

offer puts the check (WORK/2/check/offer.json) on the page with Claude's part: where the clip
goes, flying or perched, the bird's name, and what the user already asked for. Every setting
shows with every option, the default chosen, the user's last choice and what the chat changed
marked. Start, on the page or from the chat, queues make.py with the flags those choices give
(flags_of), one clip at a time; its progress, the clip itself and "change and make again" are on
the card. wait returns when a clip is done or stopped, or the user asks for something only Claude
can do (another bird, the converter, pointing at the bird): one line per event, then exits.

The server answers only on 127.0.0.1, and only a page opened from its link (a cookie made from
the token in WORK/bench.json, SameSite=Strict) or a command holding the token; it checks the Host
and Origin headers. A request carries choices it offered, never a path or a command: Claude's
part comes in a file (WORK/<n>/claude.json). It stops by itself after IDLE seconds with no page
open and nothing to make, and on `stop`, and then deletes make.py's working files from the clips'
folders (tidy). BIRD2CLIP_QUIET=1 opens no browser.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import html
import http.server
import json
import os
import queue
import re
import secrets
import shutil
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg first on the PATH)
from _tools import SHARE  # noqa: E402

BC = Path(__file__).resolve().parent
IDLE = float(os.environ.get("BIRD2CLIP_BENCH_IDLE", 30 * 60))   # no page open and nothing to make: the server stops
CLIP = re.compile(r"^[A-Za-z0-9_-]{1,40}$")
MAX_BODY = 4096

# ---------------------------------------------------------------- words

WORDS = {
    "en": dict(
        ask_first="Better posted as photos",
        why_slow="only {fps} photos a second in flight, so a clip would stutter, and AI can't fill it in",
        why_mid="in photos {at} part of the bird is outside the photo, in the middle, so they can't be left out",
        a_skip="Don't make it, post as photos", a_make="Make anyway",
        none="Checked beforehand: no problems found.",
        edge="Part of the bird is outside the photo in photo {at}, at the {where}.",
        edge_v="Part of the bird is outside the picture at {at}, at the {where}.",
        edge_mid_v="Part of the bird is outside the picture at {at}, in the middle: kept, as cutting it out would make a jump.",
        start="start", end="end",
        leave_start="Leave out the first {n} photos", leave_end="Leave out the last {n} photos",
        leave_start1="Leave out the first photo", leave_end1="Leave out the last photo",
        leave_start_v="Start after it", leave_end_v="End before it", keep="Keep {them}", it="it", them_="them",
        missing="The bird isn't found in photo {at}, at the {where}.",
        missing_mid="The bird isn't found in photos {at}, in the middle: the clip goes on through them.",
        video_missing="The bird isn't found at some moments ({found} of {of}).",
        wide="Spread wings wider than the frame: a wing tip cut in {n} photos.", w_make="Make anyway", skip="Skip",
        room="The bird moves too far across the photo for the frame to keep up (in {pinned} of {of} {unit}).",
        r_body="The body held in the middle, in a smaller frame (a wing tip cut in {tips} photos)",
        r_body0="The body held in the middle, in a smaller frame", photos="photos", moments="moments",
        r_whole="The whole bird, off centre at times",
        several="Several birds in the picture: the frame may jump from one to another.",
        s_pan="Your own camera movement kept, its shake taken out, a little cropped",
        s_follow="Follow one bird: click on the one you want, in the photo",
        vroom="The camera moved too much: at {size}p the picture isn't steady, at {fits}p it is.",
        vroom_none="The camera moves too much: the picture isn't steady at any resolution.",
        v_smaller="{fits}p", v_keep="{size}p (not steady at {at} s)",
        ref_moved="The bird isn't found where the frame is set ({at}), but is at {found}.",
        r_there="Set the frame where the bird is found ({found})", r_point="I'll click on the bird, in the photo",
        no_bird="The bird isn't found where the frame is set ({at}): click on it, in the photo.",
        pick_missed="No bird recognised where you clicked: to follow it, pick it in a photo where it shows more clearly, or undo the pick.",
        converter="This camera's RAWs need Adobe's free DNG Converter first.",
        cannot_smooth="AI can't smooth this burst: {why}", cannot_fill="AI can't fill the skipped frames: {why}",
        cannot_slow="AI can't make slow motion here: {why}",
        c_jpeg="In-camera JPEGs for now", c_install="Install DNG Converter first (the AI shows how, in the chat)",
        shake="The shake can't be taken out",
        shake_why="Over water or plain sky the camera's movement can't be measured: it would come out as shot, shake and all.",
        shake_skip="Skip", shake_make="Make as shot",
        not_for="not for this burst, as AI frames break at this rate",
        needs_conv="needs Adobe DNG Converter", last="your last choice", chat="from the chat",
        about="About {t}", min="{n} min", sec="{n} s",
    ),
    "zh": dict(
        ask_first="建议以照片发布",
        why_slow="每秒只有 {fps} 张，做成视频会卡顿，AI 补帧也无法弥补",
        why_mid="第 {at} 张鸟的部分超出照片边缘，在中间，去不掉",
        a_skip="不制作，以照片发布", a_make="仍然制作",
        none="已提前检查，未发现问题。",
        edge="第 {at} 张鸟的部分超出照片边缘，在{where}。",
        edge_v="{at} 鸟的部分超出画面，在{where}。",
        edge_mid_v="{at} 鸟的部分超出画面，在中间：保留，剪掉会跳。",
        start="开头", end="结尾",
        leave_start="去掉开头的 {n} 张", leave_end="去掉结尾的 {n} 张", leave_start1="去掉开头的 1 张", leave_end1="去掉结尾的 1 张",
        leave_start_v="从它之后开始", leave_end_v="在它之前结束", keep="保留", it="", them_="",
        missing="第 {at} 张未识别到鸟，位于{where}。",
        missing_mid="第 {at} 张未识别到鸟，位于中段：不影响制作。",
        video_missing="部分时刻未识别到鸟（{of} 个时刻中识别到 {found} 个）。",
        wide="翅膀张开比画面还宽：有 {n} 张会裁掉翅尖。", w_make="仍然制作", skip="跳过",
        room="鸟在照片里跑得太远，取景框跟不上，鸟会偏到一边（{of} {unit}里有 {pinned} {unit}）。",
        r_body="鸟身保持在画面中央，取景更紧（有 {tips} 张会裁掉翅尖）",
        r_body0="鸟身保持在画面中央，取景更紧", photos="张", moments="个时刻",
        r_whole="整只鸟都在，有时偏到一边",
        several="画面中有多只鸟：取景框可能在不同的鸟之间跳动。",
        s_pan="保留拍摄时的运镜，去除手抖，画面四周略有裁切", s_follow="跟拍其中一只：请在大图上点选要跟拍的鸟",
        vroom="相机晃动过大：{size}p 下画面不稳定，{fits}p 可保持稳定。",
        vroom_none="相机晃动过大：任何分辨率下画面都不稳定。",
        v_smaller="分辨率 {fits}p", v_keep="分辨率 {size}p（{at} 秒不稳定）",
        ref_moved="确定取景的时刻（{at}）未识别到鸟，在 {found} 识别到了。",
        r_there="从找到鸟的那一刻（{found}）开始定画面", r_point="我在大图上点选鸟",
        no_bird="确定取景的时刻（{at}）未识别到鸟：请在大图上点选鸟。",
        pick_missed="你点选的位置没有认出鸟：要跟拍，请换一张鸟更清楚的照片再点选，或撤销点选。",
        converter="这台相机的 RAW 要先装 Adobe 的免费工具 DNG Converter 才能进行 RAW 处理。",
        cannot_smooth="此组无法用 AI 补帧：{why}", cannot_fill="漏拍的帧无法用 AI 补齐：{why}",
        cannot_slow="此组无法用 AI 做慢动作：{why}",
        c_jpeg="先用机内 JPEG", c_install="先装 DNG Converter（AI 在对话里教你）",
        shake="去不了手抖",
        shake_why="水面、天空上量不出镜头是怎么动的：做出来就是原片，带着拍摄时的抖动。",
        shake_skip="跳过", shake_make="按原片制作",
        not_for="此组不可用：帧率过低，AI 补帧会出错",
        needs_conv="要先装 Adobe DNG Converter", last="你上次的选择", chat="对话里改的",
        about="约 {t}", min="{n} 分钟", sec="{n} 秒",
    ),
}

# Each setting: its options, the user's words for each, in the order shown.
SETTINGS = {
    "framing": ["follow", "body", "still", "pan"],
    "shape": ["4:3", "3:4", "9:16"],
    "size": ["1440", "1080"],
    "picture": ["raw", "raw-lighter", "raw-stronger", "jpeg"],
    "dark": ["off", "softer", "on"],
    "saturation": ["off", "low", "on", "high"],
    "contrast": ["off", "low", "auto", "high"],
    "fill": ["ai", "as-shot"],
    "smooth": ["ai", "as-shot"],
    "slow": ["off", "2"],
    "judge": ["off", "on"],
    "sound": ["off", "on"],
    "place": ["off", "on"],
}
LABELS = {
    "en": dict(
        framing=("Camera", dict(follow="as if someone followed the bird with the camera, smoothly, the bird drifting a little in the frame",
                                body="the bird held in the middle, the background moving. A tighter frame, so a wing tip may be cut",
                                still="the background still, as on a tripod, the bird moving in the picture",
                                pan="your own camera movement, its shake taken out, a little cropped")),
        shape=("Shape", {"4:3": "4:3", "3:4": "3:4", "9:16": "9:16"}),
        size=("Resolution", {"1440": "1440p", "1080": "1080p"}),
        picture=("Source", {"raw": "RAW, noise reduction: standard", "raw-lighter": "RAW, noise reduction: low",
                            "raw-stronger": "RAW, noise reduction: high", "jpeg": "In-camera JPEGs (quick, no noise reduction)"}),
        dark=("Dark bird brightening", dict(on="Standard: how much, from how dark the bird is", softer="Low: less, closer to how it was shot",
                                            off="Off: not brightened")),
        saturation=("Saturation", dict(off="Off", low="Low", on="Standard", high="High")),
        contrast=("Contrast", dict(off="Off", low="Low (none when the bird is brightened)", auto="Standard (none when the bird is brightened)",
                                   high="High (none when the bird is brightened)")),
        fill=("Skipped frames", {"ai": "{missed} filled by AI", "as-shot": "Left as they are, the frame before repeated"}),
        smooth=("Frame rate", {"ai": "Smoothed {fps} → 30 frames a second by AI", "as-shot": "As shot, {fps} frames a second"}),
        slow=("Slow motion", {"off": "Off", "2": "2x, new frames made in between"}),
        judge=("AI frame check", dict(on="On: each checked, a bad one swapped for the real one beside it", off="Off: kept as made")),
        sound=("Sound", dict(off="Off, music in the app", on="Kept")),
        place=("Place and time filmed", dict(off="Removed from the clip, so a nest stays hidden", on="Kept")),
    ),
    "zh": dict(
        framing=("镜头", dict(follow="取景随鸟平滑移动，如同手持跟拍，鸟在画面中的位置可略有前后",
                            body="鸟始终位于画面正中，背景随之移动。取景更紧，翅尖可能被裁切",
                            still="背景静止，如同使用三脚架，鸟在画面中自由移动",
                            pan="保留拍摄时的运镜，去除手抖，画面四周略有裁切")),
        shape=("画幅", {"4:3": "4:3 横版", "3:4": "3:4 竖版", "9:16": "9:16 竖屏"}),
        size=("分辨率", {"1440": "1440p", "1080": "1080p"}),
        picture=("图像来源", {"raw": "RAW，降噪：标准", "raw-lighter": "RAW，降噪：弱",
                          "raw-stronger": "RAW，降噪：强", "jpeg": "机内 JPEG（快，不降噪）"}),
        dark=("深色的鸟提亮", dict(on="标准：按鸟的明暗自动调整提亮幅度", softer="弱：提亮幅度较小，更接近拍摄时的效果", off="关：不提亮")),
        saturation=("饱和度", dict(off="关", low="低", on="标准", high="高")),
        contrast=("对比度", dict(off="关", low="低（深色的鸟提亮时不加）", auto="标准（深色的鸟提亮时不加）", high="高（深色的鸟提亮时不加）")),
        fill=("漏拍的帧", {"ai": "{missed} 帧由 AI 补上", "as-shot": "保持原样，用上一帧补位"}),
        smooth=("帧率", {"ai": "AI 从每秒 {fps} 帧补到 30 帧", "as-shot": "保持原帧率，每秒 {fps} 帧"}),
        slow=("慢动作", {"off": "关", "2": "2 倍，AI 补帧"}),
        judge=("补帧检查", dict(on="开：逐帧检查，出错的补帧换回相邻原帧", off="关：直接使用 AI 补出的帧")),
        sound=("声音", dict(off="静音，在发布平台内配乐", on="保留")),
        place=("拍摄地点和时间", dict(off="从成片中去除，保护鸟巢位置", on="保留")),
    ),
}
def step(v, key: str) -> str:
    """A grade amount as the page's step: Off at 1, else the nearest of make.py's (an older version kept +15 % as on)."""
    import make as M
    levels = M.SATURATION if key == "saturation" else M.CONTRAST
    page = {"standard": "on" if key == "saturation" else "auto", "low": "low", "high": "high"}
    return "off" if float(v) == 1 else page[min(levels, key=lambda k: abs(levels[k] - float(v)))]


def grade_flag(value: str, key: str) -> list[str]:
    """The page's step as make.py's flag; Standard is make.py's default."""
    import make as M
    levels = M.SATURATION if key == "saturation" else M.CONTRAST
    amount = {"off": 1.0, "low": levels["low"], "high": levels["high"]}.get(value)
    return [f"--{key}", f"{amount:g}"] if amount is not None else []


# make.py's remembered flags (settings.json "last") as these settings; framing is the bird's, never carried
LAST = {"--shape": lambda v: ("shape", str(v)), "--short": lambda v: ("size", str(v)),
        "--slow": lambda v: ("slow", "2" if v else "off"), "--jpeg": lambda v: ("picture", "jpeg"),
        "--denoise": lambda v: ("picture", "raw" if v == "normal" else f"raw-{v}"),
        "--lift": lambda v: ("dark", "off" if float(v) == 0 else "softer" if float(v) < 1 else "on"),
        "--saturation": lambda v: ("saturation", step(v, "saturation")),
        "--contrast": lambda v: ("contrast", step(v, "contrast")),
        "--fill": lambda v: ("fill", "as-shot" if v == "off" else "ai"), "--smooth": lambda v: ("smooth", "as-shot" if v == "off" else "ai"),
        "--judge": lambda v: ("judge", "off" if v == "off" else "on"), "--sound": lambda v: ("sound", "on"),
        "--keep-metadata": lambda v: ("place", "on")}


def w(lang: str, key: str, **kw) -> str:
    return WORDS.get(lang, WORDS["en"])[key].format(**kw)


def span(lang: str, s: float) -> str:
    return w(lang, "min", n=max(1, round(s / 60))) if s >= 90 else w(lang, "sec", n=max(5, round(s / 5) * 5))


# ---------------------------------------------------------------- choices (pure: the self-test asks these directly)

def motion_of(clip: dict) -> str:
    """flying or perched, as make.py takes it, from the framing chosen; pan and as-shot keep Claude's."""
    fr = clip["chosen"].get("framing")
    return "flying" if fr in ("follow", "body") else "perched" if fr == "still" else clip["claude"].get("motion", "flying")


def defaults(offer: dict, motion: str) -> dict:
    burst = offer["kind"] == "burst"
    d = dict(framing="follow" if motion == "flying" else "still", shape="4:3" if motion == "flying" else "3:4", size="1440",
             dark="on", saturation="on", contrast="auto", slow="off", judge="on")
    if burst:
        d.update(picture="jpeg" if offer.get("converter") else (offer.get("exposure") or {}).get("source", "raw"), smooth="ai")
        if offer.get("missed"):
            d["fill"] = "as-shot" if offer.get("slow_flight") else "ai"
    else:
        d.update(sound="off", place="off")
    return d


def shown(key: str, clip: dict) -> bool:
    """Whether a setting applies to this clip as chosen so far."""
    o, ch = clip["offer"], clip["chosen"]
    burst = o["kind"] == "burst"
    if key in ("picture", "smooth", "fill") and not burst:
        return False
    if key in ("sound", "place") and burst:
        return False
    if key == "sound":
        return bool(o.get("audio"))
    if key == "fill":
        return bool(o.get("missed"))
    if key == "smooth":
        return motion_of(clip) == "perched" and o.get("fps", 30) < 30
    if key == "judge":
        return (ch.get("slow") == "2" or (shown("fill", clip) and ch.get("fill") == "ai")
                or (shown("smooth", clip) and ch.get("smooth") == "ai"))
    return True


def why_not(key: str, value: str, clip: dict) -> str | None:
    """Why an option is not offered for this clip, as a key of WORDS; None when it is."""
    o = clip["offer"]
    if o.get("slow_flight") and motion_of(clip) == "flying" and (key, value) in (("slow", "2"), ("fill", "ai")):
        return "not_for"
    if key == "picture" and value != "jpeg" and o.get("converter"):
        return "needs_conv"
    return None


def valid(key: str, value, clip: dict):
    """The value as stored, if the clip offers it; else None. Never a path: names it listed, numbers in range."""
    o = clip["offer"]
    if key in SETTINGS:
        v = str(value)
        return v if v in SETTINGS[key] and shown(key, dict(clip, chosen={**clip["chosen"], key: v})) \
            and why_not(key, v, clip) is None else None
    if key in ("first", "last") and o["kind"] == "burst":
        return value if value is None or value in o.get("names", []) else None
    if key in ("from", "to", "ref_time") and o["kind"] == "video":
        try:
            t = None if value is None else round(float(value), 2)
        except (TypeError, ValueError):
            return None
        return t if t is None or 0 <= t <= o["seconds"] else None
    return None


def flags_of(clip: dict) -> list[str]:
    """make.py's flags for the choices made: only those that differ from make.py's own defaults, so
    the choices it remembers as the user's last are the user's."""
    o, ch = clip["offer"], clip["chosen"]
    mv = motion_of(clip)
    f = [f"--{mv}"]
    fr = ch.get("framing")
    if fr == "body" or fr in ("pan", "as-shot"):
        f += ["--frame", fr]
    if ch.get("shape") != ("4:3" if mv == "flying" else "3:4"):
        f += ["--shape", ch["shape"]]
    if ch.get("size") == "1080":
        f += ["--short", "1080"]
    if o["kind"] == "burst":
        f += ["--first", ch.get("first") or o["first"], "--last", ch.get("last") or o["last"]]
        pic = ch.get("picture")
        f += ["--jpeg"] if pic == "jpeg" else ["--denoise", pic[4:]] if pic in ("raw-lighter", "raw-stronger") else []
        if shown("fill", clip) and not o.get("slow_flight"):
            f += [] if ch.get("fill") == "ai" else ["--fill", "off"]
        if shown("smooth", clip) and ch.get("smooth") == "as-shot":
            f += ["--smooth", "off"]
    else:
        for k, flag in (("from", "--from"), ("to", "--to"), ("ref_time", "--ref-time")):
            v = ch.get(k, o.get({"from": "t0", "to": "t1"}.get(k, k)))
            if v is not None and not (k == "ref_time" and float(v) == 0):
                f += [flag, f"{float(v):g}"]
        if o.get("bird") and mv == "perched" and not o.get("point"):
            f += ["--bird", o["bird"]]
        f += ["--sound"] if ch.get("sound") == "on" and o.get("audio") else []
        f += ["--keep-metadata"] if ch.get("place") == "on" else []
    f += {"softer": ["--lift", "0.5"], "off": ["--lift", "0"]}.get(ch.get("dark"), [])
    f += grade_flag(ch.get("saturation", "on"), "saturation") + grade_flag(ch.get("contrast", "auto"), "contrast")
    f += ["--slow", "2"] if ch.get("slow") == "2" else []
    f += ["--judge", "off"] if shown("judge", clip) and ch.get("judge") == "off" else []
    pt = o.get("point")
    f += ["--point", spot(pt), "--point-at", f"{pt['at']:g}" if o["kind"] == "video" else str(pt["at"])] if pt else []
    f += ["--hold", ",".join(map(str, ch["hold"]))] if ch.get("hold") else []
    return f


def spot(pt: dict) -> str:
    """Where a click puts the clip: the middle of the bird found there, else the place clicked (a bird the detector
    missed: held still or the camera's pan only; following it waits for another click, problems_of)."""
    x, y = (pt["cx"], pt["cy"]) if pt.get("hit") and "cx" in pt else (pt["x"], pt["y"])
    return f"{x:.4f},{y:.4f}"


def apply_choice(clip: dict, i: int, cid: str, by: str) -> bool:
    """A problem's choice: the settings it sets (None clears one)."""
    probs = clip["problems"]
    if not (0 <= i < len(probs)) or not any(c["id"] == cid for c in probs[i].get("choices", [])):
        return False
    c = next(c for c in probs[i]["choices"] if c["id"] == cid)
    clip["chosen"][f"p{i}"] = cid
    clip["chosen"].pop("hold", None)                          # the frames held belong to the version made
    for k, v in c["set"].items():
        if k == "skip":
            clip["chosen"]["skip"] = bool(v)
        elif k == "ask":
            pass
        elif v is None:
            clip["chosen"].pop(k, None)
        else:
            clip["chosen"][k] = v
        clip["by"][k] = by
    if not c["set"].get("skip") and any(x.get("set", {}).get("skip") for x in probs[i]["choices"]):
        clip["chosen"].pop("skip", None)
    for j, p in enumerate(probs):                             # another problem whose choices set the same: shows what is set
        if j == i:
            continue
        for k in c["set"]:
            sets = [x for x in p.get("choices", []) if k in x.get("set", {}) and k not in ("skip", "ask")]
            if sets:
                hit = next((x for x in sets if x["set"][k] == clip["chosen"].get(k)), None)
                if hit:
                    clip["chosen"][f"p{j}"] = hit["id"]
                else:
                    clip["chosen"].pop(f"p{j}", None)
    return True


def set_one(clip: dict, key: str, value, by: str) -> bool:
    """One choice, from the page or the chat: only what this clip offers."""
    if key == "ask_first" and clip["offer"].get("ask_first") and value in ("skip", "make"):
        clip["chosen"]["ask_first"] = value
        return True
    if key == "bird" and value in ("yes", "another"):
        clip["chosen"]["bird"] = value
        return True
    if key == "shake" and value in ("skip", "make"):              # the camera's pan, when its shake can't be measured
        clip["chosen"]["shake"] = value
        return True
    m = re.fullmatch(r"p(\d+)", key)
    if m:
        return apply_choice(clip, int(m[1]), str(value), by)
    v = valid(key, value, clip)
    if v is None and not (key in ("first", "last", "from", "to") and value is None):
        return False
    o, ch = clip["offer"], clip["chosen"]
    if v is not None and key in ("first", "last"):            # the start before the end
        names = o.get("names") or []
        a = names.index(v if key == "first" else ch.get("first") or o["first"])
        b = names.index(v if key == "last" else ch.get("last") or o["last"])
        if b - a < 3:
            return False
    if v is not None and key in ("from", "to"):
        a = v if key == "from" else ch.get("from") or 0
        b = v if key == "to" else ch.get("to") or o["seconds"]
        if b - a < 0.5:
            return False
    if v is None:
        clip["chosen"].pop(key, None)
    else:
        clip["chosen"][key] = v
    clip["by"][key] = by
    clip["chosen"].pop("hold", None)                          # the frames held belong to the version made
    for i, p in enumerate(clip.get("problems", [])):          # a problem's choice that sets this shows as chosen, or none
        sets = [x for x in p.get("choices", []) if key in x.get("set", {})]
        if sets:
            hit = next((x for x in sets if x["set"][key] == v), None)
            if hit:
                clip["chosen"][f"p{i}"] = hit["id"]
            else:
                clip["chosen"].pop(f"p{i}", None)
    for k in ("judge", "fill", "smooth"):                 # a setting that now applies takes its default
        if shown(k, clip) and k not in clip["chosen"]:
            clip["chosen"][k] = defaults(clip["offer"], motion_of(clip)).get(k, SETTINGS[k][0])
    return True


AI_FRAMES = {"smooth": ("as-shot", "ai"), "fill": ("as-shot", "ai"), "slow": ("off", "2")}   # key: (without, with AI frames)


def problems_of(offer: dict, gone: list[str], motion: str = "flying", cannot: dict | None = None) -> list[dict]:
    """The check's problems the page shows: a bird not found only where Claude looked and it is gone; a video's
    problems of following only when it is followed, of holding it steady only when it is held. Then what Claude
    saw AI frames cannot make here (cannot, from offer): made without them by default, the user may still try."""
    out = []
    for p in offer.get("problems", []):
        if offer["kind"] == "video" and offer.get("flying") is None and (
                (p["kind"] in ("room", "edge") and motion != "flying")
                or (p["kind"] in ("video_room", "ref_moved", "no_bird") and motion != "perched")):
            continue
        if p["kind"] == "missing" and p["where"] not in gone:
            continue
        if p["kind"] == "video_missing" and "video" not in gone:
            continue
        if p["kind"] == "missing" and len(p.get("choices", [])) == 2:     # gone: leaving them out comes first
            p = dict(p, choices=p["choices"][::-1])
        out.append(p)
    if (offer.get("point") or {}).get("hit") is False:      # clicked where no bird was found: following can't start there
        out.append(dict(kind="pick_missed", blocks=True))
    if offer.get("converter"):
        out.append(dict(kind="converter", choices=[dict(id="jpeg", set={"picture": "jpeg"}),
                                                    dict(id="install", set={"ask": "converter"})]))
    for key, why in (cannot or {}).items():
        off, on = AI_FRAMES[key]
        out.append(dict(kind="cannot", key=key, why=why, choices=[dict(id="without", set={key: off}),
                                                                   dict(id="anyway", set={key: on})]))
    return out


def fresh(offer: dict, claude: dict, last: dict) -> dict:
    """A clip as offered: the defaults, the user's last choices where they apply, each problem's
    default, then what the user already asked Claude for."""
    clip = dict(offer=offer, claude=claude, chosen={}, by={},
                problems=problems_of(offer, claude.get("gone", []), claude.get("motion", "flying"), claude.get("cannot")))
    clip["chosen"] = defaults(offer, claude.get("motion", "flying"))
    for flag, v in last.items():
        if flag == "--slow" and offer["kind"] == "video":    # slow motion carries over between bursts only: a long video slows a lot
            continue
        if flag == "--jpeg" or flag == "--denoise" and clip["chosen"].get("picture") == "jpeg":
            continue                                          # the source is the photos', measured by the check
        if flag in LAST:
            k, val = LAST[flag](v)
            if valid(k, val, clip) is not None:
                clip["chosen"][k] = val
                clip["by"][k] = "last"
    if last.get("--colour") == "off":
        clip["chosen"].update(saturation="off", contrast="off")
        clip["by"].update(saturation="last", contrast="last")
    for i, p in enumerate(clip["problems"]):
        if p.get("choices"):
            apply_choice(clip, i, p["choices"][0]["id"], "check")
    if offer.get("ask_first"):
        clip["chosen"]["ask_first"] = "skip"
    for k, v in claude.get("set", {}).items():
        set_one(clip, k, v, "chat")
    return clip


def plan_of(clip: dict, lang: str, burst: Path | None = None) -> list[tuple]:
    """The steps a make would run, as set now; burst: the clip's burst folder, where photos developed
    before for these settings are taken as they are (_developed.py)."""
    import make as M
    import _developed
    o, ch = clip["offer"], clip["chosen"]
    slow = 2 if ch.get("slow") == "2" else None
    lift = {"on": 1.0, "softer": 0.5, "off": 0.0}[ch.get("dark", "on")]
    if o["kind"] == "burst":
        fill = "on" if shown("fill", clip) and ch.get("fill") == "ai" else "off"
        developed = ch.get("picture", "jpeg") != "jpeg"
        denoise = {"raw-lighter": "lighter", "raw-stronger": "stronger"}.get(ch.get("picture"), "normal")
        again = bool(developed and burst and _developed.ready(burst, ch.get("first") or o["first"], ch.get("last") or o["last"],
                                                               lift, M.DETAIL[denoise]))
        return M.burst_plan(lang, o["frames"], o["missed"], o["fps"], developed,
                            motion_of(clip) == "perched", ch.get("smooth", "on") if ch.get("smooth") != "as-shot" else "off",
                            fill, lift, slow, again=again)
    return M.video_plan(lang, o["seconds"], o["fps"], ch.get("from", o.get("t0")), ch.get("to", o.get("t1")),
                        motion_of(clip) == "perched" and ch.get("framing") not in ("pan", "as-shot"), bool(o.get("bird")),
                        lift, slow)


def seconds_of(clip: dict, lang: str, burst: Path | None = None) -> float:
    from _progress import tuned
    return sum(tuned(k, e) for k, _, e, _ in plan_of(clip, lang, burst))


# ---------------------------------------------------------------- the server

class Bench:
    def __init__(self, work: Path, lang: str, token: str):
        self.work, self.lang, self.token = work, lang, token
        self.lock = threading.RLock()
        self.clips: dict[str, dict] = {}
        self.seen: dict[str, tuple] = {}
        self.jobs: queue.Queue = queue.Queue()
        self.making: str | None = None
        self.proc: subprocess.Popen | None = None
        self.page_at = time.time()          # the last time a page asked
        self.closed_at = 0.0                # the last time a page said it was closing (a reload asks again at once)
        self.port = 0
        self.names = None
        self.paths_busy: set = set()
        self.paths_lock = threading.Semaphore(1)
        self.load()

    # clips live in WORK/<n>/clip.json, so a server started again goes on where it was
    def load(self) -> None:
        for f in sorted(self.work.glob("*/clip.json")):
            try:
                c = json.loads(f.read_text())
            except (OSError, ValueError):
                continue
            if c.get("status") in ("making", "queued", "rechecking"):
                c["status"] = "offered" if c.get("status") == "rechecking" else "stopped"
                c["error"] = "the page's server stopped while it was being made"
            self.clips[f.parent.name] = c

    def save(self, cid: str) -> None:
        c = self.clips[cid]
        tmp = self.work / cid / "clip.json.tmp"
        tmp.write_text(json.dumps(c, indent=1, default=str))
        tmp.replace(self.work / cid / "clip.json")

    def event(self, kind: str, cid: str, text: str) -> None:
        with (self.work / "bench-events.jsonl").open("a") as f:
            f.write(json.dumps(dict(kind=kind, clip=cid, text=text, at=time.time())) + "\n")

    def set_lang(self, lang: str) -> None:
        """The page's language, as the user switched it there: this page only; the next conversation's
        follows what the user writes first (the owner, 2026-12-12)."""
        with self.lock:
            self.lang = lang
            f = self.work / "bench.json"
            try:
                i = json.loads(f.read_text())
                tmp = self.work / "bench.json.tmp"
                tmp.write_text(json.dumps(dict(i, lang=lang)))
                os.chmod(tmp, 0o600)
                tmp.replace(f)
            except (OSError, ValueError):
                pass

    def listening(self) -> str:
        """Whether Claude hears the page: its wait is running (listening); it was just told something
        or is looking at a new check (busy); or neither (away: the conversation closed, or a limit)."""
        try:
            os.kill(int((self.work / "bench-wait.pid").read_text()), 0)
            return "listening"
        except (OSError, ValueError):
            pass
        seen, said = self.work / "bench-events.seen", self.work / "bench-claude.at"
        last = max([p.stat().st_mtime for p in (seen, said) if p.exists()] or [0])
        if time.time() - last < 20 or any(c["status"] == "checked" and time.time() - c.get("started", 0) < 120
                                          for c in self.clips.values()):
            return "busy"
        return "away"                    # silent after being told something: most often a permission question in the chat

    def scan(self) -> None:
        """New checks and offers: WORK/<n>/check/offer.json from make.py --check, WORK/<n>/claude.json from bench.py offer,
        WORK/<n>/adopted.json from bench.py adopt. The user's own choices outlive a new check or offer."""
        with self.lock:
            for d in sorted(p for p in self.work.iterdir() if p.is_dir() and CLIP.match(p.name)):
                of, cl, ad = d / "check" / "offer.json", d / "claude.json", d / "adopted.json"
                if not of.exists():
                    continue
                key = (of.stat().st_mtime_ns, cl.stat().st_mtime_ns if cl.exists() else 0,
                       ad.stat().st_mtime_ns if ad.exists() else 0)
                if self.seen.get(d.name) == key:
                    continue
                self.seen[d.name] = key
                old = self.clips.get(d.name)
                if old and old.get("key") == list(key):
                    continue
                if old and old.get("status") in ("making", "queued", "rechecking"):
                    continue                    # Claude's new part waits until this one is made, or checked again
                if old and old.get("key", [0, 0])[:2] == list(key[:2]):
                    self.adopt(d.name, old)     # only an unchecked version came
                    old["key"] = list(key)
                    self.save(d.name)
                    continue
                try:
                    offer = json.loads(of.read_text())
                    claude = json.loads(cl.read_text()) if cl.exists() and cl.stat().st_mtime_ns >= of.stat().st_mtime_ns else None
                except (OSError, ValueError):
                    continue
                if claude is None:
                    c = dict(offer=offer, claude={}, chosen={}, by={}, problems=[], status="checked")
                else:
                    try:
                        last = json.loads((SHARE / "settings.json").read_text()).get("last") or {}
                    except (OSError, ValueError):
                        last = {}
                    c = fresh(offer, claude, last)
                    c["status"] = "offered"
                    for k, (v, by) in ((old or {}).get("carry") or {}).items():
                        set_one(c, k, v, by)     # what the user chose stays through a new check
                    if offer.get("checked_shape") and c["chosen"].get("shape") not in (None, offer["checked_shape"]):
                        c["status"], c["recheck"] = "rechecking", "shape"     # checked for another shape: its problems differ
                        threading.Thread(target=self.recheck, args=(d.name,), daemon=True).start()
                c.update(id=d.name, key=list(key), versions=(old or {}).get("versions", []),
                         started=(old or {}).get("started", time.time()),
                         bird0=(old or {}).get("bird0", None if offer.get("point") else offer.get("bird")))  # Claude's, not a pick's
                for k in ("notes", "suggest", "bird_pick", "out_pick", "carry", "marks"):
                    if old and k in old:
                        c[k] = old[k]
                if c.get("bird_pick"):
                    c["claude"] = dict(c["claude"], bird=c["bird_pick"]["label"])
                self.clips[d.name] = c
                self.adopt(d.name, c)
                self.save(d.name)

    def adopt(self, cid: str, c: dict) -> None:
        """Versions Claude made by hand (bench.py adopt): shown on the page, marked unchecked."""
        try:
            items = json.loads((self.work / cid / "adopted.json").read_text())
        except (OSError, ValueError):
            return
        have = {v["out"] for v in c["versions"]}
        for it in items:
            p = Path(it.get("out", ""))
            if str(p) in have or p.suffix.lower() != ".mp4" or not p.stem.endswith("-unchecked") or not p.is_file():
                continue
            k = len(c["versions"])
            subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(p), "-frames:v", "1", "-vf", "scale=480:-2",
                            str(self.work / cid / f"poster-{k}.jpg")], capture_output=True)
            c["versions"].append(dict(out=str(p), report=[], chosen=dict(c["chosen"]), at=time.time(), unchecked=True,
                                      how=str(it.get("how", ""))[:400]))

    def birds(self, q: str, cid: str) -> list[dict]:
        """eBird's names that start with, or hold, what the user typed: at most 8, the best first."""
        q = q.strip().lower()[:40]
        if len(q) < 2:
            return []
        N, names = self.bird_names()
        form = form_of((self.clips.get(cid) or {}).get("claude", {}).get("bird", ""))
        hits = []
        for sci, en, zh in names.birds:
            e = en.lower()
            rank = (0 if e.startswith(q) or zh.startswith(q) else 1 if f" {q}" in f" {e}" or q in zh or f" {q}" in f" {sci.lower()}"
                    else 2 if q in e.replace("-", " ") else None)
            if rank is not None:
                hits.append((rank, len(en), sci, N.show((sci, en, zh), form)))
        return [dict(sci=h[2], label=h[3]) for h in sorted(hits)[:8]]

    def exact(self, c: dict) -> dict | None:
        """The clip's frame in each photo, exactly as follow.py will take it (a burst), for the choices made now:
        cached by framing, shape and size; worked out in the background the first time (about 10 s)."""
        o, ch = c["offer"], c["chosen"]
        if o["kind"] != "burst" or not ch.get("framing"):
            return None
        pt = o.get("point") if ch["framing"] in ("still", "pan") else None      # placed where the user clicked
        key = f"{ch['framing']}-{ch.get('shape', '4:3').replace(':', 'x')}-{ch.get('size', '1440')}" + (
            f"-p{pt['k']}-{round(pt['x'] * 1e4)}-{round(pt['y'] * 1e4)}" if pt else "")
        d = self.work / c["id"] / "check" / "paths"
        f = d / f"{key}_path.json"
        rep = d / f"{key}.json"
        if f.exists() and rep.exists():
            try:
                return dict(path=json.loads(f.read_text()), report=json.loads(rep.read_text()))
            except ValueError:
                return None
        job = (c["id"], key)
        if job not in self.paths_busy:
            self.paths_busy.add(job)
            threading.Thread(target=self.work_out_path, args=(c, key, d), daemon=True).start()
        return None

    def work_out_path(self, c: dict, key: str, d: Path) -> None:
        import make as M
        ch = c["chosen"]
        OW, OH = M.size_of(ch.get("shape", "4:3"), int(ch.get("size", "1440")))
        mode = {"body": ["--body"], "still": ["--mode", "lock"], "pan": ["--mode", "pan"], "as-shot": ["--mode", "fixed"]}.get(
            ch["framing"], [])
        pt = c["offer"].get("point")
        if pt and ch["framing"] in ("still", "pan"):
            mode += ["--point", spot(pt), "--point-frame", str(pt["k"])]
        check = self.work / c["id"] / "check"
        with self.paths_lock:
            d.mkdir(exist_ok=True)
            r = subprocess.run(["sh", str(BC / "run.sh"), "follow.py", str(check / "seq" / "%04d.jpg"), "--boxes",
                                str(check / "boxes.json"), "--size", f"{OW}x{OH}", "--render", str(d / f"{key}.mp4"),
                                "--overwrite", "--path-only", *mode], capture_output=True, text=True, stdin=subprocess.DEVNULL)
            try:
                rep = json.loads(r.stdout[r.stdout.index("{"):])
                (d / f"{key}.json").write_text(json.dumps(rep))
            except ValueError:
                pass
        self.paths_busy.discard((c["id"], key))

    def pan_of(self, c: dict) -> bool | None:
        """With the camera's own pan chosen: whether its shake can be told from it (None: still being measured, about
        20 s). A burst, from the frame worked out on its photos; a video, measured once on frames in a row."""
        o, ch = c["offer"], c["chosen"]
        if ch.get("framing") != "pan":
            return True
        if o["kind"] == "burst":
            ex = self.exact(c)
            return None if ex is None else not ex["report"].get("pan_unmeasured")
        f = self.work / c["id"] / "check" / "pan.json"
        try:
            r = json.loads(f.read_text())
            return True if r.get("ok") is None else bool(r["ok"])     # not measured (an error): made, and the report says
        except (OSError, ValueError):
            pass
        job = (c["id"], "pan")
        if job not in self.paths_busy:
            self.paths_busy.add(job)
            threading.Thread(target=self.measure_pan, args=(c,), daemon=True).start()
        return None

    def measure_pan(self, c: dict) -> None:
        import _check
        check = self.work / c["id"] / "check"
        with self.paths_lock:
            try:
                r = _check.pan_measured(c["offer"], check)
            except Exception as e:                      # noqa: BLE001  (a measure that fails says so, never stops the page)
                r = dict(ok=None, error=str(e)[:200])
            (check / "pan.json").write_text(json.dumps(r))
        self.paths_busy.discard((c["id"], "pan"))

    def bird_names(self):
        if self.names is None:
            import names as N
            self.names = (N, N.Names(N.load()))
        return self.names

    # ---- what the page and the chat may do
    def act(self, cid: str, what: str, body: dict, by: str) -> tuple[int, str]:
        with self.lock:
            c = self.clips.get(cid)
            if c is None:
                return 404, "no such clip"
            st = c["status"]
            claude_only = what in ("told", "note", "suggest", "swap")
            if claude_only and by != "chat":
                return 403, "Claude's words come from Claude"
            if what == "set":
                if st in ("done", "stopped") and (by == "chat" or body.get("accept")):   # asked in the chat, or the AI's
                    c["status"] = st = "offered"                    # suggestion taken, after a version: the next one
                if st == "rechecking" and by == "chat" and body.get("key") != "shape":
                    st = "offered"          # asked while the check runs again: kept through it (carry), not refused
                if st not in ("offered",):
                    return 409, (f"clip {cid} is being made: stop it, or change it once it is done" if st in
                                 ("making", "queued") else f"clip {cid} is {st}: bench.py again {cid} first, then set")
                key, value = body.get("key"), body.get("value")
                sug = (c.get("suggest") or {}).get(key)
                if body.get("accept") and by == "page" and sug and str(sug["value"]) == str(value):
                    by = "suggest"
                shape_was = c["chosen"].get("shape")
                if not isinstance(key, str) or not set_one(c, key, value, by):
                    return 400, "not a choice this clip offers"
                if key == "shape" and c["chosen"].get("shape") != shape_was:     # its problems differ: the check again
                    c["status"], c["recheck"] = "rechecking", "shape"
                    threading.Thread(target=self.recheck, args=(cid,), daemon=True).start()
                c.setdefault("suggest", {}).pop(key, None)
                if c.get("error") in ("point", "shape"):
                    c["error"] = ""
                if by in ("page", "chat", "suggest") and key not in ("bird",):
                    c.setdefault("carry", {})[key] = [c["chosen"].get(key) if not re.fullmatch(r"p\d+", key) else value, by]
                if re.fullmatch(r"p\d+", key) and any(x.get("set", {}).get("ask") for x in c["problems"][int(key[1:])]["choices"]
                                                    if x["id"] == value):
                    ask = next(x["set"]["ask"] for x in c["problems"][int(key[1:])]["choices"] if x["id"] == value)
                    if ask == "converter":
                        c["status"] = "asked"
                        self.event("asked", cid, f"Clip {cid}: the user wants to install Adobe DNG Converter first: talk.md, "
                                   "Adobe DNG Converter.")
            elif what == "dismiss":
                c.setdefault("suggest", {}).pop(str(body.get("key")), None)
            elif what == "bird":
                N, names = self.bird_names()
                hit = next((i for i, b in enumerate(names.birds) if b[0] == body.get("sci")), None)
                if hit is None or st not in ("offered", "checked"):
                    return 400, "not a bird in eBird's list"
                sci, en, _ = names.birds[hit]
                old_en = ((c.get("bird_pick") or {}).get("en") or c["claude"].get("bird_en")
                          or english_of(c["claude"].get("bird", "")))
                label = N.show(names.birds[hit], form_of(c["claude"].get("bird", "")))
                c["bird_pick"] = dict(sci=sci, en=en, label=label)
                c["claude"] = dict(c["claude"], bird=label)
                out = Path(c.get("out_pick") or c["claude"]["out"])
                m = re.fullmatch(rf"(\d+)-{re.escape(N.slug(old_en))}-(.+)", out.stem) if old_en else None
                if m:
                    c["out_pick"] = str(out.with_name(f"{m[1]}-{N.slug(en)}-{m[2]}{out.suffix}"))
                self.event("note", cid, f"Clip {cid}: the user chose the bird on the page: {label} ({sci}); the clip will be "
                           f"saved as {Path(c.get('out_pick') or out).name}. Nothing to do unless they ask.")
            elif what == "start":
                if st not in ("offered", "skipped"):
                    return 409, f"clip {cid} is {st}"
                if blocked(c):
                    return 409, "something on the card waits for Claude"
                pan = self.pan_of(c)
                if pan is None:
                    return 409, "still measuring how the camera moved"
                if c["chosen"].get("ask_first") == "skip" or c["chosen"].get("skip") or (
                        pan is False and c["chosen"].get("shake", "skip") == "skip"):
                    c["status"] = "skipped"
                else:
                    c["status"], c["queued_at"], c["started_by"] = "queued", time.time(), by
                    c["error"] = ""
                    self.jobs.put(cid)
            elif what == "swap":                                # made frames Claude saw broken: the same, those held
                frames = body.get("frames")
                try:
                    origin = json.loads((self.work / cid / "frames.json").read_text()).get("origin") or []
                except (OSError, ValueError):
                    origin = []
                if st != "done":
                    return 409, f"clip {cid} is {st}: frames are held in a version made"
                if not (isinstance(frames, list) and frames and all(isinstance(f, int) and 0 <= f < len(origin)
                                                                    and origin[f] is not None for f in frames)):
                    return 400, "not made frames of the last version: the sheet names them 'made' or 'held'"
                c["chosen"] = dict(c["versions"][-1]["chosen"], hold=sorted(set(c["chosen"].get("hold") or []) | set(frames)))
                c["swap_why"] = str(body.get("why", "")).strip()[:1200]       # on the card with the version it makes
                c["status"], c["queued_at"], c["started_by"], c["error"] = "queued", time.time(), "chat", ""
                self.jobs.put(cid)
            elif what == "cancel":
                if st not in ("making", "queued"):
                    return 409, f"clip {cid} is {st}"
                c["status"], c["error"] = "offered", "stopped by you"
                if self.making == cid and self.proc and self.proc.poll() is None:
                    try:
                        os.killpg(self.proc.pid, signal.SIGTERM)    # make.py and every step it started
                    except OSError:
                        pass
                    c["cancelled"] = True
            elif what == "skip":
                if st != "offered":
                    return 409, f"clip {cid} is {st}"
                c["status"] = "skipped"
            elif what == "again":
                if st not in ("done", "stopped", "skipped"):
                    return 409, f"clip {cid} is {st}"
                c["status"] = "offered"
                if st == "skipped":
                    c["chosen"]["ask_first"] = "make"
                    c["chosen"].pop("skip", None)
            elif what == "finder":
                k = body.get("version")
                if not isinstance(k, int) or not 0 <= k < len(c["versions"]):
                    return 400, "no such version"
                subprocess.run(["open", "-R", c["versions"][k]["out"]], capture_output=True)
                return 200, "shown"
            elif what in ("told", "note"):
                text = str(body.get("text", "")).strip()[:1200]
                frame, at, prob = body.get("frame"), body.get("at"), body.get("problem")
                if not text or (frame is not None and not (isinstance(frame, int) and 1 <= frame <= len(frames_of(c, self.work)))) \
                        or (at is not None and not (isinstance(at, (int, float)) and at >= 0)) \
                        or (prob is not None and not (isinstance(prob, int) and 0 <= prob < len(c.get("problems", [])))):
                    return 400, "a note needs words, and a photo number, a time or a problem that exists"
                ver = len(c["versions"]) - 1 if (at is not None or what == "told") else None
                notes = [n for n in c.get("notes", []) if not (what == "told" and n.get("general") and n.get("version") == ver)
                         and not (prob is not None and n.get("problem") == prob)]
                notes.append(dict(text=text, frame=frame, at=at, version=ver, problem=prob,
                                  general=frame is None and at is None and prob is None, t=time.time()))
                c["notes"] = notes[-40:]
                if what == "note":
                    (c.get("asking") or {}).pop(f"why:{prob}" if prob is not None else "suggest", None)
                if frame is not None and frame - 1 in (c.get("marks") or []):      # answered: its mark has done its work
                    c["marks"] = [k for k in c["marks"] if k != frame - 1]
            elif what == "suggest":
                key, value, why = body.get("key"), body.get("value"), str(body.get("why", "")).strip()[:300]
                probe = dict(c, chosen=dict(c["chosen"]), by=dict(c["by"]))
                # after a version too, for the next one: refused there, Claude asked in the chat instead (TRIALS.md, 2026-12-11)
                if st not in ("offered", "checked", "done", "stopped", "skipped") or not isinstance(key, str) \
                        or not set_one(probe, key, value, "chat") or not why:
                    return 400, "a suggestion is a choice this clip offers, with why"
                c.setdefault("suggest", {})[key] = dict(value=value, why=why)
                (c.get("asking") or {}).pop("suggest", None)
            elif what == "ask":
                if self.listening() == "away":
                    return 409, "Claude is not listening: the conversation is closed or waiting"
                ask = body.get("what")
                if ask == "why" and isinstance(body.get("problem"), int) and 0 <= body["problem"] < len(c["problems"]):
                    p, i = c["problems"][body["problem"]], body["problem"]
                    text = (f"Clip {cid}: the user asks why: \"{problem_text(p, self.lang, c['offer'])}\". Answer on the page, under "
                            f"that problem, plainly, with what each choice costs: bench.py note {self.work / cid} --problem {i} \"...\". "
                            "One line in the chat.")
                elif ask == "suggest":
                    text = (f"Clip {cid}: the user asks for your suggestions. Look at the preview and the settings; for each change "
                            f"worth making, bench.py suggest {self.work / cid} KEY=VALUE \"why, from what you saw\" (at most 3). "
                            f"None worth making: bench.py note {self.work / cid} \"...\" saying so. One line in the chat.")
                else:
                    return 400, "not something the page asks Claude"
                c.setdefault("asking", {})["suggest" if ask == "suggest" else f"why:{body['problem']}"] = time.time()
                now = {"making": "being made now (pressed on the page)", "queued": "queued to be made", "done": "made",
                       "offered": "set up, not started"}.get(st, st)
                self.event("asked", cid, text + f" The clip is {now}: say nothing that assumes otherwise.")
            elif what == "mark":                       # the user points at photos; their words come in the chat
                k, on = body.get("frame"), bool(body.get("on"))
                if not (isinstance(k, int) and 0 <= k < len(frames_of(c, self.work))):
                    return 400, "a mark is on one of the photos or moments"
                marks = set(c.get("marks") or [])
                marks.add(k) if on else marks.discard(k)
                c["marks"] = sorted(marks)
            elif what == "unmark":
                c["marks"] = []
            elif what == "unpoint":                    # back to where the bird was found
                if st != "offered" or not (c.get("point") or c["offer"].get("point")):
                    return 400, "no bird picked to undo"
                c["point"] = None
                c["status"], c["recheck"] = "rechecking", "unpoint"
                threading.Thread(target=self.recheck, args=(cid,), daemon=True).start()
            elif what == "point":
                fr, o = frames_of(c, self.work), c["offer"]
                k, x, y = body.get("frame"), body.get("x"), body.get("y")
                SW, SH = o["size"]
                if st != "offered" or not (isinstance(k, int) and 0 <= k < len(fr)) \
                        or not all(isinstance(v, (int, float)) for v in (x, y)) or not (0 <= x <= SW and 0 <= y <= SH):
                    return 400, "a point is a place in one of the photos or moments"
                at = (o.get("times") or [0] * len(fr))[k] if o["kind"] == "video" else (o.get("names") or [""] * len(fr))[k]
                c["point"] = dict(x=round(x / SW, 4), y=round(y / SH, 4), at=at, k=k)
                c["status"], c["recheck"] = "rechecking", "point"
                threading.Thread(target=self.recheck, args=(cid,), daemon=True).start()
            else:
                return 404, "no such action"
            self.save(cid)
            return 200, c["status"]

    # ---- making, one clip at a time; a point given on the page is checked again first
    def worker(self) -> None:
        while True:
            cid = self.jobs.get()
            with self.lock:
                c = self.clips.get(cid)
                if c is None or c["status"] != "queued":
                    continue
                c["status"], self.making = "making", cid
                c["made_from"], c["cancelled"] = time.time(), False
                flags = flags_of(c)
                out_path = c.get("out_pick") or c["claude"]["out"]
                cmd = ["sh", str(BC / "run.sh"), "make.py", c["offer"]["source"], *flags, "-o", out_path,
                       "--work", str(self.work / cid), "--lang", self.lang]
                snapshot = dict(c["chosen"])
                (self.work / cid / "progress.json").unlink(missing_ok=True)
                self.save(cid)
            env = {**os.environ, "BIRD2CLIP_BENCH": "1"}
            self.proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env,
                                         stdin=subprocess.DEVNULL, start_new_session=True)
            out, _ = self.proc.communicate()
            code = self.proc.returncode
            with self.lock:
                self.making, self.proc = None, None
                why_swap = c.pop("swap_why", None)
                if c.get("cancelled"):
                    folder = Path(out_path).parent       # a stop halfway: no half-written clip is left
                    for part in folder.glob(f".{Path(out_path).stem}*.part.mp4"):
                        part.unlink(missing_ok=True)
                    self.save(cid)
                    continue
                lines = [l for l in out.splitlines() if l.strip()]
                done = next((l for l in lines if l.startswith("Done: ")), None)
                if code == 0 and done:
                    path = done[6:].split(" — ")[0]
                    k = len(c["versions"])
                    poster = self.work / cid / "poster.jpg"
                    if poster.exists():
                        shutil.copy(poster, self.work / cid / f"poster-{k}.jpg")
                    if (self.work / cid / "frames.json").exists():
                        shutil.copy(self.work / cid / "frames.json", self.work / cid / f"frames-{k}.json")
                    report = [l for l in lines if re.match(r"^(Done|Steps|Settings|Check|Lock|Follow|Look|Made frames|Notes|Failed checks"
                                                         r"|Saved as|Time):", l)]
                    c["versions"].append(dict(out=path, report=report, chosen=snapshot, at=time.time(), flags=flags))
                    if why_swap:
                        c["notes"] = (c.get("notes", []) + [dict(text=why_swap, frame=None, at=None, version=k,
                                                                  problem=None, general=True, t=time.time())])[-40:]
                    c["status"] = "done"
                    if os.environ.get("BIRD2CLIP_QUIET") != "1":
                        subprocess.run(["open", "-R", path], capture_output=True)
                    self.event("done", cid, f"Clip {cid} done (started {'on the page' if c.get('started_by') == 'page' else 'from the chat'}"
                               f", version {k + 1}; already shown in Finder):\n" + "\n".join(report))
                else:
                    err = next((l for l in reversed(lines) if l.startswith("error:")), lines[-1] if lines else "no message")
                    c["status"], c["error"] = "stopped", err
                    self.event("stopped", cid, f"Clip {cid} stopped: {err}")
                self.save(cid)

    def recheck(self, cid: str) -> None:
        """The check again, for the shape chosen and from the point the user clicked on the bird, so its
        problems (the room to hold it steady, wings wider than the frame) are measured for what will be
        made: the osprey of the fresh-account test was checked at 4:3 and set at 9:16, and its frame was
        narrower than its wings with nothing said (TRIALS.md, 2026-12-11). The user's choices stay."""
        with self.lock:
            c = self.clips.get(cid)
            if c is None or c["status"] != "rechecking":
                return
            o, ch = c["offer"], c["chosen"]
            p = c["point"] if "point" in c else o.get("point")     # None: the pick undone
            cmd = ["sh", str(BC / "run.sh"), "make.py", o["source"], "--check", "--work", str(self.work / cid), "--no-page",
                   "--lang", self.lang, "--shape", ch.get("shape", "4:3")]
            if p:
                cmd += ["--point", f"{p['x']:.4f},{p['y']:.4f}", "--point-at", f"{p['at']:g}" if o["kind"] == "video" else str(p["at"])]
            elif c.get("bird0"):                        # where Claude put the bird, kept when the shape changes or a pick is undone
                cmd += ["--bird", c["bird0"]]
            cmd += {True: ["--flying"], False: ["--perched"]}.get(o.get("flying"), [])   # as first checked: a video neither
            if o["kind"] == "burst":
                cmd += ["--first", o["first"], "--last", o["last"]]
            for k, flag in (("t0", "--from"), ("t1", "--to")):          # the same moments as the first check
                if o.get(k) is not None:
                    cmd += [flag, f"{o[k]:g}"]
            c["carry"] = {**c.get("carry", {}), **{k: [v, c["by"].get(k)] for k, v in ch.items()
                                                    if c["by"].get(k) in ("page", "chat", "suggest")}}
            self.save(cid)
        r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        with self.lock:
            if r.returncode == 0:
                cl = self.work / cid / "claude.json"
                os.utime(cl)                            # Claude's part still holds: the next scan applies it to the new check
                c["status"] = "offered"
                self.save(cid)
                self.scan()
                if c.get("recheck") == "point":
                    hit = ((self.clips.get(cid) or c)["offer"].get("point") or {}).get("hit")
                    self.event("note", cid, f"Clip {cid}: the user clicked on the bird on the page ({p['x']:.2f},{p['y']:.2f} of "
                               f"{'the moment at ' + format(p['at'], 'g') + ' s' if o['kind'] == 'video' else 'photo ' + str(p['k'] + 1)}),"
                               " and it was checked again from there" + (
                                   ": the bird found there is the one the clip is set from" if hit else
                                   ": no bird was recognised there, so held still or the camera's pan is set from the place "
                                   "clicked, and following waits for a click in another photo (the page says so)")
                               + ". Nothing to do unless they ask.")
            else:                                       # the page says so in plain words; the log keeps why
                c["status"], c["error"] = "offered", c.get("recheck", "point")
                (self.work / cid / "recheck.log").write_text(r.stdout + r.stderr)
                self.save(cid)

    def view_of(self, c: dict, queued: list[str]) -> dict:
        """One clip as the page draws it; a clip that can't be drawn shows as such, never the whole page gone."""
        try:
            return clip_view(c, self.lang, self.making, queued, self.work, self)
        except Exception:                               # noqa: BLE001
            import traceback
            with (self.work / "bench.log").open("a") as f:
                f.write(f"clip {c.get('id')}: {traceback.format_exc()}\n")
            U = UI[self.lang]
            return dict(id=c["id"], status="stopped", kind=c["offer"]["kind"], title=U["clip"].format(n=c["id"]), bird="", facts="",
                        size=c["offer"].get("size", [1, 1]), fps=1, frames=[], nframes=0, point=None, versions=[], notes=[],
                        thumb=None, stage=0, state=U["st_stopped"], now=U["now_broken"], bad=True, crops=None)

    def snapshot(self) -> dict:
        self.scan()
        with self.lock:
            order = sorted(self.clips.values(), key=lambda c: c.get("started", 0))
            queued = [c["id"] for c in order if c["status"] == "queued"]
            clips = [self.view_of(c, queued) for c in order]
            making = next((c for c in clips if c["status"] == "making"), None)
            try:
                ai = (self.work / "bench-ai.txt").read_text().strip()[:60]
            except OSError:
                ai = ""
            out = dict(lang=self.lang, ui=UI[self.lang], clips=clips, listening=self.listening(), ai=ai,
                       job=dict(id=making["id"], title=making["title"], fraction=making["job"]["fraction"],
                                left=making["job"]["left"]) if making and making.get("job") else None)
            out["v"] = hashlib.sha1(json.dumps(out, sort_keys=True).encode()).hexdigest()[:12]
            return out


def relevant(p: dict, c: dict) -> bool:
    """Whether a problem bears on the framing chosen now: following, the frame keeping up; held still, where the frame
    is set and its room. The rest always."""
    fr = (c.get("chosen") or {}).get("framing")
    if p["kind"] in ("room", "pick_missed"):
        return fr in ("follow", "body")
    if p["kind"] in ("video_room", "ref_moved", "no_bird"):
        return fr == "still"
    return True


def blocked(c: dict) -> bool:
    return c["status"] in ("asked", "rechecking") or any(p.get("blocks") and relevant(p, c) for p in c.get("problems", []))


def form_of(label: str) -> str:
    """The name languages the user reads, from the name Claude gave: 食螺鸢（Snail Kite）, Snail Kite (食螺鸢), Snail Kite."""
    if re.match(r"[\u4e00-\u9fff]", label or ""):
        return "zh+en"
    return "en+zh" if re.search(r"[\u4e00-\u9fff]", label or "") else "en"


# ---------------------------------------------------------------- the page: an editing tool, not a chat

def esc(s) -> str:
    return html.escape(str(s))


def problem_text(p: dict, lang: str, o: dict) -> str:
    k = p["kind"]
    W = lambda key, **kw: w(lang, key, **kw)  # noqa: E731
    if k == "edge":
        return W("edge" if o["kind"] == "burst" else "edge_v", at=p["at"], where=W(p["where"]))
    if k == "edge_middle":
        return W("edge_mid_v", at=p["at"])
    if k == "missing":
        return W("missing_mid" if p["where"] == "middle" else "missing", at=p["at"], where=W(p["where"]) if p["where"] != "middle" else "")
    if k == "video_missing":
        return W("video_missing", found=p["found"], of=p["of"])
    if k == "wide":
        return W("wide", n=p["n"])
    if k == "room":
        return W("room", pinned=p["pinned"], of=p["of"], unit=W("photos" if o["kind"] == "burst" else "moments"))
    if k == "several":
        return W("several")
    if k == "video_room":
        return W("vroom", size=p["size"], fits=p["fits"]) if p["fits"] else W("vroom_none")
    if k == "ref_moved":
        return W("ref_moved", at=p["at"], found=p["found"])
    if k == "no_bird":
        return W("no_bird", at=p["at"])
    if k == "pick_missed":
        return W("pick_missed")
    if k == "converter":
        return W("converter")
    if k == "cannot":
        return W(f"cannot_{p['key']}", why=p["why"])
    return k


def choice_text(p: dict, cid: str, lang: str, o: dict) -> str:
    k = p["kind"]
    W = lambda key, **kw: w(lang, key, **kw)  # noqa: E731
    n = p.get("n", 1)
    if k == "cannot":                                          # the setting's own option, as it reads below
        return option_text(p["key"], AI_FRAMES[p["key"]][0 if cid == "without" else 1], lang, o)
    if k in ("edge", "missing"):
        if cid == "leave":
            return W(f"leave_{p['where']}" + (("1" if n == 1 else "") if o["kind"] == "burst" else "_v"), n=n)
        return W("keep", them=W("it" if n == 1 else "them_")).strip()
    return {("wide", "make"): W("w_make"), ("wide", "skip"): W("skip"),
            ("room", "body"): W("r_body", tips=p.get("tips")) if p.get("tips") else W("r_body0"),
            ("room", "whole"): W("r_whole"), ("room", "skip"): W("skip"), ("several", "pan"): W("s_pan"),
            ("several", "follow"): W("s_follow"),
            ("video_room", "smaller"): W("v_smaller", fits=p.get("fits")),
            ("video_room", "keep"): W("v_keep", size=p.get("size"), at=p.get("at")),
            ("video_room", "pan"): W("s_pan"), ("video_room", "follow"): LABELS[lang]["framing"][1]["follow"],
            ("ref_moved", "there"): W("r_there", found=p.get("found")), ("ref_moved", "point"): W("r_point"),
            ("converter", "jpeg"): W("c_jpeg"), ("converter", "install"): W("c_install")}.get((k, cid), cid)


def option_text(key: str, opt: str, lang: str, o: dict) -> str:
    return LABELS[lang][key][1][opt].format(missed=o.get("missed", 0), fps=f"{o.get('fps', 0):g}")


def made_with(chosen: dict, c: dict, lang: str) -> str:
    probe = dict(c, chosen=chosen)
    sep = "：" if lang == "zh" else ": "
    return " · ".join(f"{LABELS[lang][k][0]}{sep}{option_text(k, chosen[k], lang, c['offer'])}"
                                                   for k in SETTINGS if k in chosen and shown(k, probe))


# The page's own words: short, as a tool's controls are; the whole phrase of the chosen one shows below it.
UI = {
    "en": dict(
        clips="Clips", empty="Send photos or a video to the AI in the chat. Each clip opens here.",
        reviewing="The AI is looking at the preview…", asked="Waiting for the AI's answer in the chat",
        issues="Found in the quick look", framing="Framing", picture="Picture", motion="Frames and slow motion", output="Output",
        bird="Bird", make="Make clip", skip_make="Skip", remake="Change settings and remake",
        make_anyway="Make anyway", left="{t} left", time="About {t}", finder="Show in Finder",
        notes="AI", approx="Frame (rough)", crop="Frame", real="Real frame", made="AI fill", repeat="Repeated frame",
        show_crop="Show frame", show_boxes="Show detection box", cut_l="red line: part of the bird outside the photo", nf_l="grey line: the bird not found",
        why_held="the AI fill came out broken, so the real frame beside it is shown again",
        why_repeat="a frame the camera skipped, left as it is: the one before is shown again",
        gap="{n} skipped", out="Left out", cut="Cut by the edge", notfound="Not found",
        gone="This page has stopped. Send the AI the next photos or video in the chat, and it opens a new one.",
        made_with="Made with", none_found="Checked beforehand: no problems found.", last="your last choice",
        src_clean="Clean photos, and the bird needs little brightening: the camera's JPEGs are sharper",
        src_noise="Noisy photos: RAW, with AI noise reduction, is cleaner",
        src_dark="The bird needs a lot of brightening: RAW keeps its dark tones clean",
        chat="from the chat", photo="Photo {n}", clip="Clip {n}", source="Photos", result="Clip", queued_after="after clip {n}",
        facts_b="{n} photos · {fps} fps · {shot}", facts_v="{s} s · {fps} fps · {shot}",
        listening="AI online", busy="AI busy", away="AI offline · check the chat",
        listening_t="The AI hears what you ask on this page.", busy_t="The AI is doing something else. What you ask waits for it.",
        away_t="The AI can't hear this page: it is most likely waiting for you to allow something in the chat, or the chat is closed.",
        say_hint="Anything else: tell the AI in the chat.", start_here="Set as start", end_here="Set as end", all_frames="Select all",
        point="Pick the bird", pointing="Click on the bird in the photo (Esc: cancel)", clicked="You picked here",
        ask_why="Why?", ask_suggest="Ask AI for suggestions", suggested="AI suggests",
        take="Take it", dismiss="No", by_suggest="AI's suggestion", notes_title="AI's notes", stop="Stop",
        unchecked="unchecked", unchecked_note="This version is a one-off, not checked: please look closely.",
        unseen="The AI hasn't looked at this version: the automatic checks all ran, but the AI didn't look it over afterwards.",
        seeing="The AI is looking at this version…",
        change_bird="Change bird name…", search_bird="Type a bird's name",
        no_match="Not in eBird's list: ask the AI in the chat.", at_time="{t} s",
        whole_all="the whole bird in every frame", whole_some="the whole bird in {a} of {b} photos", in_picture="In the picture: ",
        st_check="Check", st_set="Set up", st_make="Make", st_done="Clip", st_stopped="Stopped", st_skipped="Skipped",
        now="Now: ", now_check="checking, about a minute", now_review="checked, and the AI is looking at the preview",
        now_recheck="checking again from where you picked, a few seconds", now_point="pick the bird in the photo first",
        now_recheck_shape="checking again for the new shape, a few seconds",
        now_recheck_auto="checking again from where the bird was found, a few seconds",
        mark="Mark", marked_n="{n} marked", clear_marks="Clear marks", colon=": ", chosen_bird="Your bird",
        now_pick_again="no bird recognised where you clicked: pick it in a photo where it shows more clearly, or undo the pick",
        mark_hint="After marking, tell the AI in the chat what to do with them",
        pick_prompt="Click on the bird", undo_pick="Undo pick", older_notes="{n} earlier", fewer_notes="Show less", answering="The AI is answering…",
        answer="AI's answer", not_in_clip="This photo is not in this version",
        now_recheck_shape_failed="checking again for the new shape didn't work: choose the shape again",
        now_wait_ai="waiting for the AI's answer", now_measure="measuring how the camera moved, a few seconds",
        now_skip="by default this one isn't made: press “Skip” below, or choose “Make anyway” on the right",
        now_skip_shake="the shake can't be taken out, so by default it isn't made: “Skip” below, or “Make as shot” on the right, or another camera framing",
        now_set="choose the settings, then press “Make clip” below", now_stopped_you="stopped. Change what you like, then press “Make clip”",
        now_set_clicked="the frame is set from where you picked the bird, for the whole clip. Choose the rest, then press “Make clip” below",
        now_queued="queued, after clip {n}", now_making="making ({i}/{n}): {step}",
        now_stopped="stopped: something went wrong, and the AI explains in the chat what to do", now_starting="starting…",
        now_recheck_failed="checking again from where you picked didn't work: pick another spot on the bird",
        now_broken="this clip can't be shown: tell the AI in the chat",
        locked_making="While it is being made, the settings stay as they are: to change one, press Stop first.",
        locked_done="The settings this version was made with. To change them: “Change settings and remake” below.",
        now_done="made: it plays in the middle. To change it: “Change settings and remake”",
        now_skipped="skipped, not made. To make it: “Make anyway” below",
    ),
    "zh": dict(
        clips="片段", empty="在对话中把照片或视频发给 AI 后，每段视频会显示在这里。",
        reviewing="AI 在看预览图……", asked="等 AI 在对话里回你",
        issues="预检发现的问题", framing="构图", picture="画面", motion="补帧与慢动作", output="输出",
        bird="鸟", make="制作", skip_make="跳过", remake="修改设置，重新制作",
        make_anyway="仍然制作", left="剩余 {t}", time="约 {t}", finder="在 Finder（访达）里显示",
        notes="AI", approx="取景框（大致）", crop="取景框", real="原帧", made="AI 补帧", repeat="重复帧",
        show_crop="显示取景框", show_boxes="显示识别框", cut_l="红线：鸟的部分超出照片边缘", nf_l="灰线：未识别到鸟",
        why_held="AI 补帧出错，已换回相邻原帧", why_repeat="漏拍的帧设为保持原样，用上一帧补位",
        gap="漏拍 {n} 帧", out="去掉", cut="超出边缘", notfound="未识别到鸟",
        gone="这个页面已经停了。在对话里把下一组照片或视频发给 AI，它会再开一个。",
        made_with="设置", none_found="已提前检查，未发现问题。", last="你上次的选择",
        src_clean="照片噪点少，鸟无需大幅提亮：机内 JPEG 更清晰",
        src_noise="照片噪点较多：RAW 经 AI 降噪，画面更干净",
        src_dark="鸟需要大幅提亮：RAW 的暗部更干净",
        chat="对话里改的", photo="第 {n} 张", clip="第 {n} 条", source="照片", result="成片", queued_after="等第 {n} 条",
        facts_b="{n} 张 · 每秒 {fps} 张 · {shot}", facts_v="{s} 秒 · 每秒 {fps} 帧 · {shot}",
        listening="AI 在线", busy="AI 在忙", away="AI 离线 · 请查看对话",
        listening_t="你在网页上问 AI，它马上能听到。", busy_t="AI 正在处理其他事。你的提问会排队，处理完后再回答。",
        away_t="AI 听不到网页了：多半是在对话里等你点确认，或者对话已经关了。",
        say_hint="想要别的：在对话里跟 AI 说。", start_here="设为起点", end_here="设为终点", all_frames="全选",
        point="点选鸟的位置", pointing="在大图上点选鸟（Esc 取消）", clicked="你点选的位置",
        ask_why="为什么？", ask_suggest="请 AI 建议设置", suggested="AI 建议",
        take="采用", dismiss="不用", by_suggest="AI 建议的", notes_title="AI 的批注", stop="停止",
        unchecked="未检查", unchecked_note="这一版是临时做的，没有经过检查，请你仔细看。",
        unseen="AI 尚未查看此版本：自动检查已全部完成。", seeing="AI 正在查看此版本……",
        change_bird="改鸟名…", search_bird="输入鸟名",
        no_match="eBird 里没有：在对话里问 AI。", at_time="{t} 秒",
        whole_all="每一帧鸟都完整入镜", whole_some="{b} 张中有 {a} 张鸟完整入镜", in_picture="画面：",
        st_check="检查", st_set="选设置", st_make="制作", st_done="成片", st_stopped="已停止", st_skipped="已跳过",
        now="现在：", now_check="正在检查，约 1 分钟", now_review="检查完成，AI 正在查看预览图",
        now_recheck="从你点选的位置重新检查，十几秒", now_point="先在大图上点选鸟",
        now_recheck_shape="正在按新的画幅重新检查，约十几秒",
        now_recheck_auto="正在按自动识别的位置重新检查，约十几秒",
        mark="标记", marked_n="已标记 {n} 张", clear_marks="清除标记", colon="：", chosen_bird="你选的鸟",
        now_pick_again="你点选的位置没有认出鸟：请换一张鸟更清楚的照片再点选，或撤销点选",
        mark_hint="标记后，可在对话中说明需要如何处理",
        pick_prompt="点击照片中的鸟", undo_pick="撤销点选", older_notes="之前的 {n} 条", fewer_notes="收起", answering="AI 正在回答…",
        answer="AI 的回答", not_in_clip="这张照片不在此版成片中",
        now_recheck_shape_failed="按新的画幅检查未成功：请重新选择画幅",
        now_wait_ai="等 AI 回答", now_measure="正在量镜头是怎么动的，十几秒",
        now_skip="此组默认不制作：请按右下角“跳过”。如需制作，请在右侧选择“仍然制作”",
        now_skip_shake="无法去除手抖，默认不制作：请按右下角“跳过”。如需制作，请在右侧选择“按原片制作”，或改用其他镜头",
        now_set="选择设置后，按右下角“制作”", now_stopped_you="已停止。修改设置后，再按右下角“制作”",
        now_set_clicked="已按你点选的位置重新取景，适用于整段。选择其余设置后，按右下角“制作”",
        now_queued="排队中，等第 {n} 条完成", now_making="正在制作（{i}/{n}）：{step}",
        now_stopped="已停止：出了问题，AI 会在对话里说明处理办法", now_starting="开始制作……",
        now_recheck_failed="从你点选的位置检查没成功：在鸟身上换个地方再点选一次",
        now_broken="此条无法显示：请在对话中告诉 AI",
        locked_making="制作中，暂时无法修改设置。如需修改，请先按“停止”。",
        locked_done="以下是此版本使用的设置。如需修改，请按下方“修改设置，重新制作”。",
        now_done="已完成，可在中间播放。如需修改，请按“修改设置，重新制作”",
        now_skipped="已跳过，未制作。如需制作，请按右下角“仍然制作”",
    ),
}
# each control's title and its options' short labels; LABELS holds the whole phrase, shown below it
SHORT = {
    "en": dict(
        framing=("Camera", {"follow": "Follow", "body": "Bird centred", "still": "Tripod", "pan": "Your pan"}),
        shape=("Shape", {"4:3": "4:3", "3:4": "3:4", "9:16": "9:16"}), size=("Resolution", {"1440": "1440p", "1080": "1080p"}),
        source=("Source", {"raw": "RAW", "jpeg": "In-camera JPEG"}),
        denoise=("Noise reduction", {"raw-lighter": "Low", "raw": "Standard", "raw-stronger": "High"}),
        dark=("Dark bird brightening", {"off": "Off", "softer": "Low", "on": "Standard"}),
        saturation=("Saturation", {"off": "Off", "low": "Low", "on": "Standard", "high": "High"}),
        contrast=("Contrast", {"off": "Off", "low": "Low", "auto": "Standard", "high": "High"}),
        fill=("Skipped frames", {"ai": "AI fill", "as-shot": "As they are"}),
        smooth=("Frame rate", {"ai": "30 fps by AI", "as-shot": "As shot"}),
        slow=("Slow motion", {"off": "Off", "2": "2x"}), judge=("AI frame check", {"on": "On", "off": "Off"}),
        sound=("Sound", {"off": "Off", "on": "Kept"}), place=("Place and time", {"off": "Removed", "on": "Kept"}),
    ),
    "zh": dict(
        framing=("镜头", {"follow": "跟拍", "body": "鸟居中", "still": "三脚架", "pan": "保留运镜"}),
        shape=("画幅", {"4:3": "4:3 横版", "3:4": "3:4 竖版", "9:16": "9:16 竖屏"}), size=("分辨率", {"1440": "1440p", "1080": "1080p"}),
        source=("图像来源", {"raw": "RAW", "jpeg": "机内 JPEG"}),
        denoise=("降噪", {"raw-lighter": "弱", "raw": "标准", "raw-stronger": "强"}),
        dark=("深色的鸟提亮", {"off": "关", "softer": "弱", "on": "标准"}),
        saturation=("饱和度", {"off": "关", "low": "低", "on": "标准", "high": "高"}),
        contrast=("对比度", {"off": "关", "low": "低", "auto": "标准", "high": "高"}),
        fill=("漏拍的帧", {"ai": "AI 补帧", "as-shot": "保持原样"}),
        smooth=("帧率", {"ai": "AI 补到 30 帧/秒", "as-shot": "保持原帧率"}),
        slow=("慢动作", {"off": "关", "2": "2 倍"}), judge=("补帧检查", {"on": "开", "off": "关"}),
        sound=("声音", {"off": "静音", "on": "保留"}), place=("地点和时间", {"off": "去除", "on": "保留"}),
    ),
}
# what each problem is called on a control, and its choices
ISSUE = {
    "en": dict(edge="Part of the bird outside the photo", missing="The bird isn't found", edge_middle="Part of the bird outside the picture",
               video_missing="The bird isn't found at some moments", wide="Wings wider than the frame",
               room="The frame can't keep up with the bird", several="Several birds in the picture", video_room="At {size}p the picture isn't steady",
               video_room_none="The camera moves too much: the picture isn't steady", ref_moved="No bird where the frame is set",
               no_bird="No bird where the frame is set", converter="These RAWs need Adobe DNG Converter",
               pick_missed="No bird recognised in this photo", pick_missed_d="Pick it in a photo where it shows more clearly, or undo the pick",
               at_b="Photo {at}, at the {where}", at_v="{at}, at the {where}", start="start", end="end", middle="middle",
               mid_v="{at}, in the middle: kept, as cutting it out would make a jump", found_of="Found at {found} of {of} moments",
               wide_d="A wing tip cut in {n} photos", room_d="The bird off centre in {pinned} of {of} {unit}",
               several_d="The frame may jump from one to another", vroom_d="{fits}p stays steady",
               ref_d="Found at {found}", no_bird_d="Pick the bird in the photo", converter_d="Adobe's free converter",
               leave="Leave out", keep="Keep", make="Make anyway", skip="Skip", body="Bird centred", whole="Whole bird",
               pan="Your pan", follow="Follow one", there="Set it at {found}", point="I'll pick it",
               jpeg="In-camera JPEGs", install="Install it first", keep_size="{size}p (not steady at {at} s)",
               cannot_smooth="AI can't smooth this burst", cannot_fill="AI can't fill the skipped frames",
               cannot_slow="AI can't make slow motion here", without="Without AI frames", anyway="Try anyway"),
    "zh": dict(edge="鸟的部分超出照片边缘", missing="未识别到鸟", edge_middle="鸟的部分超出画面", video_missing="部分时刻未识别到鸟",
               wide="翅膀比画面还宽", room="取景框跟不上鸟", several="画面中有多只鸟", video_room="分辨率 {size}p 时画面不稳定",
               video_room_none="相机晃动过大，画面不稳定", ref_moved="确定取景的时刻未识别到鸟", no_bird="确定取景的时刻未识别到鸟",
               pick_missed="这张照片上没认出鸟", pick_missed_d="请换一张鸟更清楚的照片再点选，或撤销点选",
               converter="这台相机的 RAW 要先装 Adobe DNG Converter",
               at_b="第 {at} 张，在{where}", at_v="{at}，在{where}", start="开头", end="结尾", middle="中间",
               mid_v="{at}，在中间：保留，剪掉会跳", found_of="{of} 个时刻里找到 {found} 个",
               wide_d="有 {n} 张会裁掉翅尖", room_d="{of} {unit}里有 {pinned} {unit}偏到一边", several_d="取景框可能从一只跳到另一只",
               vroom_d="{fits}p 可保持稳定", ref_d="{found} 找到了", no_bird_d="在大图上点选鸟",
               converter_d="Adobe 的免费工具", leave="去掉", keep="保留", make="仍然制作", skip="跳过", body="鸟居中",
               whole="整只鸟", pan="保留运镜", follow="跟拍一只", there="从 {found} 开始", point="我来点选",
               jpeg="机内 JPEG", install="先装", keep_size="{size}p（{at} 秒不稳定）",
               cannot_smooth="此组无法用 AI 补帧", cannot_fill="漏拍的帧无法用 AI 补齐", cannot_slow="此组无法用 AI 做慢动作",
               without="不用 AI 补帧", anyway="仍然尝试"),
}


def frames_of(c: dict, work: Path) -> list[dict]:
    """Every frame the check looked at: its time, the bird's box, and what the clip does with it."""
    o, ch = c["offer"], c["chosen"]
    d = work / c["id"] / "check"
    try:
        boxes = json.loads((d / "boxes.json").read_text())["boxes"]
    except (OSError, ValueError, KeyError):
        boxes = []
    n = len(sorted((d / "seq").glob("*.jpg"))) if (d / "seq").is_dir() else 0
    times = o.get("times") or [0.0] * n
    from _check import cut
    names, out = o.get("names") or [], []
    first = names.index(ch.get("first") or o.get("first")) if names and (ch.get("first") or o.get("first")) in names else 0
    last = names.index(ch.get("last") or o.get("last")) if names and (ch.get("last") or o.get("last")) in names else n - 1
    for k in range(n):
        b = boxes[k] if k < len(boxes) else None
        gap = max(0, round((times[k] - times[k - 1]) * o["fps"]) - 1) if o["kind"] == "burst" and 0 < k < len(times) else 0
        t = times[k] if k < len(times) else 0
        if o["kind"] == "video":
            a_, b_ = ch.get("from", o.get("t0")), ch.get("to", o.get("t1"))
            left_out = (a_ is not None and t < a_) or (b_ is not None and t > b_)
        else:
            left_out = not first <= k <= last
        out.append(dict(label=str(k + 1) if o["kind"] == "burst" else f"{int(t // 60)}:{t % 60:04.1f}", t=t,
                        name=names[k] if k < len(names) else None, box=b, cut=bool(b and cut(b)), gap=gap, out=left_out))
    return out


def crops_of(c: dict, frames: list[dict]) -> list:
    """Roughly where the clip's frame sits in each photo, for the choices made: the window follow.py
    takes for a bird this size, on the bird (held still: where it sits mostly); as shot, the middle."""
    import statistics
    import make as M
    from _check import window
    o, ch = c["offer"], c["chosen"]
    SW, SH = o["size"]
    OW, OH = M.size_of(ch.get("shape", "4:3"), int(ch.get("size", "1440")))
    fr, n = ch.get("framing", "follow"), len(frames)
    found = [(k, f["box"]) for k, f in enumerate(frames) if f["box"]]

    def rect(cx: float, cy: float, W: float, H: float) -> list:
        W, H = min(W, SW), min(H, SH)
        x0, y0 = min(max(cx - W / 2, 0), SW - W), min(max(cy - H / 2, 0), SH - H)
        return [round(x0 / SW, 4), round(y0 / SH, 4), round((x0 + W) / SW, 4), round((y0 + H) / SH, 4)]

    pt = o.get("point")
    if fr in ("as-shot", "pan") or not found:              # the camera's own movement: its window where the user clicked
        W = min(SW, SH * OW / OH) * (0.9 if fr == "pan" else 1)
        cx, cy = (pt["x"] * SW, pt["y"] * SH) if pt and fr in ("as-shot", "pan") else (SW / 2, SH / 2)
        return [rect(cx, cy, W, W * OH / OW)] * n
    if o["kind"] == "video" and fr == "still":
        W, H = OW, OH                                   # a held-still video: its window in the video's own pixels
    else:
        W, H = window(statistics.median((b[2] - b[0]) * SW for _, b in found), SW, SH, OW, OH)
    room = next((p for p in c["problems"] if p["kind"] == "room" and p.get("smaller")), None)
    if fr == "body" and room:
        W, H = (float(v) for v in room["smaller"].split("x"))
    centre = [None] * n
    for k in range(n):
        j, b = min(found, key=lambda kb: abs(kb[0] - k))
        centre[k] = ((b[0] + b[2]) / 2 * SW, (b[1] + b[3]) / 2 * SH)
    if fr == "still":
        if o.get("bird"):
            centre = [tuple(float(v) for v in o["bird"].split(","))] * n
        elif pt:
            centre = [(pt["x"] * SW, pt["y"] * SH)] * n
        else:
            centre = [(statistics.median(x for x, _ in centre), statistics.median(y for _, y in centre))] * n
    return [rect(x, y, W, H) for x, y in centre]


def control(key: str, c: dict, lang: str, locked: bool, title_key: str | None = None) -> dict:
    """One setting as the page shows it: short labels, the chosen one's whole phrase, why one is not offered."""
    o, ch = c["offer"], c["chosen"]
    title, labels = SHORT[lang][title_key or key]
    by = c["by"].get(key)
    row = dict(key=key, title=title, mark={"last": UI[lang]["last"], "chat": UI[lang]["chat"], "suggest": UI[lang]["by_suggest"]}.get(by, ""),
               mark_kind=by or "", locked=locked, options=[])
    sug = (c.get("suggest") or {}).get(key)
    if sug and key == "picture":                     # on the row it changes: the source for JPEGs, else the noise reduction
        here = "source" if sug["value"] == "jpeg" or c["chosen"].get("picture") == "jpeg" else "denoise"
        sug = sug if here == title_key else None
    if sug and (not locked or c["status"] in ("done", "stopped", "skipped")):     # after a clip: for the next version
        sk = ("source" if sug["value"] in ("jpeg", "raw") and title_key == "source" else "denoise") if key == "picture" else key
        lab = SHORT[lang][sk][1].get(str(sug["value"]), str(sug["value"]))
        row["suggest"] = dict(label=lab, why=sug["why"], key=key, value=sug["value"])
    if title_key in ("source", "denoise"):
        pic = ch.get("picture", "raw")
        if title_key == "source":
            vals = [("raw" if pic == "jpeg" else pic, "raw", pic != "jpeg"), ("jpeg", "jpeg", pic == "jpeg")]
        else:
            vals = [(v, v, pic == v) for v in ("raw-lighter", "raw", "raw-stronger")]
        for value, lab, on in vals:
            why = why_not("picture", value, c)
            row["options"].append(dict(label=labels[lab], key="picture", value=value, on=on,
                                       why=w(lang, why) if why else None,
                                       off=title_key == "denoise" and pic == "jpeg"))
        row["hint"] = option_text("picture", pic, lang, o) if (title_key == "denoise") == (pic != "jpeg") else ""
        ex = o.get("exposure") or {}
        if title_key == "source" and ex.get("why") and not o.get("converter") and (pic == "jpeg") == (ex["source"] == "jpeg"):
            row["hint"] = UI[lang]["src_" + ex["why"]]          # why the photos are made from this source
        return row
    for v in SETTINGS[key]:
        why = why_not(key, v, c)
        row["options"].append(dict(label=labels[v], key=key, value=v, on=ch.get(key) == v, why=w(lang, why) if why else None))
    row["hint"] = ((UI[lang]["in_picture"] if key == "framing" else "") + option_text(key, ch[key], lang, o)) if key in ch \
        and ch[key] in SETTINGS[key] else ""
    return row


def issue_view(p: dict, i: int, c: dict, lang: str) -> dict:
    o, I, k = c["offer"], ISSUE[lang], p["kind"]
    where = I.get(p.get("where", ""), "")
    title = {"video_room": I["video_room"].format(size=p.get("size")) if p.get("fits") else I["video_room_none"],
             "cannot": I.get(f"cannot_{p.get('key')}", "")}.get(k, I.get(k, k))
    detail = {"edge": (I["at_b"] if o["kind"] == "burst" else I["at_v"]).format(at=p.get("at"), where=where),
              "missing": (I["at_b"] if o["kind"] == "burst" else I["at_v"]).format(at=p.get("at"), where=where),
              "edge_middle": I["mid_v"].format(at=p.get("at")), "video_missing": I["found_of"].format(found=p.get("found"), of=p.get("of")),
              "wide": I["wide_d"].format(n=p.get("n")), "room": I["room_d"].format(pinned=p.get("pinned"), of=p.get("of"),
                                                                                     unit=w(lang, "photos" if o["kind"] == "burst" else "moments")),
              "several": I["several_d"], "video_room": I["vroom_d"].format(fits=p.get("fits")) if p.get("fits") else "",
              "ref_moved": I["ref_d"].format(found=p.get("found")), "no_bird": I["no_bird_d"], "converter": I["converter_d"],
              "pick_missed": I["pick_missed_d"], "cannot": p.get("why", "")}.get(k, "")
    names = {"leave": I["leave"] + (f" {p['n']}" if p.get("n", 1) > 1 else ""), "keep": I["keep"], "make": I["make"], "skip": I["skip"],
             "body": I["body"], "whole": I["whole"], "pan": I["pan"], "follow": I["follow"],
             "smaller": f'{p.get("fits")}p', "there": I["there"].format(found=p.get("found")), "point": I["point"],
             "jpeg": I["jpeg"], "install": I["install"], "keep_size": I["keep_size"], "without": I["without"],
             "anyway": I["anyway"]}
    choices = []
    for x in p.get("choices", []):
        lab = I["keep_size"].format(size=p.get("size"), at=p.get("at")) if k == "video_room" and x["id"] == "keep" else names.get(x["id"], x["id"])
        hint = choice_text(p, x["id"], lang, o)
        choices.append(dict(label=lab, hint=hint, key=f"p{i}", value=x["id"], on=c["chosen"].get(f"p{i}") == x["id"]))
    span_ = p.get("span")
    frames = list(range(span_[0], span_[1] + 1)) if span_ else p.get("frames", [])
    sug = (c.get("suggest") or {}).get(f"p{i}")
    sug = dict(label=names.get(sug["value"], sug["value"]), why=sug["why"], key=f"p{i}", value=sug["value"]) if sug else None
    return dict(title=title, detail=detail, choices=choices, frames=frames, info=not choices, blocks=bool(p.get("blocks")),
                index=i, suggest=sug)


def times_in(o: dict, chosen: dict, frames: list[dict], kinds: list[str], fps: float) -> list:
    """Where each photo (or moment) the page shows is in a version, in seconds; None where it is not in it.
    A burst's photos in that version are its real frames, in order; a video's moments move by its start
    and its slow motion."""
    if o["kind"] == "burst":
        names = o.get("names") or []
        a = names.index(chosen.get("first") or o.get("first")) if (chosen.get("first") or o.get("first")) in names else 0
        b = names.index(chosen.get("last") or o.get("last")) if (chosen.get("last") or o.get("last")) in names else len(names) - 1
        real = [i for i, k in enumerate(kinds) if k == "real"]
        out = [None] * len(frames)
        for j, k in enumerate(range(a, min(b, len(frames) - 1) + 1)):
            out[k] = round(real[j] / (fps or 30), 3) if j < len(real) else None
        return out
    t0 = float(chosen.get("from", o.get("t0")) or 0)
    t1 = float(chosen.get("to", o.get("t1")) or o.get("seconds") or 0)
    slow = 2 if chosen.get("slow") == "2" else 1
    return [round((f["t"] - t0) * slow, 3) if t0 <= f["t"] <= t1 else None for f in frames]


def stage_of(c: dict, v: dict, lang: str, making: str | None, queued: list[str], pan) -> tuple[int, str, str, bool]:
    """Where the clip is of its four steps (check, set up, make, the clip), the word the list shows for it,
    and what to do now, in a line; whether it went wrong."""
    U, st, ch = UI[lang], c["status"], c.get("chosen", {})
    S = [U["st_check"], U["st_set"], U["st_make"], U["st_done"]]
    if st == "checked":
        return 0, S[0], U["now_review"], False
    if st == "rechecking":
        return 0, S[0], U[{"shape": "now_recheck_shape", "unpoint": "now_recheck_auto"}.get(c.get("recheck"), "now_recheck")], False
    if st == "asked":
        return 1, S[1], U["now_wait_ai"], False
    if st == "queued":
        return 2, S[2], U["now_queued"].format(n=making or (queued[0] if queued else "")), False
    if st == "making":
        j = v.get("job") or {}
        steps = j.get("steps") or []
        i = next((k for k, x in enumerate(steps) if x["state"] == "now"), None)
        now = U["now_making"].format(i=i + 1, n=len(steps), step=steps[i]["label"]) if i is not None else U["now_starting"]
        return 2, f"{S[2]} {round(100 * j.get('fraction', 0))}%", now.rstrip(" ·"), False
    if st == "stopped":
        return 2, U["st_stopped"], U["now_stopped"], True
    if st == "done":
        return 3, S[3], U["now_done"], False
    if st == "skipped":
        return 1, U["st_skipped"], U["now_skipped"], False
    if any(p.get("blocks") and p["kind"] == "no_bird" and relevant(p, c) for p in c.get("problems", [])):
        return 1, S[1], U["now_point"], False
    if any(p["kind"] == "pick_missed" and relevant(p, c) for p in c.get("problems", [])):
        return 1, S[1], U["now_pick_again"], False
    if any(time.time() - t < 900 for t in (c.get("asking") or {}).values()):
        return 1, S[1], U["now_wait_ai"], False
    if pan is None:
        return 1, S[1], U["now_measure"], False
    if c.get("error") in ("point", "shape"):
        return 1, S[1], U["now_recheck_failed" if c["error"] == "point" else "now_recheck_shape_failed"], True
    if pan is False and ch.get("shake", "skip") == "skip" and not (ch.get("ask_first") == "skip" or ch.get("skip")):
        return 1, S[1], U["now_skip_shake"], False
    if ch.get("ask_first") == "skip" or ch.get("skip") or (pan is False and ch.get("shake", "skip") == "skip"):
        return 1, S[1], U["now_skip"], False
    if c.get("error") == "stopped by you":
        return 1, S[1], U["now_stopped_you"], False
    return 1, S[1], U["now_set_clicked"] if c["offer"].get("point") else U["now_set"], False


def clip_view(c: dict, lang: str, making: str | None, queued: list[str], work: Path, bench=None) -> dict:
    """Everything the page draws for one clip; the page itself only lays it out."""
    o, st, cid, U = c["offer"], c["status"], c["id"], UI[lang]
    frames = frames_of(c, work)
    v = dict(id=cid, status=st, kind=o["kind"], title=U["clip"].format(n=cid), bird=c["claude"].get("bird") or "",
             facts=(U["facts_b"].format(n=o["frames"], fps=f'{o["fps"]:g}', shot=o.get("shot") or "") if o["kind"] == "burst" else
                    U["facts_v"].format(s=f'{o["seconds"]:.1f}', fps=f'{o["fps"]:.3g}', shot=o.get("shot") or "")).rstrip(" ·"),
             size=o["size"], fps=o["fps"], frames=frames, nframes=len(frames), seconds=o.get("seconds"),
             point=dict(o["point"]) if o.get("point") else None)
    if st == "rechecking" and "point" in c:             # the pick shows at once, not after the check again
        v["point"] = dict(c["point"]) if c["point"] else None
    v["rechecking"] = c.get("recheck") if st == "rechecking" else None
    ch = c.get("chosen") or {}
    pan = bench.pan_of(c) if bench and ch and st in ("offered", "skipped") else True
    try:
        ex = bench.exact(c) if bench and ch and st in ("offered", "queued", "making", "done", "stopped", "skipped") else None
        if ex and len(ex["path"]["points"]) == len(frames):
            SW, SH = ex["report"]["size"]
            pw, ph = ex["path"]["width"], ex["path"]["height"]
            v["crops"] = [[round(p["x"] / SW, 4), round(p["y"] / SH, 4), round((p["x"] + pw) / SW, 4), round((p["y"] + ph) / SH, 4)]
                          for p in ex["path"]["points"]]
            whole, of = (int(x) for x in ex["report"].get("bird_whole_in_frame", "0/0").split("/"))
            v["crop_label"] = f'{ch.get("shape", "")} · {ch.get("size", "")}p'
            v["crop_exact"] = True
            v["whole"] = U["whole_all"] if whole == of and of and ch.get("framing") not in ("pan", "as-shot") else \
                U["whole_some"].format(a=whole, b=of) if of and ch.get("framing") not in ("pan", "as-shot") else ""
        else:
            v["crops"] = crops_of(c, frames) if ch else None
            v["crop_label"] = f'{ch.get("shape", "")} · {ch.get("size", "")}p' if ch else ""
            v["crop_exact"] = False
    except Exception:                                   # noqa: BLE001  (a frame drawn must never break the page)
        v["crops"] = None
    notes = c.get("notes", [])
    v["versions"] = []
    for k, ver in enumerate(c.get("versions", [])):
        kinds, kfps = [], 30
        try:
            fj = json.loads((work / cid / f"frames-{k}.json").read_text())
            kinds, kfps = fj.get("kinds") or [], fj.get("fps", 30)
        except (OSError, ValueError):
            pass
        v["versions"].append(dict(k=k, name=Path(ver["out"]).name, url=f"/file/{cid}/clip/{k}", poster=f"/file/{cid}/poster/{k}",
                                  made_with=made_with(ver["chosen"], c, lang), kinds=kinds, fps=kfps,
                                  at=times_in(o, ver.get("chosen") or {}, frames, kinds, kfps),
                                  unchecked=bool(ver.get("unchecked")), how=ver.get("how", ""),
                                  seen=bool(ver.get("unchecked")) or any(n.get("general") and n.get("version") == k for n in notes)))
    mid = len(frames) // 2
    v["thumb"] = v["versions"][-1]["poster"] if v["versions"] else (f"/file/{cid}/frame/{mid}/t" if frames else None)
    v["notes"] = [dict(text=n["text"], frame=n.get("frame"), at=n.get("at"), version=n.get("version"), general=n.get("general"),
                       problem=n.get("problem"),
                       where=(U["photo"].format(n=n["frame"]) if o["kind"] == "burst" else frames[n["frame"] - 1]["label"]) if n.get("frame")
                       else U["at_time"].format(t=f'{n["at"]:g}') if n.get("at") is not None else "")
                  for n in notes if not n.get("frame") or n["frame"] <= len(frames)]
    v["asking"] = sorted(k for k, t in (c.get("asking") or {}).items() if time.time() - t < 900)
    v["marks"] = [k for k in c.get("marks") or [] if k < len(frames)]
    v["can_trim"] = st == "offered"
    v["can_point"] = st == "offered" and bool(frames)
    v["can_unpoint"] = st == "offered" and bool(o.get("point"))
    if st == "making":
        try:
            pj = json.loads((work / cid / "progress.json").read_text())
        except (OSError, ValueError):
            pj = {}
        v["job"] = dict(fraction=pj.get("fraction", 0),
                        left=U["left"].format(t=span(lang, pj.get("left", 0))) if pj.get("planned", True) and pj else "",
                        steps=[dict(label=x["label"], state=x["state"], extra=x.get("extra") or "",
                                    secs=f'{x["secs"] // 60}:{x["secs"] % 60:02d}' if x["state"] != "next" else "")
                               for x in pj.get("steps", [])])
    elif st == "queued":
        v["job"] = dict(fraction=0, left=U["queued_after"].format(n=making or (queued[0] if queued else "")), steps=[])
    v["stage"], v["state"], v["now"], v["bad"] = stage_of(c, v, lang, making, queued, pan)
    if st in ("checked", "rechecking"):
        return v
    locked = st != "offered"
    af = o.get("ask_first")
    if af:
        sep = "。" if lang == "zh" else ". "                 # each reason its own sentence, no semicolons (the owner)
        reasons = sep.join((lambda r: r[:1].upper() + r[1:])(w(lang, "why_slow", fps=f"{x['fps']:g}") if x["kind"] == "slow"
                                                              else w(lang, "why_mid", at=x["at"])) for x in af)
        v["ask"] = dict(title=w(lang, "ask_first"), why=reasons[:1].upper() + reasons[1:], choices=[
            dict(label=w(lang, "a_skip"), key="ask_first", value="skip", on=ch.get("ask_first") == "skip"),
            dict(label=w(lang, "a_make"), key="ask_first", value="make", on=ch.get("ask_first") == "make")])
    elif pan is False:                                   # the camera's pan chosen, its shake not to be told apart: asked first
        v["ask"] = dict(title=w(lang, "shake"), why=w(lang, "shake_why"), choices=[
            dict(label=w(lang, "shake_skip"), key="shake", value="skip", on=ch.get("shake", "skip") == "skip"),
            dict(label=w(lang, "shake_make"), key="shake", value="make", on=ch.get("shake") == "make")])
    v["open"] = not af or ch.get("ask_first") == "make"
    v["issues"] = [issue_view(p, i, c, lang) for i, p in enumerate(c["problems"]) if relevant(p, c)]
    v["none_found"] = U["none_found"]
    groups = [(U["framing"], [("framing", None), ("shape", None), ("size", None)]),
              (U["picture"], ([("picture", "source"), ("picture", "denoise")] if o["kind"] == "burst" else [])
               + [("dark", None), ("saturation", None), ("contrast", None)]),
              (U["motion"], [("fill", None), ("smooth", None), ("slow", None), ("judge", None)]),
              (U["output"], [("sound", None), ("place", None)])]
    v["groups"] = []
    for title, keys in groups:
        rows = [control(k, c, lang, locked, t) for k, t in keys if shown(k, c)]
        if rows:
            v["groups"].append(dict(title=title, rows=rows))
    skip = ch.get("ask_first") == "skip" or ch.get("skip") or (pan is False and ch.get("shake", "skip") == "skip")
    v["can_make"] = st == "offered" and not blocked(c) and pan is not None
    v["make_label"] = U["skip_make"] if skip else U["make"]
    try:
        v["time"] = "" if skip else U["time"].format(t=span(lang, seconds_of(c, lang, work / cid / "burst")))
    except Exception:                                   # noqa: BLE001  (an estimate must never break the page)
        v["time"] = ""
    if st in ("done", "stopped", "skipped"):
        v["again"] = U["make_anyway"] if st == "skipped" else U["remake"]
    v["locked_note"] = U["locked_making"] if st in ("making", "queued") else U["locked_done"] if st in ("done", "stopped") else ""
    return v


class Handler(http.server.BaseHTTPRequestHandler):
    bench: Bench
    server_version = "Bird2Clip"
    sys_version = ""

    def log_message(self, *a) -> None:
        pass

    def cookie_name(self) -> str:
        return f"b2c_{self.bench.port}"     # one per server: two conversations' pages on 127.0.0.1 keep their own

    def host_ok(self) -> bool:
        return self.headers.get("Host") in (f"127.0.0.1:{self.bench.port}", f"localhost:{self.bench.port}")

    def token_ok(self) -> bool:
        t = self.headers.get("X-Bird2Clip-Token", "")
        if t:
            return hmac.compare_digest(t, self.bench.token)
        for part in self.headers.get("Cookie", "").split(";"):
            k, _, v = part.strip().partition("=")
            if k == self.cookie_name():
                return hmac.compare_digest(v, self.bench.token)
        return False

    def origin_ok(self) -> bool:
        o = self.headers.get("Origin")
        if o is None:
            return bool(self.headers.get("X-Bird2Clip-Token"))      # a command, not a page
        return o in (f"http://127.0.0.1:{self.bench.port}", f"http://localhost:{self.bench.port}")

    def send(self, code: int, body: bytes | str, ctype: str = "text/plain; charset=utf-8", extra: dict | None = None) -> None:
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(b)

    def do_GET(self) -> None:
        if not self.host_ok():
            return self.send(403, "wrong host")
        path, _, query = self.path.partition("?")
        if path == "/open":
            t = dict(p.partition("=")[::2] for p in query.split("&")).get("t", "")
            if not hmac.compare_digest(t, self.bench.token):
                return self.send(403, "open this page from the link Claude opened")
            return self.send(303, "", extra={"Location": "/", "Set-Cookie":
                             f"{self.cookie_name()}={self.bench.token}; HttpOnly; SameSite=Strict; Path=/"})
        if not self.token_ok():
            return self.send(403, "open this page from the link Claude opened")
        if not self.headers.get("X-Bird2Clip-Token"):
            self.bench.page_at = time.time()
        if path == "/":
            return self.send(200, (BC / "bench.html").read_text().replace("{lang}", self.bench.lang),
                             "text/html; charset=utf-8", {"Content-Security-Policy": "default-src 'self'; script-src 'unsafe-inline'; "
                                                          "style-src 'unsafe-inline'; img-src 'self'; media-src 'self'"})
        if path == "/state":
            return self.send(200, json.dumps(self.bench.snapshot()), "application/json")
        if path == "/page" and self.headers.get("X-Bird2Clip-Token"):        # for a command: is a page open?
            b = self.bench
            return self.send(200, json.dumps(dict(ago=round(time.time() - b.page_at), closed=b.closed_at > b.page_at)),
                             "application/json")
        if path == "/birds":
            q = dict(p.partition("=")[::2] for p in query.split("&"))
            return self.send(200, json.dumps(self.bench.birds(urllib.parse.unquote_plus(q.get("q", "")), q.get("clip", ""))),
                             "application/json")
        m = re.fullmatch(r"/file/([A-Za-z0-9_-]{1,40})/(sheet|point|poster/\d+|clip/\d+|frame/\d+/[tm])", path)
        if m:
            return self.file(m[1], m[2])
        return self.send(404, "not found")

    def file(self, cid: str, what: str) -> None:
        """Only the files the server knows a clip by: never a path from the request."""
        c = self.bench.clips.get(cid)
        if c is None:
            return self.send(404, "not found")
        kind, _, k = what.partition("/")
        f = None
        if kind == "sheet":
            f = Path(c["offer"].get("sheet", ""))
        elif kind == "point" and c["offer"].get("point_pic"):
            f = Path(c["offer"]["point_pic"])
        elif kind in ("poster", "clip") and int(k) < len(c.get("versions", [])):
            f = self.bench.work / cid / f"poster-{k}.jpg" if kind == "poster" else Path(c["versions"][int(k)]["out"])
        elif kind == "frame":
            f = frame_image(self.bench.work / cid / "check", int(k.split("/")[0]), k.split("/")[1])
        if f is None or not f.is_file():
            return self.send(404, "not found")
        ctype = {".jpg": "image/jpeg", ".mp4": "video/mp4", ".png": "image/png"}.get(f.suffix.lower(), "application/octet-stream")
        size = f.stat().st_size
        rng = re.fullmatch(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        a, b = 0, size - 1
        if rng and (rng[1] or rng[2]):                     # Safari plays a video only through ranges
            a, b = (int(rng[1]), int(rng[2]) if rng[2] else size - 1) if rng[1] else (size - int(rng[2]), size - 1)
            b = min(b, size - 1)
            if a > b:
                return self.send(416, "", extra={"Content-Range": f"bytes */{size}"})
        with f.open("rb") as fh:
            fh.seek(a)
            data = fh.read(b - a + 1)
        self.send(206 if rng and (rng[1] or rng[2]) else 200, data, ctype,
                  {"Accept-Ranges": "bytes", **({"Content-Range": f"bytes {a}-{b}/{size}"} if rng and (rng[1] or rng[2]) else {})})

    def do_POST(self) -> None:
        if not self.host_ok():
            return self.send(403, "wrong host")
        if not self.token_ok() or not self.origin_ok():
            return self.send(403, "not from this page")
        if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
            return self.send(415, "json only")
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            return self.send(413, "too long")
        try:
            body = json.loads(self.rfile.read(n) or b"{}")
            assert isinstance(body, dict)
        except (ValueError, AssertionError):
            return self.send(400, "bad json")
        m = re.fullmatch(r"/clip/([A-Za-z0-9_-]{1,40})/(set|start|skip|again|finder|told|note|suggest|dismiss|bird|cancel|ask|point|"
                         r"mark|unmark|unpoint|swap)", self.path)
        if self.path == "/lang" and body.get("lang") in UI:           # the page's own switch: this page only
            self.bench.set_lang(body["lang"])
            return self.send(200, body["lang"])
        if self.path == "/stop" and self.headers.get("X-Bird2Clip-Token"):
            self.send(200, "stopping")
            return threading.Thread(target=stop_server, args=(self.bench,), daemon=True).start()
        if self.path == "/bye" and not self.headers.get("X-Bird2Clip-Token"):      # the page closing: open it again next time
            self.bench.closed_at = time.time()
            return self.send(200, "bye")
        if not m:
            return self.send(404, "not found")
        self.bench.scan()
        code, msg = self.bench.act(m[1], m[2], body, "chat" if self.headers.get("X-Bird2Clip-Token") else "page")
        self.send(code, msg)

    do_HEAD = do_GET


def frame_image(check: Path, k: int, size: str) -> Path | None:
    """A frame the check looked at, small for the filmstrip (t) or large for the viewer (m), made once."""
    seq = sorted((check / "seq").glob("*.jpg")) if (check / "seq").is_dir() else []
    if not 0 <= k < len(seq):
        return None
    dst = check / "view" / f"{k:04d}-{size}.jpg"
    if not dst.exists():
        from PIL import Image
        dst.parent.mkdir(exist_ok=True)
        side = 240 if size == "t" else 1800
        im = Image.open(seq[k])
        im.draft("RGB", (side, side))
        im = im.convert("RGB")
        im.thumbnail((side, side))
        tmp = dst.with_suffix(".tmp.jpg")
        im.save(tmp, quality=84)
        tmp.replace(dst)
    return dst


# What make.py leaves in a clip's folder that nothing reads once the clip is made: the burst's
# frames and the videos between its steps (hundreds of MB a clip, kept in the conversation's
# temporary folder until the Mac restarts). Only these names, only in a clip folder of this work
# folder (its clip.json there), never through a link, never a clip's output or source; check/ (the
# page's photos) and every small file stay, so the page shows the clip as before. A remake makes them again.
SCRATCH = ("burst", "sheet_frames", "cut", "framed.mp4", "filled.mp4", "smooth.mp4", "locked.mp4", "open.mp4",
           "slow.mp4", "g.mp4", "graded.mp4")


def tidy(work: Path) -> list[str]:
    """Delete make.py's working files from each clip's folder; what was deleted, as CLIP/NAME."""
    gone, root = [], work.resolve()
    for d in sorted(work.iterdir()) if work.is_dir() and not work.is_symlink() else []:
        if d.is_symlink() or not d.is_dir() or d.resolve().parent != root or not (d / "clip.json").is_file():
            continue
        try:
            c = json.loads((d / "clip.json").read_text())
            keep = {Path(v["out"]).resolve() for v in c.get("versions", []) if v.get("out")}
            keep |= {Path(c["offer"]["source"]).resolve()} if c.get("offer", {}).get("source") else set()
        except (OSError, ValueError, KeyError, TypeError):
            continue                                   # a clip it can't read is left as it is
        for name in SCRATCH:
            p = d / name
            if p.is_symlink() or not p.exists() or p.resolve().parent != d.resolve():
                continue
            r = p.resolve()
            if any(k == r or r in k.parents or k in r.parents for k in keep):
                continue
            try:
                shutil.rmtree(p) if p.is_dir() else p.unlink()
                gone.append(f"{d.name}/{name}")
            except OSError:
                pass
    return gone


def stop_server(b: Bench) -> None:
    making = b.proc and b.proc.poll() is None
    if making:
        b.proc.terminate()
    time.sleep(0.2)
    (b.work / "bench-lang").write_text(b.lang)          # a page opened again later, by `open`, comes in the same language
    (b.work / "bench.json").unlink(missing_ok=True)
    if not making:                                     # a step still ending could write as they go
        print(f"tidied: {', '.join(tidy(b.work)) or 'nothing'}", flush=True)
    os._exit(0)


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address) -> None:
        if not isinstance(sys.exc_info()[1], (BrokenPipeError, ConnectionResetError)):   # a page closed mid-answer
            super().handle_error(request, client_address)


def serve(work: Path, lang: str) -> None:
    token = secrets.token_urlsafe(24)
    b = Bench(work, lang, token)
    Handler.bench = b
    srv = Server(("127.0.0.1", 0), Handler)
    b.port = srv.server_address[1]
    info = work / "bench.json"
    tmp = work / "bench.json.tmp"
    tmp.write_text(json.dumps(dict(pid=os.getpid(), port=b.port, token=token, lang=lang, started=time.time())))
    os.chmod(tmp, 0o600)
    tmp.replace(info)
    threading.Thread(target=b.worker, daemon=True).start()

    def idle() -> None:
        while True:
            time.sleep(min(5, max(1, IDLE / 2)))
            gone = not work.is_dir() or not info.exists() or json.loads(info.read_text()).get("pid") != os.getpid()
            quiet = time.time() - b.page_at > IDLE and b.making is None and b.jobs.empty()
            if gone or quiet:
                if not gone:                           # its own folder, quiet: another server's is never touched
                    info.unlink(missing_ok=True)
                    print(f"tidied: {', '.join(tidy(work)) or 'nothing'}", flush=True)
                os._exit(0)

    threading.Thread(target=idle, daemon=True).start()
    signal.signal(signal.SIGTERM, lambda *_: stop_server(b))
    srv.serve_forever()


# ---------------------------------------------------------------- the commands Claude runs

def info_of(work: Path) -> dict | None:
    try:
        i = json.loads((work / "bench.json").read_text())
        os.kill(i["pid"], 0)
        return i
    except (OSError, ValueError, KeyError):
        return None


def call(work: Path, method: str, path: str, body: dict | None = None) -> tuple[int, str]:
    i = info_of(work)
    if i is None:
        return 0, "no server"
    req = urllib.request.Request(f"http://127.0.0.1:{i['port']}{path}", method=method,
                                 data=json.dumps(body or {}).encode() if method == "POST" else None,
                                 headers={"X-Bird2Clip-Token": i["token"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except OSError as e:
        return 0, str(e)


def waiting(work: Path) -> bool:
    """Whether a bench.py wait of another process is running for this session."""
    try:
        other = int((work / "bench-wait.pid").read_text())
        if other == os.getpid():
            return False
        os.kill(other, 0)
        return True
    except (OSError, ValueError):
        return False


def ensure(work: Path, lang: str = "en", show: bool = True) -> dict:
    """The session's server, started if none answers; the page opened when no page has asked lately."""
    work.mkdir(parents=True, exist_ok=True)
    i = info_of(work)
    if i is None or call(work, "GET", "/state")[0] != 200:
        log = (work / "bench.log").open("a")
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "serve", str(work), "--lang", lang],
                         stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True, close_fds=True)
        for _ in range(100):
            time.sleep(0.05)
            i = info_of(work)
            if i:
                break
        if i is None:
            raise RuntimeError(f"the page's server did not start (see {work / 'bench.log'})")
        i["fresh"] = True
    seen = work / "bench-opened"
    if show and os.environ.get("BIRD2CLIP_QUIET") != "1":
        opened = seen.read_text() if seen.exists() else ""
        code, body = call(work, "GET", "/page")
        page = json.loads(body) if code == 200 else {}
        # once per server; again when the user closed it, or no page has asked for half an hour (a browser quit)
        if opened != str(i["port"]) or page.get("closed") or page.get("ago", 0) > 1800:
            subprocess.run(["open", f"http://127.0.0.1:{i['port']}/open?t={i['token']}"], capture_output=True)
            seen.write_text(str(i["port"]))
    return i


def checked(work: Path, lang: str) -> None:
    """After make.py --check: the server up and the page open, the clip's card showing the preview."""
    ensure(work.parent, lang)


def look(d: Path, which: str) -> Path:
    """The bird large in the photos asked for (1-based, "17-30", "25" or "5,9,12"; all by default, at most 40),
    cut from the full-size photos the check read, each with the number the page shows and its name."""
    from PIL import Image, ImageDraw
    check = d / "check"
    seq = sorted((check / "seq").glob("*.jpg"))
    offer = json.loads((check / "offer.json").read_text())
    boxes = json.loads((check / "boxes.json").read_text()).get("boxes", [])
    names, times = offer.get("names") or [], offer.get("times") or []
    want: list[int] = []
    for part in (which or f"1-{len(seq)}").split(","):
        a, _, b = part.strip().partition("-")
        if a.isdigit():
            want += list(range(int(a), int(b or a) + 1))
    want = [k for k in dict.fromkeys(want) if 1 <= k <= len(seq)][:40]
    if not want:
        raise SystemExit(f"error: photos 1 to {len(seq)}, as the page numbers them")
    found = [b for b in boxes if b]
    cols = 1 if len(want) == 1 else 2 if len(want) <= 4 else 4
    cell = 1568 // cols
    tiles = []
    for k in want:
        im = Image.open(seq[k - 1])
        W, H = im.size
        b = boxes[k - 1] if k - 1 < len(boxes) and boxes[k - 1] else (min(found, key=lambda x: 0) if found else None)
        if b:
            side = min(max(2.4 * max((b[2] - b[0]) * W, (b[3] - b[1]) * H), 400), W, H)
            cx, cy = (b[0] + b[2]) / 2 * W, (b[1] + b[3]) / 2 * H
            x0, y0 = min(max(cx - side / 2, 0), W - side), min(max(cy - side * 3 / 8, 0), H - side * 3 / 4)
            im = im.crop((round(x0), round(y0), round(x0 + side), round(y0 + side * 3 / 4)))
        im = im.convert("RGB").resize((cell - 4, (cell - 4) * 3 // 4))
        label = f"{k}" + (f" {names[k - 1]}" if k - 1 < len(names) else f" {times[k - 1]:g} s" if k - 1 < len(times) else "")
        ImageDraw.Draw(im).rectangle([0, 0, 8 + 9 * len(label), 22], fill="white")
        ImageDraw.Draw(im).text((4, 3), label, fill="black", font_size=15)
        tiles.append(im)
    rows = -(-len(tiles) // cols)
    sheet = Image.new("RGB", (cols * cell, rows * ((cell - 4) * 3 // 4 + 4)), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, (i % cols * cell + 2, i // cols * ((cell - 4) * 3 // 4 + 4) + 2))
    out = d / f"look-{want[0]}-{want[-1]}.jpg"
    sheet.save(out, quality=86)
    return out


def menu(clip: dict, lang: str, burst: Path | None = None) -> list[str]:
    """The card as text, for Claude to say what the page shows, or all of it to someone not looking at the page."""
    o, ch = clip["offer"], clip["chosen"]
    out = []
    if o.get("ask_first"):
        why = "; ".join(w(lang, "why_slow", fps=f"{x['fps']:g}") if x["kind"] == "slow" else w(lang, "why_mid", at=x["at"])
                        for x in o["ask_first"])
        out.append(f"Ask first: {w(lang, 'ask_first')}: {why} [ask_first=skip {w(lang, 'a_skip')}] / ask_first=make {w(lang, 'a_make')}")
    for i, p in enumerate(clip["problems"]):
        if not relevant(p, clip):                         # as the page: only what the framing chosen now bears on
            continue
        opts = " / ".join((f"[p{i}={x['id']} {choice_text(p, x['id'], lang, o)}]" if ch.get(f"p{i}") == x["id"]
                           else f"p{i}={x['id']} {choice_text(p, x['id'], lang, o)}") for x in p.get("choices", []))
        out.append(f"Problem p{i}: {problem_text(p, lang, o)}" + (f" {opts}" if opts else ""))
    if not any(relevant(p, clip) for p in clip["problems"]):
        out.append(f"Problems: {w(lang, 'none')}")
    if ch.get("framing") == "pan":
        out.append(f"Camera's pan: where its shake can't be measured (water, sky), the page asks first, before anything is "
                   f"made: {w(lang, 'shake')}: [shake=skip {w(lang, 'shake_skip')}] / shake=make {w(lang, 'shake_make')}"
                   if ch.get("shake", "skip") == "skip" else
                   f"Camera's pan: where its shake can't be measured, made as shot (shake=make, the user's choice)")
    pt = o.get("point")
    if pt:
        out.append(f"The user clicked on the bird on the page ({'at ' + format(pt['at'], 'g') + ' s' if o['kind'] == 'video' else 'photo ' + str(pt['k'] + 1)}): "
                   "followed from there, or the frame set there")
    for key in SETTINGS:
        if not shown(key, clip):
            continue
        title = LABELS[lang][key][0]
        opts = []
        for v in SETTINGS[key]:
            t = f"{key}={v} {option_text(key, v, lang, o)}"
            why = why_not(key, v, clip)
            opts.append(f"[{t}]" if ch.get(key) == v else f"({t}: {w(lang, why)})" if why else t)
        mark = {"last": f" ({w(lang, 'last')})", "chat": f" ({w(lang, 'chat')})"}.get(clip["by"].get(key), "")
        out.append(f"{title}{mark}: " + " / ".join(opts))
    if o["kind"] == "burst":
        names = o.get("names") or []
        out.append(f"Photos 1-{len(names)}, {names[0] if names else ''} to {names[-1] if names else ''}; now from "
                   f"{ch.get('first') or o['first']} to {ch.get('last') or o['last']}: first=NAME or last=NAME leaves out those "
                   "before or after it (first= or last= alone puts them back); bench.py look shows them")
    else:
        out.append(f"The video, 0 to {o['seconds']:g} s; now from {ch.get('from', o.get('t0')) or 0:g} to "
                   f"{ch.get('to', o.get('t1')) or o['seconds']:g} s: from=S and to=S cut it; bench.py look shows its moments")
    out.append(f"Time: {w(lang, 'about', t=span(lang, seconds_of(clip, lang, burst)))}. In brackets: as set now; "
               "bench.py set takes the KEY=VALUE before each.")
    return out


def wait_for(work: Path, poll: float = 1.0, limit: float | None = None) -> list[dict]:
    """The events not yet seen; waits for the first."""
    ev, seen = work / "bench-events.jsonl", work / "bench-events.seen"
    t0 = time.time()
    while True:
        off = int(seen.read_text() or 0) if seen.exists() else 0
        data = ev.read_bytes()[off:] if ev.exists() else b""
        end = data.rfind(b"\n") + 1
        events = [json.loads(l) for l in data[:end].decode().splitlines() if l.strip()] if end else []
        if any(e["kind"] != "note" for e in events):      # a note alone (a bird picked on the page) need not wake Claude
            seen.write_text(str(off + end))
            return events
        if info_of(work) is None:
            return [dict(kind="gone", clip="", text="The page's server has stopped: nothing is being made. The next check starts it again.")]
        if limit is not None and time.time() - t0 > limit:
            return []
        time.sleep(poll)


def english_of(label: str) -> str:
    """The English part of a bird's name as names.py gave it, as eBird has it; "" when not one."""
    if not label:
        return ""
    import names as N
    names = N.Names(N.load())
    for part in re.split(r"[（）()]", label):
        r = names.look(part.strip()) if part.strip() else {}
        if "bird" in r:
            return names.birds[r["bird"]][1]
    return ""


def untold(work: Path) -> list[str]:
    """Events no wait has delivered, when none is running (Claude did not wait again): any command says them,
    so a finished clip is never left unreported. With a wait running, they are its to say."""
    try:
        os.kill(int((work / "bench-wait.pid").read_text()), 0)
        return []
    except (OSError, ValueError):
        pass
    ev, seen = work / "bench-events.jsonl", work / "bench-events.seen"
    off = int(seen.read_text() or 0) if seen.exists() else 0
    data = ev.read_bytes()[off:] if ev.exists() else b""
    end = data.rfind(b"\n") + 1
    if not end:
        return []
    seen.write_text(str(off + end))
    return [json.loads(l)["text"] for l in data[:end].decode().splitlines() if l.strip()]


def parse_sets(items: list[str]) -> dict:
    out = {}
    for it in items:
        k, eq, v = it.partition("=")
        if not eq:
            raise SystemExit(f"error: {it}: give KEY=VALUE")
        out[k] = None if v in ("", "none") else v
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve")
    s.add_argument("work")
    s.add_argument("--lang", default="en")
    o = sub.add_parser("offer", help="put a checked clip on the page, set up")
    o.add_argument("clip", help="WORK/<n>, where make.py --check ran")
    o.add_argument("-o", "--output", required=True, help="OUT/<n>-<bird>-<what>.mp4")
    how = o.add_mutually_exclusive_group(required=True)
    how.add_argument("--flying", action="store_true")
    how.add_argument("--perched", action="store_true")
    o.add_argument("--bird-name", default="", help="the bird, as names.py gives it, for the user to confirm")
    o.add_argument("--gone", default="", help="where you looked and the bird is not there: start,end,middle (a burst) or video")
    o.add_argument("--lang", choices=["en", "zh"], default=None)
    o.add_argument("--ai", default="", help="your model's name, as the page shows it beside whether you hear it (Claude Opus 5.5)")
    o.add_argument("--cannot", nargs=2, action="append", default=[], metavar=("KEY", "WHY"),
                   help="AI frames you saw cannot be made here (smooth, fill or slow), and why, in the user's words: "
                        "shown as a problem, made without them by default")
    o.add_argument("set", nargs="*", help="what the user already asked for, KEY=VALUE (bench.py's setting names)")
    for name in ("set", "start", "again", "cancel", "told", "status"):
        p = sub.add_parser(name)
        p.add_argument("clip" if name != "status" else "work")
        if name == "set":
            p.add_argument("pairs", nargs="+")
        if name == "told":
            p.add_argument("text")
    p = sub.add_parser("swap", help="made frames you saw broken in the clip made: the same again, a real frame in their place")
    p.add_argument("clip")
    p.add_argument("frames", help="as the sheet numbers them: 41,43")
    p.add_argument("why", help="what you saw, in the user's words, shown on the card")
    p = sub.add_parser("suggest", help="a change you think worth making, shown on its setting; the user takes it or not")
    p.add_argument("clip")
    p.add_argument("pair", help="KEY=VALUE, as the card names it")
    p.add_argument("why", help="what you saw, in the user's words")
    p = sub.add_parser("note", help="what you saw, pinned on the page where you saw it")
    p.add_argument("clip")
    p.add_argument("text")
    where = p.add_mutually_exclusive_group()
    where.add_argument("--frame", type=int, help="the photo (or moment) it is about, numbered from 1 as the page does")
    where.add_argument("--at", type=float, help="the time in the clip, seconds")
    where.add_argument("--problem", type=int, help="the problem the user asked why about, as the question names it")
    p = sub.add_parser("look", help="the bird large in the photos asked for, numbered as the page numbers them, named")
    p.add_argument("clip")
    p.add_argument("--photos", default="", help='"17-30", "25" or "5,9,12" (default: all, at most 40)')
    p = sub.add_parser("adopt", help="a version made by hand (-unchecked.mp4), shown on the page, marked unchecked")
    p.add_argument("clip")
    p.add_argument("file")
    p.add_argument("how", help="how it was made, in a sentence")
    p = sub.add_parser("wait", help="returns when Claude must act; run it in the background")
    p.add_argument("work")
    p.add_argument("--told", nargs=2, metavar=("CLIP", "TEXT"), help="first, your words on that clip's card")
    p = sub.add_parser("stop")
    p.add_argument("work")
    p = sub.add_parser("marks", help="the photos the user marked on the page, per clip; --clear N once you acted on clip N's")
    p.add_argument("work")
    p.add_argument("--clear", metavar="CLIP")
    p = sub.add_parser("open", help="open the page again")
    p.add_argument("work")
    p.add_argument("--lang", choices=["en", "zh"], default="en")
    a = ap.parse_args()

    if a.cmd == "serve":
        return serve(Path(a.work).resolve(), a.lang)
    if a.cmd in ("wait", "stop", "status", "open", "marks"):
        work = Path(a.work).expanduser().resolve()
        if a.cmd == "marks":
            if a.clear:
                code, msg = call(work, "POST", f"/clip/{a.clear}/unmark", {})
                print(f"clip {a.clear}: its marks cleared on the page" if code == 200 else f"error: {msg}")
                return
            call(work, "GET", "/state")
            said = False
            for f in sorted(work.glob("*/clip.json")):
                c = json.loads(f.read_text())
                marks = c.get("marks") or []
                if not marks:
                    continue
                frames = frames_of(c, work)
                burst = c["offer"]["kind"] == "burst"
                names = ", ".join(f"{k + 1}" + (f" ({frames[k].get('name')})" if burst and frames[k].get("name") else
                                                 f" ({frames[k]['label']})" if not burst else "") for k in marks if k < len(frames))
                print(f"Clip {c['id']}: the user marked {'photos' if burst else 'moments'} {names}; see them: "
                      f"bench.py look {f.parent} --photos {','.join(str(k + 1) for k in marks)}. Once you acted on them: "
                      f"bench.py marks {work} --clear {c['id']} (a note on one with --frame clears its mark)")
                said = True
            if not said:
                print("No photo is marked on the page: the user means something else; ask which, in one question.")
            return
        if a.cmd == "open":
            (work / "bench-opened").unlink(missing_ok=True)
            try:
                last = (work / "bench-lang").read_text().strip()
            except OSError:
                last = a.lang
            i = ensure(work, (info_of(work) or {}).get("lang", last if last in UI else a.lang))
            print(f"the page is open: http://127.0.0.1:{i['port']}/")
            return
        if a.cmd == "stop":
            i = info_of(work)
            code, msg = call(work, "POST", "/stop")
            for _ in range(60):                         # gone before the next command looks for it
                try:
                    os.kill(i["pid"], 0)
                    time.sleep(0.05)
                except (OSError, TypeError):
                    break
            print("stopped" if code == 200 else "no page server running")
            return
        if a.cmd == "status":
            i = info_of(work)
            if not i:
                print("no page server running")
                return
            for f in sorted(work.glob("*/clip.json")):
                c = json.loads(f.read_text())
                print(f"clip {c['id']}: {c['status']}" + (f", {len(c['versions'])} made" if c.get("versions") else ""))
            return
        if a.told:                                      # the words first, even if another wait is running
            call(work, "POST", f"/clip/{a.told[0]}/told", dict(text=a.told[1]))
        pid = work / "bench-wait.pid"
        if waiting(work):
            print("Already waiting in another command: no need to start another.")
            return
        pid.write_text(str(os.getpid()))
        try:
            for e in wait_for(work):
                print(e["text"])
        finally:
            pid.unlink(missing_ok=True)
        return

    d = Path(a.clip).expanduser().resolve()
    work, cid = d.parent, d.name
    if not CLIP.match(cid) or not (d / "check" / "offer.json").exists():
        print(f"error: no check in {d}: run make.py --check --work {d} first")
        sys.exit(1)
    i = info_of(work)
    lang = getattr(a, "lang", None) or (i or {}).get("lang", "en")
    if a.cmd == "look":
        print(f"{look(d, a.photos)} (the bird large, each photo's number as the page shows it, and its name)")
        return
    if a.cmd == "offer":
        # the bird's name alone: a scientific name after it (as names.py printed it before) is not shown
        bird_name = re.sub(r"\s*·\s*[A-Z][a-z]+ [a-z]+(?: [a-z]+)?$", "", a.bird_name.strip())
        claude = dict(out=str(Path(a.output).expanduser().resolve()), motion="flying" if a.flying else "perched",
                      bird=bird_name, bird_en=english_of(bird_name), gone=[g for g in a.gone.split(",") if g],
                      set=parse_sets(a.set), cannot={k: why.strip()[:300] for k, why in a.cannot})
        if any(k not in AI_FRAMES for k in claude["cannot"]) or any(not why for why in claude["cannot"].values()):
            print(f"error: --cannot takes one of {', '.join(AI_FRAMES)}, and why")
            sys.exit(1)
        if Path(claude["out"]).suffix.lower() != ".mp4":
            print("error: -o must end in .mp4")
            sys.exit(1)
        offer = json.loads((d / "check" / "offer.json").read_text())
        probe = fresh(offer, claude, {})
        bad = [k for k, v in claude["set"].items() if not set_one(dict(probe, chosen=dict(probe["chosen"]), by={}), k, v, "chat")]
        bad += [f"--cannot {k} (not offered for this clip)" for k in claude["cannot"]
                if not shown(k, probe) or why_not(k, AI_FRAMES[k][1], probe)]
        if bad:
            print(f"error: not offered for this clip: {', '.join(bad)} (bench.py's settings: {', '.join(SETTINGS)})")
            sys.exit(1)
        tmp = d / "claude.json.tmp"
        tmp.write_text(json.dumps(claude, indent=1, ensure_ascii=False))
        tmp.replace(d / "claude.json")
        if a.ai.strip():
            (work / "bench-ai.txt").write_text(re.sub(r"[^\w .()+-]", "", a.ai.strip())[:60])
        ensure(work, lang)
        code, _ = call(work, "GET", "/state")
        c = json.loads((d / "clip.json").read_text())
        print(f"On the page: clip {cid}" + (f", {bird_name}" if bird_name else "") + ", waiting for the user's Start "
              "(or their answer in the chat).")
        print("\n".join(menu(c, lang, d / "burst")))
        # a second wait returns at once, and wakes Claude for nothing (TRIALS.md, 2026-12-11)
        print("Wait: already running in the background; don't start another." if waiting(work) else
              f"Wait: none running; start one in the background: bench.py wait {work}")
        return
    if i is None:
        ensure(work, lang)
    if a.cmd == "set":
        for k, v in parse_sets(a.pairs).items():
            code, msg = call(work, "POST", f"/clip/{cid}/set", dict(key=k, value=v))
            if code != 200:
                print(f"error: {k}={v}: {msg}")
                sys.exit(1)
        c = json.loads((d / "clip.json").read_text())
        print("Set, and shown on the page:")
        print("\n".join(menu(c, lang, d / "burst")))
    elif a.cmd == "start":
        code, msg = call(work, "POST", f"/clip/{cid}/start")
        if code != 200:
            print(f"error: {msg}")
            sys.exit(1)
        print(f"Clip {cid}: {msg}. Its progress is on the page; bench.py wait returns when it is done.")
    elif a.cmd == "again":
        code, msg = call(work, "POST", f"/clip/{cid}/again")
        if code != 200:
            print(f"error: {msg}")
            sys.exit(1)
        c = json.loads((d / "clip.json").read_text())
        print(f"Clip {cid} is on the page again, with the settings it was last made with:")
        print("\n".join(menu(c, lang, d / "burst")))
    elif a.cmd in ("told", "cancel", "suggest", "note"):
        k, _, v = getattr(a, "pair", "").partition("=")
        body = {"told": dict(text=getattr(a, "text", "")), "cancel": {}, "suggest": dict(key=k, value=v, why=getattr(a, "why", "")),
                "note": dict(text=getattr(a, "text", ""), frame=getattr(a, "frame", None), at=getattr(a, "at", None),
                             problem=getattr(a, "problem", None))}[a.cmd]
        code, msg = call(work, "POST", f"/clip/{cid}/{a.cmd}", body)
        if code != 200:
            print(f"error: {msg}")
            sys.exit(1)
        print({"told": "shown on the page", "note": "pinned on the page",
               "suggest": "shown on the page, beside that setting, for the user to take or not",
               "cancel": f"Clip {cid} stopped; nothing half-made is kept. It is on the page to change and start again."}[a.cmd])
    elif a.cmd == "swap":
        try:
            frames = [int(v) for v in a.frames.split(",") if v.strip()]
        except ValueError:
            frames = []
        code, msg = call(work, "POST", f"/clip/{cid}/swap", dict(frames=frames, why=a.why))
        if code != 200:
            print(f"error: {msg}")
            sys.exit(1)
        print(f"Clip {cid}: made again with the same settings, a real frame in place of frames {a.frames}; the next "
              "version is on the page when done, and bench.py wait returns then.")
    elif a.cmd == "adopt":
        p = Path(a.file).expanduser().resolve()
        if p.suffix.lower() != ".mp4" or not p.stem.endswith("-unchecked") or not p.is_file():
            print("error: a version made by hand is an .mp4 whose name ends -unchecked")
            sys.exit(1)
        f = d / "adopted.json"
        items = json.loads(f.read_text()) if f.exists() else []
        f.write_text(json.dumps(items + [dict(out=str(p), how=a.how)], indent=1, ensure_ascii=False))
        call(work, "GET", "/state")
        print("on the page as an unchecked version")


def run_main() -> None:
    """main, then what Claude has not been told yet (no wait was running): never a finished clip unreported."""
    work = None
    args = [x for x in sys.argv[2:] if not x.startswith("-")]
    if len(sys.argv) > 1 and sys.argv[1] not in ("serve",) and args:
        p = Path(args[0]).expanduser().resolve()
        work = p if (p / "bench.json").exists() or (p / "bench-events.jsonl").exists() or sys.argv[1] in (
            "wait", "stop", "status", "open") else p.parent
        try:
            (work / "bench-claude.at").touch()          # the page: Claude is at work
        except OSError:
            pass
    try:
        main()
    finally:
        if sys.argv[1:2] == ["wait"]:
            work = None
        if work and (work / "bench-events.jsonl").exists():
            told = untold(work)
            if told:
                print("\nAlso, not yet told to you (no wait was running; start one again in the background):")
                print("\n".join(told))


if __name__ == "__main__":
    run_main()
