"""CHANGELOG.md: read it, check its form, and make a release's notes from it.

  python3 dev/changelog.py preview v0.3.0 "English summary" "中文摘要"  # the notes cut would give; changes nothing
  python3 dev/changelog.py cut v0.2.1 "English summary" "中文摘要"   # Unreleased moved under v0.2.1
  python3 dev/changelog.py ready v0.2.1    # what dev/release.sh asks before it releases
  python3 dev/changelog.py notes v0.2.0    # the notes it publishes
  python3 dev/changelog.py latest v0.2.0   # latest.txt, published beside them: what setup.sh --update reads
  python3 dev/changelog.py check           # the form (checkdocs.py runs it)

After `cut`, New and Fixed entries may be put in order of importance by hand; `ready` checks that
they are, word for word, the entries Unreleased last held, none added, changed or dropped.

Form: `## Unreleased` first, then `## vX.Y.Z · YYYY-MM-DD` sections, newest first. A version opens
with two summary lines, English then Chinese. Entries sit under `### Headline`, `### New`,
`### Fixed` or `### Small`, each `- English`; a Headline, New or Fixed entry goes on with an
indented Chinese line, as the notes give both. Small entries stay out of the notes but for their
count.

A headline is what a release is for: one entry at most, which a minor release (vX.Y.0) must have,
written when work with one goal begins, or at the release proposal for small changes gathered. Its
summary at release is the headline's title, a few words naming what users see first after updating
(8 English words, 12 Chinese characters at most), and the entry says what they now do differently; an indented `picture: EN.jpg ZH.jpg` line
under it names a picture of it in assets/guide/. The notes open with it, the summary in bold and the picture under it, and list
the New entries after it as "Also new", its pieces.
"""
from __future__ import annotations

import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {"Headline": None, "New": "新内容", "Fixed": "修复", "Small": None}
BOTH = ("Headline", "New", "Fixed")      # entries with a Chinese line, in the notes
PICTURE = re.compile(r"^  picture: (\S+\.(?:jpg|png|webp)) (\S+\.(?:jpg|png|webp))$")
HAN = re.compile(r"[一-鿿]")
HEAD = re.compile(r"^## (Unreleased|v\d+\.\d+\.\d+ · \d{4}-\d{2}-\d{2})$")
SITE = "https://luozm.github.io/bird2clip/"
RAW = "https://github.com/luozm/bird2clip/raw"     # + /TAG/path: the picture as released, for good


def parse(text: str) -> tuple[list[dict], list[str]]:
    """The sections, and what is wrong with the form."""
    out, bad, sec, group = [], [], None, None
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            if not HEAD.match(line):
                bad.append(f"line {n}: a section heading is `## Unreleased` or `## vX.Y.Z · YYYY-MM-DD`")
            sec, group = {"title": line[3:].split(" · ")[0], "summary": [], "groups": {}, "line": n}, None
            out.append(sec)
        elif sec is None or not line.strip():
            continue
        elif line.startswith("### "):
            group = line[4:].strip()
            if group not in GROUPS:
                bad.append(f"line {n}: `### {group}`: a group is New, Fixed or Small")
            sec["groups"].setdefault(group, [])
        elif line.startswith("- ") and group:
            sec["groups"][group].append([line[2:].strip(), None])
        elif PICTURE.match(line) and group == "Headline" and sec["groups"][group]:
            sec["picture"] = PICTURE.match(line).groups()
        elif line.startswith("  ") and group and sec["groups"][group] and HAN.search(line):
            sec["groups"][group][-1][1] = line.strip()
        elif group is None and sec["title"] != "Unreleased":
            sec["summary"].append(line.strip())
        else:
            bad.append(f"line {n}: not an entry, its Chinese line, or a heading: {line.strip()[:60]}")
    if not out or out[0]["title"] != "Unreleased":
        bad.append("the first section is `## Unreleased`")
    for s in out:
        where = f"{s['title']} (line {s['line']})"
        if s["title"] != "Unreleased" and (len(s["summary"]) != 2 or not HAN.search(s["summary"][1])):
            bad.append(f"{where}: opens with two summary lines, English then Chinese")
        for g, entries in s["groups"].items():
            for en, zh in entries:
                if g in BOTH and not zh:
                    bad.append(f"{where}: a {g} entry has no Chinese line: {en[:60]}")
        if len(s["groups"].get("Headline", [])) > 1:
            bad.append(f"{where}: one Headline entry at most, the change the release is for; its pieces go under New")
        if s["title"] == "Unreleased":
            bad += [f"{where}: picture: no assets/guide/{n}" for n in s.get("picture", ())
                    if not (ROOT / "assets/guide" / n).exists()]
    return out, bad


