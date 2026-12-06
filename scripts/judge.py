#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["ultralytics==8.4.156", "torch==2.8.0", "torchvision==0.23.0", "numpy>=1.26", "pillow>=10"]
# ///
"""Judge RIFE's made frames: which ones are broken (a ghost wing, a smear, feet or tail adrift).
interp.py runs it; it is not a step of its own.

  uv run judge.py JOBS.json      (JOBS: {"frames": [{"i", "made", "rev", "p", "q"}, ...]})

Each made frame is made twice, forward (from p to q) and backward (from q to p). Where RIFE
read the motion, the two agree; where it could not (a wing turning over between two frames),
each guess puts the wing somewhere else and they part. The score is the share of the bird's
area, from p's and q's outlines (detect.py's model), where the two differ by more than 40 of
255. A frame is broken above 0.12, or above 3 times the clip's median score and 0.06; with
fewer than 20 made frames (a burst's missed frames) the median is taken as 0.024, the middle
of the clips measured. On five snail kite flight bursts, against frames judged by eye at full
size: it held 9 of the 19 judged broken (the blobs and loose feet; clip medians 0.017 to 0.036,
broken frames 0.05 to 0.12) and 11 others, mostly soft ones. It misses a wing made as a see-through
blend, where the forward and backward copies blend alike. A landing's eleven made frames for
missed ones, which looked right, scored 0.04 at most; a buffer slowdown's eight, 0.03 to 0.13.
Prints {"scores": {i: score}, "bad": [i, ...], "median": m}.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _tools  # noqa: F401,E402  (our ffmpeg and ExifTool first on the PATH)

WIDTH, DIFF, ABOVE, TIMES, FLOOR, USUAL = 960, 40, 0.12, 3.0, 0.06, 0.024


def main() -> None:
    import cv2
    import numpy as np
    import detect

    jobs = json.loads(Path(sys.argv[1]).read_text())["frames"]
    det = detect.load()
    cache: dict[str, object] = {}

    def read(path: str):
        img = cv2.imread(path)
        if img is None:
            detect.fail(f"cannot read {path}")
        return cv2.resize(img, (WIDTH, round(img.shape[0] * WIDTH / img.shape[1])), interpolation=cv2.INTER_AREA)

    def outline(path: str):
        if path not in cache:
            x = detect.find(det, read(path), None, WIDTH, 0.05, outline=True)
            cache[path] = (x["mask"] > 0.5) if x else None
        return cache[path]

    scores = {}
    for j in jobs:
        mp, mq = outline(j["p"]), outline(j["q"])
        if mp is None and mq is None:
            continue                                  # no bird on either side: nothing to judge by
        both = mp if mq is None else mq if mp is None else (mp | mq)
        region = cv2.dilate(both.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0
        diff = np.abs(read(j["made"]).astype(np.int16) - read(j["rev"]).astype(np.int16)).max(2)
        scores[j["i"]] = round(float((diff[region] > DIFF).mean()), 4)
    vals = sorted(scores.values())
    median = vals[len(vals) // 2] if len(vals) >= 20 else USUAL
    bad = [i for i, s in scores.items() if s > ABOVE or (s > TIMES * median and s > FLOOR)]
    print(json.dumps({"scores": scores, "bad": sorted(bad), "median": median}))


if __name__ == "__main__":
    main()
