"""Run one of the copied ffmpeg-skill tools, with Bird2Clip's own ffmpeg first on the PATH.

  uv run fs.py look CLIP --at T --width 1920 -o WORK/at_T.png

The agent runs ffmpeg-skill only this way: on a Mac with no Homebrew, the only ffmpeg is ours.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import _tools  # noqa: F401  (our ffmpeg first on the PATH)

FS = Path(__file__).resolve().parent.parent / "vendor/ffmpeg-skill/scripts"
TOOLS = sorted(p.stem for p in FS.glob("*.py") if not p.name.startswith("_"))

if len(sys.argv) < 2 or sys.argv[1] not in TOOLS:
    sys.exit(f"usage: fs.py {{{','.join(TOOLS)}}} ARGS ...  (each tool's --help lists its flags)")
tool = FS / f"{sys.argv[1]}.py"
os.execv(sys.executable, [sys.executable, str(tool), *sys.argv[2:]])
