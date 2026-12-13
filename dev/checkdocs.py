"""Check the docs against CLAUDE.md's "Where things live": each thing is written once.

  python3 dev/checkdocs.py [--base REF] [--staged [--message FILE]]

--staged reads the docs as they are about to be committed (the commit hook), not the folder.

1. No passage of 10 words (16 Chinese characters) or more is in two docs: a copy drifts.
   Commands, code and TRIALS.md are left out. Copies older than this check are counted in KNOWN,
   which only shrinks (dev/ROADMAP.md).
2. The commands SKILL.md and references/ show: scripts run with `uv run`, never `python3` (on a
   Mac without Apple's developer tools that pops up an installer); ffmpeg-skill only through
   `BC/fs.py`, which puts our ffmpeg first; and each of its tools but check names its output
   (-o), as without it the tool writes beside its input, in the photo library or OUT.
3. TRIALS.md only grows: no line of an entry in the last commit's TRIALS.md (or --base's) is
   changed or removed; nor a line of a released version in CHANGELOG.md.
4. CHANGELOG.md has its form (dev/changelog.py).
5. Every text a user reads (SKILL.md, talk.md, zh.md, the READMEs, the guide and its install page,
   the progress page, the issue forms, CHANGELOG.md's Unreleased) uses references/terms.md's words:
   none of its Never words, but inside the forms the table gives (Finder（访达）, not 访达 alone).
6. With --message (the commit hook): a commit that changes what users install (the scripts
   but the self-test, vendor/, SKILL.md, references/) adds to CHANGELOG.md, or its message says
   why not on a line `Changelog: none (why)`.
Reads only. Exit 0 when all hold.
"""
import itertools
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ["CLAUDE.md", "SKILL.md", "README.md", "README.zh-CN.md", "CONTRIBUTING.md", "SECURITY.md", "dev/PRODUCT.md", "dev/DECISIONS.md",
        "dev/ROADMAP.md", "dev/TEST-MATERIAL.md", "dev/LAUNCH.md", "references/talk.md", "references/zh.md",
        "references/chain.md", "references/lessons.md", "references/first-time.md",
        "assets/guide/install.txt"]   # not terms.md: its words are for reuse
WORDS, HAN = 10, 16
KNOWN = {                                # copies older than this check, per pair of docs: only shrinks
    ("SKILL.md", "references/talk.md"): 1,
    ("SKILL.md", "references/chain.md"): 2,
    ("README.md", "dev/ROADMAP.md"): 1,
    ("dev/DECISIONS.md", "dev/ROADMAP.md"): 2,
}


STAGED = "--staged" in sys.argv


def read(f: str) -> str:
    if STAGED:
        r = subprocess.run(["git", "-C", ROOT, "show", f":{f}"], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else ""
    return (ROOT / f).read_text() if (ROOT / f).exists() else ""


def listed(folder: str) -> list[str]:
    if STAGED:
        r = subprocess.run(["git", "-C", ROOT, "ls-files", "--", folder], capture_output=True, text=True)
        return sorted(r.stdout.split())
    return sorted(str(p.relative_to(ROOT)) for p in (ROOT / folder).glob("*"))


def tokens(text: str) -> list[str]:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)          # frontmatter
    text = re.sub(r"```.*?```", " ", text, flags=re.S)                  # code blocks
    text = re.sub(r"`[^`]*`|https?://\S+|\[|\]\([^)]*\)", " ", text)     # code, links
    return re.findall(r"[\u4e00-\u9fff]|[a-z0-9'%]+(?:[.-][a-z0-9]+)*", text.lower())


def passages(toks: list[str]) -> dict[str, int]:
    out = {}
    for i in range(len(toks)):
        n = HAN if re.match(r"[\u4e00-\u9fff]", toks[i]) else WORDS
        w = toks[i:i + n]
        if len(w) == n:
            out.setdefault(" ".join(w), i)
    return out


def copies() -> list[str]:
    found, P = [], {f: passages(tokens(read(f))) for f in DOCS}
    for a, b in itertools.combinations(DOCS, 2):
        shared = sorted((P[a][s], s) for s in set(P[a]) & set(P[b]))
        runs, last = [], -99
        for pos, s in shared:
            if pos - last > WORDS:
                runs.append(s)
            last = pos
        if len(runs) > KNOWN.get((a, b), 0):
            found += [f"{a} and {b} both say: \"{s} ...\"" for s in runs]
        elif len(runs) < KNOWN.get((a, b), 0):
            found.append(f"{a} and {b} share {len(runs)} passage(s) now: lower KNOWN to match")
    return found


