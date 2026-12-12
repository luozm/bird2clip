"""Which bird to follow, picture to picture, among the detector's candidates (detect.py gives them):
the surest, near the last; or, from the one the user clicked, held to it. Pure: the self-test asks
these directly."""
from __future__ import annotations


def pick(cs: list, last, near: bool = False):
    """The bird to follow among one picture's candidates: the surest, a bird before a kite or an airplane,
    and near the one before (last, shares); near: only the nearest to last (where the user clicked). With
    how many others at least a quarter its size the picture holds."""
    best, best_score = None, -1e9
    for x in cs:
        b = x["box"]
        d = (((b[0] + b[2]) / 2 - last[0]) ** 2 + ((b[1] + b[3]) / 2 - last[1]) ** 2) ** 0.5 if last is not None else 0.0
        inside = last is not None and b[0] <= last[0] <= b[2] and b[1] <= last[1] <= b[3]
        score = -d + (1.0 if inside else 0.0) if near else x["conf"] + (0.2 if x["class"] == "bird" else 0.0) - 0.8 * d
        if score > best_score:
            best, best_score = x, score
    if best is None:
        return None
    b = best["box"]
    area = (b[2] - b[0]) * (b[3] - b[1])
    others = sum(1 for o in cs if o is not best and (o["box"][2] - o["box"][0]) * (o["box"][3] - o["box"][1]) >= 0.25 * area)
    return {"box": b, "conf": best["conf"], "class": best["class"], "birds": 1 + others, "centre": best["centre"], "i": best["i"]}


def clicked(cs: list, fx: float, fy: float):
    """The bird the user clicked among one picture's candidates: the click on it or next to it, within half the
    bird's size of its box (at least 3 % of the picture, for a small bird); None when no bird found is that close,
    so a click on a bird the detector missed is never taken for another one further off. A whole bird's size took
    a click on the sand a fifth of the picture under a sanderling for that bird (TRIALS.md, 2026-12-12)."""
    def near(b):
        dx, dy = max(b[0] - fx, 0.0, fx - b[2]), max(b[1] - fy, 0.0, fy - b[3])
        return (dx * dx + dy * dy) ** 0.5 <= max(0.5 * max(b[2] - b[0], b[3] - b[1]), 0.03)
    return pick([x for x in cs if near(x["box"])], (fx, fy), near=True)


def iou(a, b) -> float:
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0:
        return 0.0
    i = w * h
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)


def stay(cs: list, box, far: float = 0.12):
    """The bird the user clicked, in the next picture: the candidate that overlaps it most and has moved
    least, whatever the others' certainty (a flock's neighbour is as sure); none when every one is
    further than far (shares of the picture) or a very different size (hidden, cut to a sliver, or gone),
    so its course carries on rather than jumping to another bird."""
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    area0 = max((box[2] - box[0]) * (box[3] - box[1]), 1e-9)
    best, best_score = None, -1e9
    for x in cs:
        b = x["box"]
        d = (((b[0] + b[2]) / 2 - cx) ** 2 + ((b[1] + b[3]) / 2 - cy) ** 2) ** 0.5
        if d > far or not 1 / 3 <= (b[2] - b[0]) * (b[3] - b[1]) / area0 <= 3:
            continue
        score = 2 * iou(b, box) - 2 * d + 0.1 * x["conf"]
        if score > best_score:
            best, best_score = x, score
    if best is None:
        return None
    b = best["box"]
    area = (b[2] - b[0]) * (b[3] - b[1])
    others = sum(1 for o in cs if o is not best and (o["box"][2] - o["box"][0]) * (o["box"][3] - o["box"][1]) >= 0.25 * area)
    return {"box": b, "conf": best["conf"], "class": best["class"], "birds": 1 + others, "centre": best["centre"], "i": best["i"]}


def choose(every: list, seed=None, step: float = 0.12) -> list:
    """The bird in each picture, followed from picture to picture: from the first, or, with seed (FX, FY, K:
    where the user clicked, in picture K), from the one clicked there, forwards and backwards, held to it."""
    n, rows = len(every), [None] * len(every)

    def run(order, last):
        for i in order:
            rows[i] = x = pick(every[i], last)
            if x:
                b = x["box"]
                last = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    if seed is None or not n:
        run(range(n), None)
        return rows
    fx, fy, k = seed
    k = min(max(int(k), 0), n - 1)
    rows[k] = x = clicked(every[k], fx, fy)
    if x is None:                                       # no bird found where they clicked: as found, and said (detect.py)
        run(range(n), None)
        return rows
    for order in (range(k + 1, n), range(k - 1, -1, -1)):
        box = x["box"]
        for i in order:
            rows[i] = y = stay(every[i], box, step)
            if y:
                box = y["box"]
    return rows
