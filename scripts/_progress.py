"""The progress page make.py keeps up to date while it works, so the user can see what is going
on during a minutes-long run without Claude spending a message on it.

One page per session (WORK/progress.html), one card per clip (each WORK/<n>/progress.json): the
settings as Claude told them (make.py --said), the step it is on, a bar, roughly how long is left,
and when it is done a still from the clip and a link to it; while Claude waits for the user's
answer after a check, the card says to answer in the chat and shows the check's preview. The page
never reloads, which flashes: every 2 s it reads WORK/progress-state.js and puts in place only the
cards that changed, for as long as it is open, so the next clip shows without a reload. The first
check or make of a session opens it, never a second tab, and a Mac notification says when each
clip is ready. What was done is Claude's to say, in the chat. BIRD2CLIP_QUIET=1 (or make.py
--no-page) leaves both out.
"""
from __future__ import annotations

import hashlib
import html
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
        making="Making {n} clip{s}", done_all="All done", left="about {t} left", ready="Ready",
        open="Open the clip", stopped="Stopped. Claude will explain in the chat what to do.", waiting="waiting", note="This page updates by itself. "
        "You can use your Mac for other things meanwhile; a notification says when each clip is ready.",
        done_note="Your clips are in your Movies folder, in Bird2Clip. Please watch each one once before posting.",
        min="{n} min", sec="{n} s", notify_ok="{f} is ready", notify_bad="{f} stopped",
        find="Finding the burst", develop="Developing {n} photos from the RAW", jpegs="Reading the camera's {n} JPEGs",
        follow="Following the bird", hold="Holding it steady", fill="Filling the {n} frames the camera skipped",
        smooth="Smoothing to {fps} frames a second", slow="Making it slow motion", dark="Brightening the dark bird",
        finish="Colour and finishing", check="Checking the clip", trim="Cutting out the part you chose",
        bird="Finding the bird", hold2="Holding it steady, in a smaller frame",
        clip_n="Clip {n}", waiting_head="Waiting for your answer", waiting_chat="Checked. Waiting for your answer in the chat with Claude.",
        told="Claude tells you in the chat what was done.",
        getting_ready="getting ready: finding the bird, matching the camera's colour",
    ),
    "zh": dict(
        making="正在做 {n} 条短片", done_all="都做好了", left="还要大约 {t}", ready="做好了",
        open="打开短片", stopped="停了，Claude 会在对话里说明怎么办。", waiting="等待中", note="这个页面会自己更新。等的时候可以用电脑做别的，"
        "每条做好时会有通知。",
        done_note="短片在 Movies（影片）里的 Bird2Clip 文件夹。发之前请每条自己看一遍。",
        min="{n} 分钟", sec="{n} 秒", notify_ok="做好了：{f}", notify_bad="停了：{f}",
        find="找到这组连拍", develop="用 RAW 出片（{n} 张）", jpegs="读取相机直出（{n} 张）",
        follow="让画面跟随鸟", hold="稳住画面", fill="补上相机漏拍的 {n} 帧", smooth="补到每秒 {fps} 帧",
        slow="做慢动作", dark="深色的鸟提亮", finish="调色、收尾", check="检查成片", trim="剪出你要的片段",
        bird="找鸟", hold2="稳住画面（裁小一点）",
        clip_n="第 {n} 条", waiting_head="等你回复", waiting_chat="提前检查过了。等你在对话里回复 Claude。",
        told="做了什么，Claude 会在对话里说。",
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
    def __init__(self, work: Path, out: Path, lang: str = "en", quiet: bool = False, said: str = ""):
        self.work, self.out, self.lang = work, out, lang
        self.quiet = quiet or os.environ.get("BIRD2CLIP_QUIET") == "1"
        self.page = work.parent / "progress.html"
        self.lock = threading.Lock()
        self.steps: list[dict] = []                 # {key, label, est, count: (folder, total) | None, t0, t1}
        self.state = dict(file=out.name, out=str(out), started=time.time(), status="running", note="", poster=None,
                          said=said)
        fresh = not self.page.exists()              # once per session: a second tab of the same page read as strange
        self.save()
        if fresh and not self.quiet:
            subprocess.run(["open", str(self.page)], capture_output=True)
        threading.Thread(target=self._tick, daemon=True).start()

    def plan(self, steps: list[tuple]) -> None:
        """The steps still to come: (key, label, seconds, count) with count (folder, total) or None."""
        with self.lock:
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
        if True:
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
                        spent / max(spent + left, 1), left=round(left), updated=now)
        tmp = self.work / "progress.json.tmp"
        tmp.write_text(json.dumps(card))
        tmp.replace(self.work / "progress.json")
        render(self.page, self.lang)


