"""Which true barrels does the barrel-sized color-patch rule (colorx.sized, in N10S1) refuse wider colors to, for size?
``sized_log.py`` of 2026-12-04 with ``--jobs``, per frame and per true barrel: the refused extension pixels inside the
barrel's box. ``python refused.py N10S1 [--jobs 4]``. Brightness 1 is left out. Measuring only."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

A = V._arms()
from barrels import judge as jg, pipeline as pl  # noqa: E402

OUT = HERE.parents[1] / "results" / "2026-12-09_r3_cutout"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
SPEC: dict = {}


def _init(spec):
    global SPEC
    SPEC = spec


def work(stem):
    spec = SPEC
    f = jg.load_frame(stem); gts = jg.load_truth([stem]).gts[stem]
    fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(f.bgr))) if spec.get("stack") and spec["stack"][0] else f
    log = []
    kw = {k: v for k, v in spec["sized"].items() if k != "win"}
    core_m, wide_m = A.model_for({}), A.model_for(spec["sized"]["win"])
    out = A.colorx.sized(fc, core_m, wide_m, A.CAM, log=log, **kw)
    wide = pl.segment(fc, wide_m)[0]
    core = pl.segment(fc, core_m)[0]
    rows = []
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        sub = (slice(y0, y1), slice(x0, x1))
        r = {"stem": stem, "color": g.color, "box": list(g.bbox)}
        for c in (1, 2):
            r[f"core{c}"] = int((core[sub] == c).sum())
            r[f"acc{c}"] = int(((out[sub] == c) & (core[sub] != c)).sum())
            r[f"ref{c}"] = int(((wide[sub] == c) & (out[sub] != c)).sum())
        rows.append(r)
    return rows, [(stem, e) for e in log]


def area(r):
    return (r["box"][2] - r["box"][0]) * (r["box"][3] - r["box"][1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("version")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    spec = V.spec(a.version)
    stems = [s for s in sorted(jg.train_frames()["ordinary"]) if not any(d in s for d in DIM1)]
    with Pool(a.jobs, initializer=_init, initargs=(spec,)) as p:
        res = p.map(work, stems, chunksize=4)
    rows = [r for rs, _ in res for r in rs]
    why = Counter()
    for _, lg in res:
        for _, e in lg:
            why[e["why"]] += e["ext"]
    print(f"{a.version}: extension pixels by outcome over {len(stems)} frames (brightness 1 left out): {dict(why)}")
    tot = defaultdict(int)
    for r in rows:
        for k in ("acc1", "acc2", "ref1", "ref2"):
            tot[k] += r[k]
    print("inside true boxes:", dict(tot))
    big = sorted((r for r in rows if (r["ref1"] + r["ref2"]) >= 0.1 * area(r)), key=lambda r: -(r["ref1"] + r["ref2"]) / area(r))
    print(f"true barrels with refused wider-color pixels on at least 10 % of their box: {len(big)} of {len(rows)}")
    print("by condition:", dict(Counter("_".join(r["stem"].split("_")[1:3]) for r in big)))
    print("by scene:", dict(Counter(r["stem"].split("_")[3] for r in big)))
    for r in big:
        print(f"  {r['stem'][5:]:34s} c{r['color']} box {r['box']} core o/b {r['core1']}/{r['core2']} accepted o/b {r['acc1']}/{r['acc2']} refused o/b {r['ref1']}/{r['ref2']} ({(r['ref1'] + r['ref2']) / area(r):.0%} of the box)")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"refused_{a.version}.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    main()
