#!/usr/bin/env python3
"""Make scripts/names.tsv, the bird names Bird2Clip shows, from eBird's published file of all
common names. eBird publishes new names each autumn; dev/release.sh runs --check and refuses a
release that would ship older ones, so the list is brought up to date when users would get it.

  python3 dev/names.py             # download eBird's newest file and make the list from it
  python3 dev/names.py FILE.xlsx   # make it from a file already downloaded
  python3 dev/names.py --check     # exit 1 when eBird has newer names than the list

The file: "Download all common names for the vYYYY of the taxonomy" on eBird's page (PAGE below),
a Box link that changes each year, so it is read from the page each time. Its Fleshed tab holds
the names as eBird and Merlin show them. Keeps species only: scientific, English and Simplified
Chinese names, in eBird's order, under the citation eBird asks for. Prints how many species, how
many have a Chinese name, and what changed against the list it replaces. Standard library only:
an .xlsx is zipped XML.
"""
from __future__ import annotations

import re
import sys
import tempfile
import urllib.request
import zipfile
from datetime import date
from pathlib import Path
from xml.etree.ElementTree import iterparse

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "scripts/names.tsv"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
PAGE = "https://support.ebird.org/support/solutions/articles/48000804865"
LINK = re.compile(r'<a [^>]*href="https://([\w.-]*box\.com)/s/(\w+)"[^>]*>(?:\s|&nbsp;)*Download all common names'
                  r'(?:\s|&nbsp;)*</a>(?:\s|&nbsp;)*for the v(\d{4})')
COLUMNS = {"sci_name": "scientific", "primary_com_name": "English", "Chinese, Simple": "Chinese"}


def sheet(z: zipfile.ZipFile, name: str) -> str:
    wb, rels = z.read("xl/workbook.xml").decode(), z.read("xl/_rels/workbook.xml.rels").decode()
    rid = re.search(rf'<sheet [^>]*name="{re.escape(name)}"[^>]*r:id="([^"]+)"', wb)
    if not rid:
        sys.exit(f"error: no {name} tab: eBird changed the file; read it and update dev/names.py")
    target = re.search(rf'<Relationship [^>]*Id="{rid.group(1)}"[^>]*Target="([^"]+)"', rels) or \
        re.search(rf'<Relationship [^>]*Target="([^"]+)"[^>]*Id="{rid.group(1)}"', rels)
    return "xl/" + target.group(1)


def rows(z: zipfile.ZipFile, name: str):
    """Each row of a tab as {column header: value}."""
    shared = []
    for _, el in iterparse(z.open("xl/sharedStrings.xml")):
        if el.tag == NS + "si":
            shared.append("".join(t.text or "" for t in el.iter(NS + "t")))
            el.clear()
    header = None
    for _, el in iterparse(z.open(sheet(z, name))):
        if el.tag != NS + "row":
            continue
        cells = {}
        for c in el.iter(NS + "c"):
            v = c.find(NS + "v")
            text = shared[int(v.text)] if v is not None and c.get("t") == "s" else \
                v.text if v is not None else "".join(t.text or "" for t in c.iter(NS + "t"))
            cells[re.match(r"[A-Z]+", c.get("r")).group()] = (text or "").strip()
        el.clear()
        if header is None:
            header = cells
            missing = [h for h in [*COLUMNS, "category", "authority_ver"] if h not in header.values()]
            if missing:
                sys.exit(f"error: no {', '.join(missing)} column in {name}: eBird changed the file; update dev/names.py")
            continue
        yield {header[k]: v for k, v in cells.items() if k in header}


def newest() -> tuple[int, str] | None:
    """eBird's newest names: the year, and the file's download link; None when the page can't be read."""
    try:
        with urllib.request.urlopen(PAGE, timeout=30) as r:
            m = LINK.search(r.read().decode("utf-8", "replace"))
    except OSError:
        return None
    return (int(m.group(3)), f"https://{m.group(1)}/shared/static/{m.group(2)}") if m else None


def have() -> int:
    m = re.match(r"# eBird\. (\d{4})\.", OUT.read_text(encoding="utf-8")) if OUT.exists() else None
    return int(m.group(1)) if m else 0


def stale(have: int, newest: int | None, today: date) -> str | None:
    """Why the list is out of date, or None. Without eBird's page, by the date: eBird has
    published by early November each year, so from December last year's list is old."""
    if newest is not None:
        return f"eBird has v{newest} names, the list v{have}" if newest > have else None
    if today.month == 12 and have < today.year:
        return f"eBird's page could not be read, and it is December with the list still v{have}"
    return None


def check() -> None:
    n = newest()
    why = stale(have(), n[0] if n else None, date.today())
    if why:
        sys.exit(f"error: {why}: run python3 dev/names.py, commit it with a Small entry (bird names "
                 f"updated to eBird's newest), and start the release again")
    print(f"names: eBird v{have()}" + ("" if n else " (eBird's page could not be read; not December, so it can wait)"))


def main() -> None:
    if sys.argv[1:] == ["--check"]:
        return check()
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and not sys.argv[1].endswith(".xlsx")):
        sys.exit(__doc__)
    if len(sys.argv) == 2:
        return make(sys.argv[1])
    n = newest()
    if not n:
        sys.exit(f"error: no download link on {PAGE}: download the file by hand and give it")
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "names.xlsx"
        print(f"downloading eBird's v{n[0]} names ...")
        urllib.request.urlretrieve(n[1], f)
        make(str(f))


def make(path: str) -> None:
    z = zipfile.ZipFile(path)
    made = re.search(r"<dcterms:created[^>]*>(\d{4}-\d\d-\d\d)", z.read("docProps/core.xml").decode())
    day = date.fromisoformat(made.group(1)).strftime("%-d %b %Y") if made else "unknown date"
    species, version = [], None
    for r in rows(z, "Fleshed"):
        if r.get("category") == "species":
            version = version or r.get("authority_ver")
            zh = r.get("Chinese, Simple", "")
            species.append((r["sci_name"], r["primary_com_name"], zh if re.search(r"[一-鿿]", zh) else ""))
    if len(species) < 10000:
        sys.exit(f"error: only {len(species)} species: not the whole list")
    old = {}
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            if line and not line.startswith("#"):
                s, e, c = line.split("\t")
                old[s] = (e, c)
    head = [f"# eBird. {version}. The eBird/Clements checklist of Birds of the World: v{version} alternate common "
            f"names, version {day}. Downloaded from {PAGE}",
            "# Made by dev/names.py: scientific, English, Chinese (Simplified) name of each species, in eBird's order."]
    OUT.write_text("\n".join(head + ["\t".join(s) for s in species]) + "\n")
    new = {s: (e, c) for s, e, c in species}
    print(f"{len(species)} species (eBird v{version}, {day}); {sum(1 for *_, c in species if c)} with a Chinese name")
    if old:
        print(f"added {len(new.keys() - old.keys())}, gone {len(old.keys() - new.keys())}, "
              f"renamed {sum(1 for s in new.keys() & old.keys() if new[s] != old[s])}")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
