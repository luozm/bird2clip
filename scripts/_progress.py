"""How far make.py has got, for the workbench page: each WORK/<n>/progress.json holds the step it is
on, a bar and roughly how long is left, kept up to date every 2 s while it works, so the user can
see what is going on during a minutes-long run without Claude spending a message on it. A Mac
notification says when each clip is ready. Each step's time is learned against its estimate, so
the next estimate on this Mac is closer. What was done is Claude's to say, in the chat.
BIRD2CLIP_QUIET=1 (or make.py --no-page) leaves the notification out, and teaches no times.
"""
from __future__ import annotations

import json
import os
import statistics
import subprocess
import threading
import time
from pathlib import Path

from _tools import SHARE

TIMES = SHARE / "times.json"            # each step's time against its estimate, this Mac's last few runs

WORDS = {
    "en": dict(
        min="{n} min", sec="{n} s", notify_ok="{f} is ready", notify_bad="{f} stopped",
        find="Finding the burst", develop="Developing {n} photos from the RAW", jpegs="Reading the {n} in-camera JPEGs",
        again="The {n} photos developed last time",
        follow="Following the bird", hold="Holding it steady", fill="Filling the {n} frames the camera skipped",
        smooth="Smoothing to {fps} frames a second", slow="Making it slow motion", dark="Brightening the dark bird",
        finish="Colour and finishing", check="Checking the clip", trim="Cutting out the part you chose",
        bird="Finding the bird", hold2="Holding it steady, in a smaller frame",
        getting_ready="getting ready: finding the bird, matching the camera's colour",
    ),
    "zh": dict(
        min="{n} 分钟", sec="{n} 秒", notify_ok="已完成：{f}", notify_bad="已停止：{f}",
        find="找到这组连拍", develop="RAW 处理（{n} 张）", jpegs="读取机内 JPEG（{n} 张）",
        again="沿用上次处理好的 RAW（{n} 张）",
        follow="让画面跟随鸟", hold="稳住画面", fill="AI 补帧：相机漏拍的 {n} 帧", smooth="AI 补到每秒 {fps} 帧",
        slow="做慢动作", dark="深色的鸟提亮", finish="调色、收尾", check="检查成片", trim="剪出你要的片段",
        bird="找鸟", hold2="稳住画面（裁小一点）",
        getting_ready="准备中：先找鸟，再对好相机的颜色",
    ),
}


def ratios() -> dict:
    try:
        return json.loads(TIMES.read_text())
    except (OSError, ValueError):
        return {}


def tuned(key: str, est: float) -> float:
    """A step's estimate, scaled by how long it took on this Mac against its estimate (the median of
    its last runs); as estimated until it has run here."""
    r = ratios().get(key)
    return est * statistics.median(r) if r else est


def learn(steps: list[dict]) -> None:
    """Keep each finished step's time against its estimate, the last 8 per step."""
    r = ratios()
    for s in steps:
        if s.get("raw") and s.get("t0") and s.get("t1"):
            r[s["key"]] = (r.get(s["key"], []) + [round((s["t1"] - s["t0"]) / s["raw"], 3)])[-8:]
    try:
        TIMES.parent.mkdir(parents=True, exist_ok=True)
        TIMES.write_text(json.dumps(r))
    except OSError:
        pass


def say(lang: str, key: str, **kw) -> str:
    return WORDS.get(lang, WORDS["en"])[key].format(**kw)


def clock(secs: int) -> str:
    return f"{secs // 60}:{secs % 60:02d}" if secs >= 60 else f"{secs} s"


def span(lang: str, s: float) -> str:
    return say(lang, "min", n=round(s / 60)) if s >= 90 else say(lang, "sec", n=max(5, round(s / 5) * 5))