def headline(sec: dict, version: str) -> None:
    """A minor release leads with what it is for."""
    if re.fullmatch(r"v\d+\.\d+\.0", version) and len(sec["groups"].get("Headline", [])) != 1:
        sys.exit(f"error: CHANGELOG.md: {version} is a minor release: it leads with what it is for, one entry "
                 "under `### Headline` in Unreleased (its title is the release's summary; its pieces go under New)")


def title(version: str, en: str, zh: str) -> None:
    """A minor release's summary is its headline's title: a few words, not a sentence."""
    n_en, n_zh = len(en.split()), len(zh.strip("。. "))
    if re.fullmatch(r"v\d+\.\d+\.0", version) and (n_en > 8 or n_zh > 12):
        sys.exit(f"error: {version}'s summary is its headline's title: what users see first after updating, "
                 f"named as they will see it, in at most 8 English words and 12 Chinese characters (here {n_en} "
                 f"and {n_zh}); the headline's entry says the rest (CLAUDE.md, step 4)")


def section(version: str) -> tuple[dict, list[dict]]:
    secs, bad = parse((ROOT / "CHANGELOG.md").read_text())
    if bad:
        sys.exit("error: CHANGELOG.md: " + "; ".join(bad))
    sec = next((s for s in secs if s["title"] == version), None)
    if not sec or not (sec["groups"].get("New") or sec["groups"].get("Fixed")):
        sys.exit(f"error: CHANGELOG.md has no {version} section with a New or Fixed entry")
    return sec, secs


def entries(sec: dict) -> list:
    return sorted((g, en, zh or "") for g, es in sec["groups"].items() for en, zh in es)


def last_unreleased() -> list | None:
    """Unreleased's entries in the newest commit that had any: what the release carries."""
    revs = subprocess.run(["git", "-C", ROOT, "log", "--format=%H", "--", "CHANGELOG.md"],
                          capture_output=True, text=True).stdout.split()
    for rev in revs:
        secs = parse(subprocess.run(["git", "-C", ROOT, "show", f"{rev}:CHANGELOG.md"],
                                    capture_output=True, text=True).stdout)[0]
        if secs and secs[0]["title"] == "Unreleased" and any(secs[0]["groups"].values()):
            return entries(secs[0])
    return None


def ready(version: str) -> None:
    sec, secs = section(version)
    if any(secs[0]["groups"].values()):
        sys.exit("error: CHANGELOG.md: Unreleased still has entries; move them under the version first")
    if secs[1] is not sec:
        sys.exit(f"error: CHANGELOG.md: {version} is not the newest section, right under Unreleased")
    want = last_unreleased()
    headline(sec, version)
    title(version, *sec["summary"])
    if want is not None and entries(sec) != want:
        sys.exit(f"error: CHANGELOG.md: {version}'s entries are not the ones Unreleased held: "
                 "a release may reorder them, not add, change or drop one")