def waiting(work: Path, lang: str, quiet: bool = False) -> None:
    """After a check, while Claude waits for the user's answer: this clip's card says so and shows the
    check's preview; the page opens if this session has none yet."""
    page = work.parent / "progress.html"
    sheet = work / "check" / "sheet.jpg"
    card = dict(file=say(lang, "clip_n", n=work.name), out="", started=time.time(), status="waiting", note="", poster=None,
                preview=str(sheet) if sheet.exists() else None, said="", steps=[], fraction=0, left=0, updated=time.time())
    fresh = not page.exists()
    try:
        (work / "progress.json").write_text(json.dumps(card))
        render(page, lang)
    except OSError:
        return
    if fresh and not (quiet or os.environ.get("BIRD2CLIP_QUIET") == "1"):
        subprocess.run(["open", str(page)], capture_output=True)


def render(page: Path, lang: str) -> None:
    """The page, from every clip's card in this session (the last 12 hours)."""
    cards = []
    for p in sorted(page.parent.glob("*/progress.json")):
        try:
            c = json.loads(p.read_text())
        except (OSError, ValueError):
            continue
        if time.time() - c.get("updated", 0) < 12 * 3600:
            c["dir"] = p.parent.name
            cards.append(c)
    cards.sort(key=lambda c: c["started"])
    running = any(c["status"] == "running" for c in cards)
    waits = any(c["status"] == "waiting" for c in cards)
    w = lambda k, **kw: html.escape(say(lang, k, **kw))  # noqa: E731
    head = (w("making", n=len(cards), s="" if len(cards) == 1 else "s") if running else w("waiting_head") if waits
            else w("done_all"))
    out, live = [], []
    for c in cards:
        state = c["status"]
        bar = f'<div class="bar"><div style="width:{100 * c["fraction"]:.0f}%"></div></div>' if state == "running" else ""
        sub = (w("left", t=span(lang, c["left"])) if state == "running" else w("waiting_chat") if state == "waiting" else
               w("ready") if state == "done" else w("stopped"))     # the reason is Claude's to explain
        steps = "".join(
            f'<li class="{s["state"]}">{html.escape(s["label"])}'
            + (f' <span>{clock(s["secs"])}</span>' if s["state"] == "done" else
               f' <span>{html.escape(s.get("extra") or "")} {s["secs"] // 60}:{s["secs"] % 60:02d}</span>' if s["state"] == "now"
               else "") + "</li>" for s in c["steps"])
        still = (f'<a href="file://{html.escape(c["out"])}"><img src="{html.escape(c["dir"])}/poster.jpg" alt=""></a>'
                 if state == "done" and c.get("poster") else "")
        link = (f'<p class="clip">{html.escape(c["note"])} · <a href="file://{html.escape(c["out"])}">{w("open")}</a>'
                f' · {w("told")}</p>' if state == "done" else "")
        pv = c.get("preview") if state == "waiting" else None
        preview = (f'<a href="file://{html.escape(pv)}"><img class="preview" src="{html.escape(os.path.relpath(pv, page.parent))}" '
                   f'alt=""></a>' if pv and Path(pv).exists() else "")
        said = f'<p class="said">{html.escape(c["said"])}</p>' if c.get("said") else ""
        inner = (f'<h2>{html.escape(c["file"])}</h2>{said}<p class="sub">{sub}</p>{bar}{preview}{still}{link}'
                 f'<ul>{steps}</ul>')
        cid, h = f'c-{html.escape(c["dir"])}', hashlib.sha1(f"{state}{inner}".encode()).hexdigest()[:12]
        out.append(f'<section id="{cid}" data-h="{h}" class="{state}">{inner}</section>')
        live.append([cid, h, out[-1]])
    note = say(lang, "note") if running else "" if waits else say(lang, "done_note")
    title = f"Bird2Clip · {html.unescape(head)}"
    v = hashlib.sha1(json.dumps([title, note, live]).encode()).hexdigest()[:12]
    page_html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Bird2Clip · {head}</title>