def agent_commands() -> list[str]:
    found = []
    for f in ["SKILL.md", *(f for f in listed("references") if f.endswith(".md"))]:
        for span in re.findall(r"`([^`]*)`", read(f)):
            cmd = " ".join(span.split())[:90]
            if re.search(r"(^|\s)python3\s", span):
                found.append(f"{f}: run it with uv run, not python3: `{cmd}`")
            if re.search(r"uv run BC/", span):
                found.append(f"{f}: run it as sh BC/run.sh, which finds the uv setup.sh installed: `{cmd}`")
            if "FS/" in span:
                found.append(f"{f}: ffmpeg-skill only through BC/fs.py: `{cmd}`")
            m = re.search(r"fs\.py ([a-z]+)\b", span)
            if m and m.group(1) != "check" and not re.search(r"(^|\s)-o\s", span + " "):
                found.append(f"{f}: an ffmpeg-skill command with no -o writes beside its input: `{cmd}`")
    return found


def shrunk(base: str, f: str, start: str) -> list[str]:
    """Lines of f, from its first line starting with start, that base had and f no longer has."""
    old = subprocess.run(["git", "-C", ROOT, "show", f"{base}:{f}"], capture_output=True, text=True)
    if old.returncode:
        return []
    lines = old.stdout.splitlines()
    first = next((i for i, line in enumerate(lines) if line.startswith(start)), len(lines))   # what is above may change
    have = set(read(f).splitlines())
    return [f"{Path(f).name} lost or changed: \"{line[:70]}\"" for line in lines[first:] if line.strip() and line not in have]


def changelog_form() -> list[str]:
    sys.path.insert(0, str(ROOT / "dev"))
    from changelog import parse
    return [f"CHANGELOG.md: {p}" for p in parse(read("CHANGELOG.md"))[1]]


USERS_READ = ["SKILL.md", "references/talk.md", "references/zh.md", "references/first-time.md", "README.md", "README.zh-CN.md",
              "assets/guide/index.html", "assets/guide/install.txt", "scripts/_progress.py", "scripts/bench.py", "scripts/bench.html"]


def words() -> list[str]:
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in read("references/terms.md").splitlines()
            if line.startswith("|") and not line.startswith("|---")][1:]
    forms = sorted({c for r in rows for c in r[2:4] if len(c) > 2}, key=len, reverse=True)   # "AI" alone would mask "AI 插帧"
    never = [(w, r[3] or r[2]) for r in rows if len(r) > 4 for w in r[4].split(", ") if w]
    texts = [(f, read(f)) for f in USERS_READ + listed(".github/ISSUE_TEMPLATE")]
    log = read("CHANGELOG.md")
    texts.append(("CHANGELOG.md", log[log.find("## Unreleased"):log.find("\n## v")]))
    found = []
    for f, text in texts:
        for form in forms:
            text = text.replace(form, " ")
        found += [f"{f}: says \"{w}\"; references/terms.md has \"{say}\"" for w, say in never if w in text]
    return found


INSTALLED = ("scripts/", "vendor/", "references/", "SKILL.md")


def unexplained(message: str) -> list[str]:
    files = subprocess.run(["git", "-C", ROOT, "diff", "--cached", "--name-only"], capture_output=True, text=True).stdout.split()
    users = [f for f in files if f.startswith(INSTALLED) and f != "scripts/selftest.py"]
    said = re.search(r"^Changelog: none \(.+\)", Path(message).read_text(), re.M)
    if users and "CHANGELOG.md" not in files and not said:
        return [f"this commit changes what users install ({', '.join(users[:3])}{' ...' if len(users) > 3 else ''}): "
                "add an entry under Unreleased in CHANGELOG.md (New, Fixed or Small), or say why not in the "
                "message on a line `Changelog: none (why)`"]
    return []


def main() -> None:
    base = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else "HEAD"
    message = sys.argv[sys.argv.index("--message") + 1] if "--message" in sys.argv else None
    problems = (copies() + agent_commands() + shrunk(base, "dev/TRIALS.md", "## ") + shrunk(base, "CHANGELOG.md", "## v")
                + changelog_form() + words() + (unexplained(message) if message else []))
    for p in problems:
        print("error:", p)
    print(f"docs: {'FAIL, ' + str(len(problems)) + ' problem(s)' if problems else 'PASS'}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
