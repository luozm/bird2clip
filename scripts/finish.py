#!/usr/bin/env python3
"""The last step of every clip: copy the picture to OUT, muted unless --sound, with none of the
source's metadata unless --keep-metadata (a location would show where the nest is; the time it
was filmed goes too).

  python3 finish.py WORK/graded.mp4 -o OUT/1-landing-0412.mp4 [--sound] [--keep-metadata --source SRC] [--overwrite]

Copies the streams, never re-encodes; the colour labels are part of the picture and stay.
Prints one line, what the clip carries; a failure prints one `error:` line and exits 1.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)


def fail(msg: str) -> None:
    print(f"error: {msg}")
    sys.exit(1)


def has_audio(path: Path) -> bool:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "json", str(path)],
                       capture_output=True, text=True)
    if r.returncode:
        fail(f"cannot read {path}: {r.stderr.strip()[-300:]}")
    return any(s.get("codec_type") == "audio" for s in json.loads(r.stdout).get("streams", []))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", type=Path, required=True, help="the clip, in OUT")
    ap.add_argument("--sound", action="store_true", help="keep the sound (default: muted, music goes in in the app)")
    ap.add_argument("--keep-metadata", action="store_true",
                    help="keep the source's metadata, where and when it was filmed among it (default: none of it)")
    ap.add_argument("--source", type=Path, help="with --keep-metadata: the file it comes from, the photographer's video "
                    "(default: the input, which steps before may have thinned)")
    ap.add_argument("--overwrite", action="store_true", help="replace -o if it exists")
    a = ap.parse_args()
    if a.output.exists() and not a.overwrite:
        fail(f"{a.output} exists; give another name, or --overwrite to replace it")
    if a.output.resolve() == a.input.resolve():
        fail("-o is the input; give the clip its own name in OUT")
    sound = has_audio(a.input)
    keep = sound and a.sound
    a.output.parent.mkdir(parents=True, exist_ok=True)
    meta = (["-map_metadata", "1", "-movflags", "+faststart+use_metadata_tags"] if a.keep_metadata else
            ["-map_metadata", "-1", "-map_chapters", "-1", "-movflags", "+faststart"])
    part = a.output.with_name(f".{a.output.stem}.part{a.output.suffix}")   # a stop halfway leaves no clip that won't play
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(a.input), "-i", str(a.source or a.input),
                        "-map", "0:v", *(["-map", "0:a"] if keep else []), "-c", "copy", *meta, str(part)],
                       capture_output=True, text=True)
    if r.returncode:
        part.unlink(missing_ok=True)
        fail(f"ffmpeg could not write {a.output}: {r.stderr.strip()[-300:]}")
    part.replace(a.output)
    print(f"{a.output}: sound {'kept' if keep else 'muted' if sound else 'none'}; "
          f"{'the source metadata kept' if a.keep_metadata else 'no metadata from the source'}")


if __name__ == "__main__":
    main()
