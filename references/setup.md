# Setup (an Apple Silicon Mac)

Install only what is missing and this job needs, all in one go after the user's yes; say the sizes.

- **No Homebrew** (`command -v brew` finds nothing and `/opt/homebrew/bin/brew` is missing): its
  installer asks for the Mac password, so the user runs it, not you; never ask for or handle a
  password. Tell them: open Terminal, paste the line shown at https://brew.sh, follow its prompts,
  then say "done". Afterwards call `/opt/homebrew/bin/brew` by its full path if `brew` is not found.
- **Tools, Python 3.10+:** `brew install ffmpeg exiftool uv python`
- **No `yolo11l-seg.pt`** in `~/.local/share/bird2clip` (bursts, a flying or dark bird; Ultralytics
  YOLO11, AGPL-3.0; 1.3 GB once): `uv run BC/detect.py -h`, in the background while the user reads the
  menu. The model (56 MB) comes by itself on first use.
- **No `rife-ncnn-vulkan`** (slow motion, 30 fps, missed frames; 437 MB download, 35 MB kept):
  `sh BC/install_rife.sh`
- **Developing Sony A7 V or Nikon Z50 II RAWs:** the user installs the free Adobe DNG Converter
  (adobe.com). The denoiser (RawNIND, GPL-3.0, 58 MB) comes by itself.

## Fewer questions (offer once, after setup)

Claude asks before running each tool, and asks again after every message of theirs. Offer once:
"So I don't have to ask before every step, may I let Bird2Clip's own tools run without asking?
Anything else will still ask." Only on a yes, add four rules to `~/.claude/settings.json` (its
tools, and showing a clip in Finder), keeping what is there; they can take them out any time:

    python3 - <<'EOF'
    import json, pathlib
    p = pathlib.Path.home() / ".claude/settings.json"
    d = json.loads(p.read_text()) if p.exists() else {}
    allow = d.setdefault("permissions", {}).setdefault("allow", [])
    for r in ["Bash(uv run */.claude/skills/bird2clip/scripts/*)",
              "Bash(python3 */.claude/skills/bird2clip/scripts/*)",
              "Bash(python3 */.claude/skills/bird2clip/vendor/ffmpeg-skill/scripts/*)",
              "Bash(open -R *)"]:
        if r not in allow:
            allow.append(r)
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(d, indent=2) + "\n")
    EOF

The rules match only commands written plainly, with the tool's full path: no `cd`, `&&`, `;` or
variables in front.

## Installing or updating the skill itself

No `git` needed (on a new Mac it pops up a developer-tools install):

    mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip

Run the same line to update. It appears in Claude at once; if not, `/reload-skills`.
