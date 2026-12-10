#!/usr/bin/env python3
"""R2: which flicker averaging removes and which it leaves (PREREG part B, "Causes"). Measuring only.

For a base and its averaging arm, on the yardstick's sequences (7 warm-up + 10 counted noisy frames, the same noise
model), every labelled barrel that flickers in either arm (found in some and not all counted frames) is put in a group:
  removed  flickers on one frame, steady with the average;   left  flickers in both;   new  only with the average.
For each, over the counted frames: "moves" = a box is on the barrel in every frame but the strict rule (IoU 0.5,
bottom within a tenth) is missed in some, so the box crosses a tolerance (an edge or side rule switches);
"gone" = no box on it in some frames. Which stage draws its box (source), which edge moves most, and how fragile its
color pixels are on the clean photo: the share of the barrel's colored pixels (inside its labelled box) whose class
changes when hue moves by 2 or the saturation by 10 (pixels sitting at a color threshold).

    python cause.py today today_avg4 [--noise real] [--jobs 3]
Writes results/2026-12-09_r2_average/cause_<base>__<arm>_<noise>.json and prints the groups.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402
import yard as Y  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

OUT = HERE.parents[1] / "results" / "2026-12-09_r2_average"
W, C = 7, 10


def fragile_share(frame, box, color) -> float:
    m = pl.default_model()
    x0, y0, x1, y1 = box
    y0 = max(y0, 50)
    out = []
    for c in (ORANGE, BLUE):
        hs = frame.hs(pl.HUE_SHIFT[c])[y0:y1, x0:x1]
        lo, hi = m.boxes[c].lo, m.boxes[c].hi
        H, S = hs[..., 0], hs[..., 1]
        inside = (H >= lo[0]) & (H <= hi[0]) & (S >= lo[1]) & (S <= hi[1])
        strong = (H >= lo[0] + 2) & (H <= hi[0] - 2) & (S >= lo[1] + 10) & (S <= hi[1])
        weak = (H >= lo[0] - 2) & (H <= hi[0] + 2) & (S >= lo[1] - 10) & (S <= hi[1])
        out.append((inside.sum(), (weak & ~strong).sum(), weak.sum()))
    tot = sum(w for _, _, w in out)
    return float(sum(f for _, f, _ in out) / tot) if tot else 0.0


def task(args):
    names, stem, noise = args
    f0 = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts, clean = truth.gts[stem], truth.clean[stem]
    seeds = [100 + i for i in range(1, W + 1)] + list(range(1, C + 1))
    frames = [pl.Frame.from_image(x) for x in Y.noisy_seq(f0.bgr, seeds, stem, noise)]
    per = {}
    for n in names:
        raw, _ = Y.play(V.make(n), frames)
        counts = [ct.classify_frame(stem, r, gts, clean) for r in raw]
        rows = []
        for gi, g in enumerate(gts):
            st = [counts[t].gt[gi] == ct.FOUND for t in range(W, W + C)]
            on = []
            for t in range(W, W + C):
                o = [b for b in raw[t] if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
                on.append(max(o, key=lambda b: ct.on_share(b.bbox, g.bbox)) if o else None)
            H = g.bbox[3] - g.bbox[1]
            bx = np.array([b.bbox for b in on if b], float)
            rng = ((bx.max(0) - bx.min(0)) / H).tolist() if len(bx) else [0, 0, 0, 0]
            rows.append({"found": sum(st), "gone": sum(b is None for b in on), "srcs": dict(Counter(b.source for b in on if b)),
                         "range": [round(v, 3) for v in rng], "states": "".join("F" if s else "." for s in st)})
        per[n] = rows
    frag = [fragile_share(f0, g.bbox, g.color) for g in gts]
    return stem, per, frag, [list(g.bbox) for g in gts]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("arm")
    ap.add_argument("--noise", default="real")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    res = []
    with Pool(a.jobs) as pool:
        for stem, per, frag, boxes in pool.imap_unordered(task, [((a.base, a.arm), s, a.noise) for s in stems], chunksize=2):
            for gi in range(len(frag)):
                b, v = per[a.base][gi], per[a.arm][gi]
                fb, fv = 0 < b["found"] < C, 0 < v["found"] < C
                if not (fb or fv):
                    continue
                grp = "left" if fb and fv else "removed" if fb else "new"
                res.append({"stem": stem, "gt": boxes[gi], "group": grp, "frag": round(frag[gi], 3), "base": b, "arm": v,
                            "dim1": any(d in stem for d in Y.DIM1)})
    (OUT / f"cause_{a.base}__{a.arm}_{a.noise}.json").write_text(json.dumps(res, indent=0))
    for scope, R in (("brightness 1 left out", [r for r in res if not r["dim1"]]), ("every train frame", res)):
        print(f"\n## {a.base} -> {a.arm}, noise {a.noise}, {scope}")
        for grp in ("removed", "left", "new"):
            G = [r for r in R if r["group"] == grp]
            if not G:
                print(f"- {grp}: 0")
                continue
            side = "base" if grp != "new" else "arm"
            kinds = Counter("moves" if r[side]["gone"] == 0 else "gone" for r in G)
            srcs = Counter(max(r[side]["srcs"], key=r[side]["srcs"].get) if r[side]["srcs"] else "never" for r in G)
            edges = Counter(("left", "top", "right", "bottom")[int(np.argmax(r[side]["range"]))] for r in G if r[side]["gone"] == 0)
            print(f"- {grp}: {len(G)}; {dict(kinds)}; drawn by {dict(srcs)}; the edge that moves most (moves): {dict(edges)}; "
                  f"fragile color pixels median {np.median([r['frag'] for r in G]):.3f}")
            for r in sorted(G, key=lambda r: -min(r[side]["found"], C - r[side]["found"]))[:8]:
                print(f"    {r['stem']:40s} {r['base']['states']} -> {r['arm']['states']}  gone {r['base']['gone']}->{r['arm']['gone']}  "
                      f"{r[side]['srcs']} range {r[side]['range']} frag {r['frag']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
