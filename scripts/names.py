#!/usr/bin/env python3
"""A bird's name as eBird gives it, in the languages the user reads: never a translation of our own.

  sh run.sh names.py "Snail Kite / Rostrhamus sociabilis" ["Osprey / Pandion haliaetus" ...] [--lang zh] [--names en+zh]

One argument per bird: its English name, its scientific name, or both, split by " / "; a name the
user gives goes in too ("白头鹰 / Bald Eagle / Haliaeetus leucocephalus"). Each is looked up in names.tsv, eBird's list
(made by dev/names.py). English names match whatever the spelling (grey or gray, hyphens, an
apostrophe); scientific names on genus and species. Names that agree give the bird. A name since
split into several species (Barn Owl), or an English and a scientific name of two different
species (Northern Harrier / Circus cyaneus: names move), give the candidates: choose by where the
photo was taken, and the user confirms. A name not in the list gives the closest; never make one up.

The languages: --names, which the user chose, kept for next time; else the choice kept; else as the
conversation goes: Chinese first when the user writes Chinese (--lang zh), else English. Nothing of the
Mac's own settings is read (the owner, 2026-12-12). The last line says which, and why.

Prints, per bird, the name to show and the one for the clip's file name; then the setting. Reads only; writes the choice.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _tools import SHARE  # noqa: E402

LIST = Path(__file__).resolve().parent / "names.tsv"
KEPT = SHARE / "settings.json"
FORMS = {"en": "English", "en+zh": "English + 中文", "zh+en": "中文 + English"}
CJK = re.compile(r"[一-鿿]")
MANY = 8                                          # more candidates than this: ask for the full name


def words(name: str) -> tuple[str, ...]:
    """An English name as words, whatever the spelling: Grey/Gray, Night-Heron, Anna's."""
    name = re.sub(r"['’]", "", name.lower())
    return tuple(re.sub(r"\bgrey", "gray", w) for w in re.findall(r"[a-z]+", name))


def latin(name: str) -> str:
    return " ".join(name.lower().split()[:2])     # genus and species; a subspecies is the species


def load() -> list[tuple[str, str, str]]:
    return [tuple(line.split("\t")) for line in LIST.read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#")]


class Names:
    def __init__(self, birds: list[tuple[str, str, str]]):
        self.birds = birds
        self.by_words, self.by_latin, self.by_zh = {}, {}, {}
        for i, (sci, en, zh) in enumerate(birds):
            self.by_words.setdefault(words(en), set()).add(i)
            self.by_latin.setdefault(latin(sci), set()).add(i)
            if zh:
                self.by_zh.setdefault(zh, set()).add(i)

    def match(self, name: str) -> tuple[set[int], bool]:
        """The species a name gives, and whether it is a name since split (Barn Owl: Western,
        Eastern and American Barn Owl), whose old scientific name now means only one of them."""
        name = name.strip()
        if CJK.search(name):
            return set(self.by_zh.get(re.sub(r"\s", "", name), ())), False
        found = self.by_latin.get(latin(name), set()) | self.by_words.get(words(name), set())
        if found or not words(name):
            return found, False
        w = words(name)
        return {i for key, ids in self.by_words.items() if key[-len(w):] == w for i in ids}, True

    def closest(self, name: str) -> list[int]:
        if CJK.search(name):                      # 白头鹰 is nearest 苍头鹰 by its characters: no use
            return []
        keys = {" ".join(k): k for k in self.by_words}
        near = difflib.get_close_matches(" ".join(words(name)), keys, n=3, cutoff=0.75)
        return [min(self.by_words[keys[k]]) for k in near]

    def look(self, given: str) -> dict:
        """One bird: {'bird': i} when the names agree, else the candidates and why."""
        parts = [p for p in re.split(r"\s+/\s+|/", given) if p.strip()]
        found = [m for m in (self.match(p) for p in parts) if m[0]]
        if not found:
            return {"why": "not in eBird's list", "candidates": [i for p in parts for i in self.closest(p)]}
        split = set().union(*(s for s, was_split in found if was_split))
        if len(split) > 1:                        # Barn Owl / Tyto alba: the Latin is the old, wider one
            return {"why": f"a name since split into {len(split)} species", "candidates": sorted(split)}
        sets = [s for s, _ in found]
        both = set.intersection(*sets)
        if len(both) == 1:
            return {"bird": both.pop()}
        if both:
            return {"why": f"{len(both)} species go by that name", "candidates": sorted(both)}
        return {"why": "the names given are different species", "candidates": sorted(set.union(*sets))}


def show(bird: tuple[str, str, str], form: str) -> str:
    """The name to show, in the languages the user reads."""
    sci, en, zh = bird
    if not zh or form == "en":
        return en
    return f"{en} ({zh})" if form == "en+zh" else f"{zh}（{en}）"


def slug(en: str) -> str:
    """The bird in a clip's file name: eBird's English name, lower case, hyphens, for every user
    (Anna's Hummingbird: annas-hummingbird). DECISIONS.md says why not the user's language."""
    plain = unicodedata.normalize("NFKD", en).encode("ascii", "ignore").decode().lower()
    return "-".join(re.findall(r"[a-z0-9]+", re.sub(r"['’]", "", plain)))


def language(chosen: str | None, kept: str | None, lang: str | None) -> tuple[str, str]:
    if chosen:
        return chosen, "your choice, kept for next time"
    if kept in FORMS:
        return kept, "your last choice"
    if lang == "zh":
        return "zh+en", "you write Chinese"
    return "en", "you write English"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("birds", nargs="+", help='one per bird: "English / Scientific", either alone, or a Chinese name')
    ap.add_argument("--lang", choices=["en", "zh"], help="the language the user writes in")
    ap.add_argument("--names", choices=list(FORMS), help="the user's choice of languages for bird names (kept)")
    a = ap.parse_args()

    kept = {}
    if KEPT.exists():
        try:
            kept = json.loads(KEPT.read_text())
        except ValueError:
            kept = {}
    if a.names:
        KEPT.parent.mkdir(parents=True, exist_ok=True)
        KEPT.write_text(json.dumps(kept | {"names": a.names}, indent=1) + "\n")
    form, why = language(a.names, kept.get("names"), a.lang)

    names = Names(load())
    for given in a.birds:
        r = names.look(given)
        if "bird" in r:
            sci, en, _ = names.birds[r["bird"]]
            print(f"{show(names.birds[r['bird']], form)}\n  scientific name: {sci} (for telling birds apart; not shown to the user)"
                  f"\n  in the clip's file name: {slug(en)} (always English; not a setting)")
            continue
        c = r["candidates"]
        if not c:
            print(f"{given}: {r['why']}, nothing close: give its scientific name too, or ask the user; never make a name up")
        elif len(c) > MANY:
            print(f"{given}: {len(c)} species go by that name: give the full name")
        else:
            ask = "closest" if r["why"].startswith("not") else "choose by where the photo was taken, then ask the user"
            print(f"{given}: {r['why']}; {ask}:")
            for i in c:
                print(f"  {show(names.birds[i], form)} · {names.birds[i][0]}")
    other = " or ".join(FORMS[f] for f in FORMS if f != form)
    print(f"A setting for the user, bird names: {FORMS[form]} ({why}); or {other} (--names {' | '.join(FORMS)})")


if __name__ == "__main__":
    main()