def cut_text(text: str, version: str, en: str, zh: str) -> str:
    """CHANGELOG.md with Unreleased's entries, as they are, under a new section for this version."""
    unreleased = parse(text)[0][0]
    if not any(unreleased["groups"].values()):
        sys.exit("error: CHANGELOG.md: Unreleased is empty; nothing to release")
    if not (unreleased["groups"].get("New") or unreleased["groups"].get("Fixed")):   # what the release itself asks (section)
        sys.exit("error: CHANGELOG.md: Unreleased has no New or Fixed entry, which a release carries: Small changes "
                 "wait for one, or one users should be told of is Fixed or New")
    headline(unreleased, version)
    title(version, en, zh)
    start = text.index("## Unreleased\n") + len("## Unreleased\n")
    end = text.find("\n## ", start)
    body = text[start:end if end >= 0 else len(text)].strip("\n")
    head = f"## {version} · {datetime.date.today():%Y-%m-%d}\n\n{en}\n{zh}\n\n{body}\n"
    return text[:start] + "\n" + head + (text[end:] if end >= 0 else "")


def cut(version: str, en: str, zh: str) -> None:
    """Move Unreleased's entries under this version: first of all, the bird names brought up to
    eBird's newest, so that goes out in this release's notes."""
    if subprocess.run([sys.executable, str(ROOT / "dev/names.py"), "--check"]).returncode:
        sys.exit(1)
    p = ROOT / "CHANGELOG.md"
    p.write_text(cut_text(p.read_text(), version, en, zh))


def preview(version: str, en: str, zh: str) -> str:
    """The notes `cut` with these words would give, before anything is moved."""
    secs, _ = parse(cut_text((ROOT / "CHANGELOG.md").read_text(), version, en, zh))
    return render(secs[1], version)


def notes(version: str) -> str:
    return render(section(version)[0], version)


def render(sec: dict, version: str) -> str:
    link = "https://github.com/luozm/bird2clip/blob/main/CHANGELOG.md"
    small = len(sec["groups"].get("Small", []))
    top = sec["groups"].get("Headline", [])
    en = [f"**{sec['summary'][0]}**", ""]
    zh = [f"**{sec['summary'][1]}**", ""]
    for e, z in top:
        en += [e, ""]
        zh += [z, ""]
    if sec.get("picture"):
        en += [f"![{sec['summary'][0]}]({RAW}/{version}/assets/guide/{sec['picture'][0]})", ""]
        zh += [f"![{sec['summary'][1]}]({RAW}/{version}/assets/guide/{sec['picture'][1]})", ""]
    for g in ("New", "Fixed"):
        if sec["groups"].get(g):
            also = g == "New" and top
            en += [f"**{'Also new' if also else g}**", *(f"- {e}" for e, _ in sec["groups"][g]), ""]
            zh += [f"**{'其他新内容' if also else GROUPS[g]}**", *(f"- {z}" for _, z in sec["groups"][g]), ""]
    if small:
        en.append(f"And {small} smaller change{'s' if small > 1 else ''}: see the [changelog]({link}).")
        zh.append(f"另有 {small} 处小改动，见 [CHANGELOG]({link})。")
    en.append(f"Install or update: {SITE}")
    zh.append(f"安装或更新：{SITE}?lang=zh")
    return "\n".join(en + ["", "---", ""] + zh) + "\n"


if __name__ == "__main__":
    if sys.argv[1:2] == ["notes"] and len(sys.argv) == 3:
        print(notes(sys.argv[2]), end="")
    elif sys.argv[1:2] == ["latest"] and len(sys.argv) == 3:
        # three lines, which every installed copy's setup.sh --update reads, so they never change:
        # the version, its title (the summary) in English, in Chinese
        sec = section(sys.argv[2])[0]
        print(sys.argv[2], *sec["summary"], sep="\n")
    elif sys.argv[1:2] == ["ready"] and len(sys.argv) == 3:
        ready(sys.argv[2])
    elif sys.argv[1:2] == ["cut"] and len(sys.argv) == 5:
        cut(*sys.argv[2:5])
    elif sys.argv[1:2] == ["preview"] and len(sys.argv) == 5:
        print(preview(*sys.argv[2:5]), end="")
    elif sys.argv[1:2] == ["check"]:
        problems = parse((ROOT / "CHANGELOG.md").read_text())[1]
        print("\n".join(f"error: CHANGELOG.md: {p}" for p in problems) or "changelog: PASS")
        sys.exit(1 if problems else 0)
    else:
        sys.exit(__doc__)