class Progress:
    def __init__(self, work: Path, out: Path, lang: str = "en", quiet: bool = False):
        self.work, self.out, self.lang = work, out, lang
        self.quiet = quiet or os.environ.get("BIRD2CLIP_QUIET") == "1"
        self.lock = threading.Lock()
        self.steps: list[dict] = []                 # {key, label, est, count: (folder, total) | None, t0, t1}
        self.planned = False                        # before the plan (finding the burst) the share done means nothing
        self.state = dict(file=out.name, out=str(out), started=time.time(), status="running", note="", poster=None)
        self.save()
        threading.Thread(target=self._tick, daemon=True).start()

    def plan(self, steps: list[tuple]) -> None:
        """The steps still to come: (key, label, seconds, count) with count (folder, total) or None."""
        with self.lock:
            self.planned = True
            done = [s for s in self.steps if s["t0"]]
            self.steps = done + [dict(key=k, label=l, est=tuned(k, e), raw=e, count=c, t0=None, t1=None) for k, l, e, c in steps]
        self.save()

    def start(self, key: str, label: str | None = None, est: float = 5, count=None) -> None:
        now = time.time()
        with self.lock:
            for s in self.steps:
                if s["t0"] and not s["t1"]:
                    s["t1"] = now
            hit = next((s for s in self.steps if s["key"] == key and not s["t0"]), None)
            if hit is None:                         # a step the plan did not know: before the rest
                hit = dict(key=key, label=label or key, est=est, count=count, t0=None, t1=None)
                at = next((i for i, s in enumerate(self.steps) if not s["t0"]), len(self.steps))
                self.steps.insert(at, hit)
            if label:
                hit["label"] = label
            hit["t0"] = now
        self.save()

    def finish(self, ok: bool, note: str = "", poster: Path | None = None) -> None:
        now = time.time()
        with self.lock:
            for s in self.steps:
                if s["t0"] and not s["t1"]:
                    s["t1"] = now
            self.steps = [s for s in self.steps if s["t0"]]
            self.state.update(status="done" if ok else "stopped", note=note, poster=str(poster) if poster else None)
        self.save()
        if ok and not self.quiet:                   # a made-up test clip (quiet) would teach it wrong times
            learn(self.steps)
        if not self.quiet:
            text = say(self.lang, "notify_ok" if ok else "notify_bad", f=self.out.name)
            subprocess.run(["osascript", "-e", f'display notification {json.dumps(text)} with title "Bird2Clip" '
                            f'sound name "Glass"'], capture_output=True)

    def _fraction(self, s: dict, now: float) -> float:
        if s["count"]:
            folder, total = s["count"]
            n = len(list(Path(folder).glob("*.jpg"))) if Path(folder).is_dir() else 0
            return min(n / max(total, 1), 0.99)
        return min((now - s["t0"]) / max(s["est"], 1), 0.95)

    def _tick(self) -> None:
        while True:
            time.sleep(2)
            if self.state["status"] != "running":     # finished while asleep: its folder may be gone
                return
            try:
                self.save()
            except OSError:
                return

    def save(self) -> None:
        with self.lock:                             # the ticker and the main thread both write
            self._save()

    def _save(self) -> None:
        now = time.time()
        spent = left = 0.0
        rows = []
        for s in self.steps:
            if s["t1"]:
                spent += s["t1"] - s["t0"]
                rows.append(dict(label=s["label"], state="done", secs=round(s["t1"] - s["t0"])))
            elif s["t0"]:
                f = self._fraction(s, now)
                took = now - s["t0"]
                # counted steps go by their rate once a tenth is done; the rest by the estimate
                total = took / f if s["count"] and f >= 0.1 else max(s["est"], took * 1.1)
                spent += took
                left += max(total - took, 0)
                made = len(list(Path(s["count"][0]).glob("*.jpg"))) if s["count"] and Path(s["count"][0]).is_dir() else 0
                # before the first photo, developing finds the bird and matches the camera's colour: name it
                extra = ("" if not s["count"] else f"{made}/{s['count'][1]}" if made or s["key"] != "export"
                         else say(self.lang, "getting_ready"))
                rows.append(dict(label=s["label"], state="now", secs=round(took), extra=extra))
            else:
                left += s["est"]
                rows.append(dict(label=s["label"], state="next"))
        card = dict(self.state, steps=rows, fraction=1.0 if self.state["status"] != "running" else
                    spent / max(spent + left, 1) if self.planned else 0.0, left=round(left), updated=now,
                    planned=self.planned)
        tmp = self.work / "progress.json.tmp"
        tmp.write_text(json.dumps(card))
        tmp.replace(self.work / "progress.json")

