"""Where Bird2Clip keeps what it installs, and its own tools first on the PATH.

setup.sh puts ffmpeg, ffprobe and ExifTool, pinned and checked, in SHARE/bin, beside the bird
detector's model and RIFE. Importing this module puts SHARE/bin first on this process's PATH,
so every script and the ffmpeg-skill tools it starts use those, whatever else the Mac has.
Without them, the PATH is as it was.

A step stopped from the page (bench.py sends SIGTERM to make.py and every step it started) ends
as an error does, so its temporary folders go with it: a RAW burst's take gigabytes, and a step
killed outright left them in the Mac's temporary folder.
"""
from __future__ import annotations

import os
import signal
import sys
from pathlib import Path

try:
    if signal.getsignal(signal.SIGTERM) is signal.SIG_DFL:
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
except ValueError:          # imported off the main thread: nothing to stop there
    pass

SHARE = Path(os.environ.get("BIRD2CLIP_MODELS") or Path.home() / ".local/share/bird2clip")
BIN = SHARE / "bin"

_path = [p for p in os.environ.get("PATH", "").split(os.pathsep) if p and p != str(BIN)]
os.environ["PATH"] = os.pathsep.join([str(BIN), *_path])
