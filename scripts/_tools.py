"""Where Bird2Clip keeps what it installs, and its own tools first on the PATH.

setup.sh puts ffmpeg, ffprobe and ExifTool, pinned and checked, in SHARE/bin, beside the bird
detector's model and RIFE. Importing this module puts SHARE/bin first on this process's PATH,
so every script and the ffmpeg-skill tools it starts use those, whatever else the Mac has.
Without them, the PATH is as it was.
"""
from __future__ import annotations

import os
from pathlib import Path

SHARE = Path(os.environ.get("BIRD2CLIP_MODELS") or Path.home() / ".local/share/bird2clip")
BIN = SHARE / "bin"

_path = [p for p in os.environ.get("PATH", "").split(os.pathsep) if p and p != str(BIN)]
os.environ["PATH"] = os.pathsep.join([str(BIN), *_path])
