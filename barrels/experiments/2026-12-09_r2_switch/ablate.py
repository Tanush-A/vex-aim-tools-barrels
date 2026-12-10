#!/usr/bin/env python3
"""Which of the four robust measures does what? A DIAGNOSIS on the clean train frames, not a judged run.

``x_robust`` is one switch over four measures (PREREG.md, addendum 1): the rows of the body walked from a stripe, the
columns of the body joined to a stripe, a stage-1 piece's box, a cap piece's box. Here each measure is turned on alone
(the other three as today), for one base version and one q, and the boxes are counted against the labels per frame:
found (strict), barrels gained and lost against the base, boxes off a barrel, boxes on clean empty frames.

The measures are separated by wrapping the detector's functions for the run; ``detector.py`` is not changed.

    python ablate.py today 0.25 [--jobs 3]
Writes results/2026-12-09_r2_switch/ablate_<base>_<q>.md.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, detector as det, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_switch"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
PARTS = ("rows", "cols", "piece", "cap")
VARIANTS = {"none (the base)": (), "rows only": ("rows",), "columns only": ("cols",), "piece box only": ("piece",), "cap box only": ("cap",),
            "rows + columns": ("rows", "cols"), "all four": PARTS}
ON: tuple = PARTS
_REAL = {}


def install() -> None:
    """Each measure asks ``ON`` whether it is switched on for this run."""
    if _REAL:
        return
    _REAL.update(rows=det._body_extent_robust, cols=det._body_cols, box=det._robust_box, cap=det._cap_stat)

    def rows(mask, body, x0, x1, y0, y1, max_gap, share):
        if "rows" in ON:
            return _REAL["rows"](mask, body, x0, x1, y0, y1, max_gap, share)
        return det._walk_rows((mask[:, x0:x1] == body).any(axis=1), y0, y1, max_gap)

    def cols(mask, body, top, bottom, y0, y1, others, min_px, share=0.0, ref=None):
        return _REAL["cols"](mask, body, top, bottom, y0, y1, others, min_px, share if "cols" in ON else 0.0, ref)

    def box(pixels, bbox, share):                       # find_pieces calls this one; the cap has its own below
        return _REAL["box"](pixels, bbox, share) if "piece" in ON else tuple(int(v) for v in bbox)

    def cap(sel, stat, cfg):
        x, y, bw, bh, area = (int(v) for v in stat)
        if "cap" in ON and cfg.x_robust > 0:
            rx0, ry0, rx1, ry1 = _REAL["box"](sel, (x, y, x + bw, y + bh), cfg.x_robust)
            return rx0, ry0, rx1 - rx0, ry1 - ry0, area
        return x, y, bw, bh, area

    det._body_extent_robust, det._body_cols, det._robust_box, det._cap_stat = rows, cols, box, cap


_D: dict = {}


def work(args):
    global ON
    base, q, stem = args
    install()
    if "d" not in _D:
        sp = json.loads(json.dumps(V.spec(base)))
        sp.setdefault("det", {})["x_robust"] = q
        _D["d"], _D["b"] = V.make(sp), V.make(base)
    f = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    out = {}
    for name, parts in VARIANTS.items():
        ON = parts
        boxes = list(_D["b"](f)) if not parts else list(_D["d"](f))
        c = ct.classify_frame(stem, boxes, gts, clean)
        out[name] = {"gt": list(c.gt), "extra": c.extra, "clean_empty": c.extra if (not gts and clean) else 0, "n": len(boxes)}
    ON = PARTS
    return stem, out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("q", type=float)
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    with Pool(a.jobs) as pool:
        res = dict(pool.imap_unordered(work, [(a.base, a.q, s) for s in stems], chunksize=2))
    L = [f"# Which robust measure does what: base `{a.base}`, q = {a.q} (a diagnosis on the clean train frames, per frame, not the pass rule)", "",
         "| measures switched on | found, per frame | gained | lost | boxes off a barrel | on clean empty frames | found, brightness 1 left out |", "|---|---|---|---|---|---|---|"]
    ref = "none (the base)"
    for name in VARIANTS:
        found = sum(g == ct.FOUND for s in stems for g in res[s][name]["gt"])
        fs = sum(g == ct.FOUND for s in stems for g in res[s][name]["gt"] if not any(d in s for d in DIM1))
        gained = [(s, i) for s in stems for i, (x, y) in enumerate(zip(res[s][ref]["gt"], res[s][name]["gt"])) if x != ct.FOUND and y == ct.FOUND]
        lost = [(s, i) for s in stems for i, (x, y) in enumerate(zip(res[s][ref]["gt"], res[s][name]["gt"])) if x == ct.FOUND and y != ct.FOUND]
        L.append(f"| {name} | {found} | {len(gained)} | {len(lost)} | {sum(res[s][name]['extra'] for s in stems)} | {sum(res[s][name]['clean_empty'] for s in stems)} | {fs} |")
        if name != ref:
            L.append(f"| | | {', '.join(s[5:] for s, _ in gained[:6])} | {', '.join(s[5:] for s, _ in lost[:8])} | | | |")
    text = "\n".join(L) + "\n"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"ablate_{a.base}_{a.q}.md").write_text(text)
    (OUT / f"ablate_{a.base}_{a.q}.json").write_text(json.dumps(res))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
