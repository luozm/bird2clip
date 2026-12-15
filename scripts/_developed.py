"""Which of a burst's photos are already developed from the RAW, for the same settings: a remake
uses them as they are, where developing again took minutes (TRIALS.md, 2026-12-11: the second
version of a 51-photo landing developed all 51 again, 4 of its 7 minutes).

bursts.py export --develop records what it developed in OUT/developed.json, after the last photo
is written: the photos' names in order, the dark-bird lift and the detail (noise reduction), and a
fingerprint of the code that develops. A later export of photos inside that run, with the same
three, takes the developed photos; anything else develops the whole run again, so one clip's
photos always share one tone curve. make.py and the page ask the same before a make, for its time.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORD = "developed.json"


def code() -> str:
    """What decides how a photo is developed: a change to any of it develops again."""
    h = hashlib.sha256()
    for name in ("develop.py", "_birdlight.py"):
        h.update((HERE / name).read_bytes())
    return h.hexdigest()[:16]


def ready(out: Path, first: str, last: str, lift: float, detail: float) -> bool:
    """Every photo from first to last already developed in out/dev, for this lift and detail."""
    try:
        r = json.loads((Path(out) / RECORD).read_text())
        names = r["names"]
        i, j = names.index(first), names.index(last)
    except (OSError, ValueError, KeyError, TypeError):
        return False
    if r.get("code") != code() or float(r.get("lift")) != float(lift) or float(r.get("detail")) != float(detail) or i > j:
        return False
    return all((Path(out) / "dev" / f"{n}.jpg").is_file() for n in names[i:j + 1])


def forget(out: Path) -> None:
    """Before developing again: no record, and no photo of an earlier run left to count."""
    (Path(out) / RECORD).unlink(missing_ok=True)
    dev = Path(out) / "dev"
    if dev.is_dir():
        for p in dev.glob("*.jpg"):
            p.unlink()


def record(out: Path, names: list[str], lift: float, detail: float, said: str = "") -> None:
    """said: develop.py's line on how far it lifted the bird, said again when the photos are taken again."""
    (Path(out) / RECORD).write_text(json.dumps(dict(names=names, lift=float(lift), detail=float(detail), code=code(),
                                                    said=said)))


def said(out: Path) -> str:
    try:
        return str(json.loads((Path(out) / RECORD).read_text()).get("said") or "")
    except (OSError, ValueError):
        return ""