<style>
body {{ font: 16px/1.5 -apple-system, "PingFang SC", sans-serif; background: #f7f6f2; color: #1d211c;
  max-width: 720px; margin: 32px auto; padding: 0 20px; }}
h1 {{ font-size: 26px; margin: 0 0 4px; }} .note {{ color: #5d625a; margin: 0 0 24px; }}
section {{ background: #fff; border: 1px solid #e2e0d8; border-radius: 14px; padding: 18px 20px; margin-bottom: 16px; }}
h2 {{ font-size: 18px; margin: 0; }} .sub {{ margin: 2px 0 10px; color: #5d625a; }}
.stopped .sub {{ color: #a33a2a; }} .done .sub {{ color: #2e6b3f; font-weight: 600; }}
.waiting .sub {{ color: #8a5a00; font-weight: 600; }} .said {{ margin: 2px 0 0; font-size: 14px; color: #5d625a; }}
.bar {{ height: 10px; background: #e6e9e1; border-radius: 5px; overflow: hidden; margin-bottom: 12px; }}
.bar div {{ height: 100%; background: #2e6b3f; transition: width 1s; }}
ul {{ list-style: none; padding: 0; margin: 0; font-size: 15px; }}
li {{ padding: 2px 0 2px 24px; position: relative; color: #8a8e86; }}
li::before {{ position: absolute; left: 0; }}
li.done {{ color: #1d211c; }} li.done::before {{ content: "✓"; color: #2e6b3f; }}
li.now {{ color: #1d211c; font-weight: 600; }} li.now::before {{ content: "●"; color: #2e6b3f; }}
li.next::before {{ content: "○"; }} li span {{ color: #8a8e86; font-weight: 400; margin-left: 6px; }}
img {{ max-width: 100%; width: 360px; max-height: 270px; object-fit: contain; object-position: left;
  border-radius: 8px; display: block; margin: 4px 0 8px; }}
img.preview {{ width: 100%; max-height: none; }}
.clip {{ margin: 0 0 10px; }} a {{ color: #2e6b3f; }}
</style></head><body data-v="{v}"><h1 id="h">Bird2Clip · {head}</h1><p class="note" id="n">{html.escape(note)}</p>
<div id="cards">{"".join(out)}</div>
<script>
var fails = 0;
function B2C(s) {{                       // the latest state: only the cards that changed are put in place
  fails = 0;
  if (s.v === document.body.dataset.v) return;
  document.body.dataset.v = s.v;
  document.title = s.title;
  document.getElementById("h").textContent = s.title;
  document.getElementById("n").textContent = s.note;
  var box = document.getElementById("cards"), keep = {{}};
  s.cards.forEach(function (c) {{
    keep[c[0]] = 1;
    var el = document.getElementById(c[0]);
    if (!el) {{ el = document.createElement("section"); el.id = c[0]; box.appendChild(el); }}
    if (el.dataset.h !== c[1]) el.outerHTML = c[2];
  }});
  Array.prototype.slice.call(box.children).forEach(function (el) {{ if (!keep[el.id]) el.remove(); }});
}}
setInterval(function () {{
  var t = document.createElement("script");
  t.src = "progress-state.js?" + Date.now();
  t.onload = function () {{ t.remove(); }};
  t.onerror = function () {{ t.remove(); if (++fails > 3) location.reload(); }};   // a browser that won't: reloads
  document.head.appendChild(t);
}}, 2000);
</script></body></html>"""
    state = "window.B2C && B2C(" + json.dumps(dict(v=v, title=title, note=note, cards=live)) + ");\n"
    for f, text in ((page, page_html), (page.with_name("progress-state.js"), state)):
        tmp = f.with_suffix(".tmp")
        tmp.write_text(text)
        tmp.replace(f)
