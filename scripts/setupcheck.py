#!/usr/bin/env python3
"""What this Mac already has for Bird2Clip, and what is missing (references/setup.md says how to
install each). Reads only; installs nothing. One plain command, so the first check asks nothing.

  python3 setupcheck.py
"""
import json
import os
import platform
import shutil
import sys
from pathlib import Path

SHARE = Path(os.environ.get("BIRD2CLIP_MODELS", Path.home() / ".local/share/bird2clip"))
RULE = "skills/bird2clip/scripts/"

ready, missing = [], []


def have(name: str, what: str, ok: bool) -> None:
    (ready if ok else missing).append(name if ok else f"{name} ({what})")


brew = shutil.which("brew") or (Path("/opt/homebrew/bin/brew").exists() and "/opt/homebrew/bin/brew")
have("Homebrew", "the user installs it from brew.sh", bool(brew))
if brew and not shutil.which("brew"):
    ready[-1] += " (at /opt/homebrew/bin/brew, not on the PATH)"
for tool in ("ffmpeg", "exiftool", "uv"):
    have(tool, "brew install", bool(shutil.which(tool)))
have(f"Python {platform.python_version()}", "brew install python: 3.10 or newer", sys.version_info >= (3, 10))
have("bird detector model", "uv run scripts/detect.py -h, in the background", (SHARE / "yolo11l-seg.pt").exists())
have("RIFE", "sh scripts/install_rife.sh: slow motion, 30 fps, missed frames",
     (SHARE / "rife-ncnn-vulkan" / "rife-ncnn-vulkan").exists())
have("Adobe DNG Converter", "only for developing Sony A7 V or Nikon Z50 II RAWs: the user installs it",
     Path("/Applications/Adobe DNG Converter.app").exists())
if platform.machine() != "arm64":
    missing.append("an Apple Silicon Mac (this is untested on Intel)")

settings = Path.home() / ".claude/settings.json"
try:
    rules = [r for r in json.loads(settings.read_text()).get("permissions", {}).get("allow", []) if RULE in r]
except (OSError, ValueError):
    rules = []

print("ready: " + ", ".join(ready))
print("missing: " + ("; ".join(missing) if missing else "nothing"))
print("fewer questions: " + ("on" if rules else "not set (offer it once, references/setup.md)"))
