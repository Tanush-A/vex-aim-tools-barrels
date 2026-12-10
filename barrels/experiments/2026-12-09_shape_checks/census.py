#!/usr/bin/env python3
"""The census (PREREG.md section 1): every number of ranks 2 and 3 (``shape_checks.measure``) on

1. every labelled train barrel, on its hand box (kind ``gt``), with today's state for it and the state under the fixed
   colors alone (``pipeline.detect_frame(contrast=False)``);
2. every box of ``today`` on the clean frame (kind ``today``), with its state;
3. every box the half pass adds with no check (kind ``half``; ``results/2026-12-09_r4_half/half_H0.json``, bases today,
   R1, N10S1, seeds 0 to 6), with its state and, when false, its kind (``kinds.json`` of R4);
4. every box of N10S1 on no same-colored box of N10S1 without its ``sized`` color step (kind ``patch``; seeds 0 to 6);
5. the 24 logged traps of 2026-11-27 (kind ``trap24``; ``traps24.json``).

Train frames only (``judge.train_frames``, ``judge.load_frame``). Brightness 1 is measured and flagged (``dim1``), never
used for a number. Seeds re-make the photo with ``experiments/2026-12-03_flicker/metric.noisy``. MEASURING ONLY.

    python census.py [--jobs 3] [--limit N]
Writes results/2026-12-09_shape_checks/census.jsonl (one row per measured box)."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import versions as V  # noqa: E402
import metric as M  # noqa: E402

from barrels import conditions as cnd, counting as ct, geometry as geo, judge as jg, pipeline as pl, shape_checks as sc  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
OUT = ROOT / "results" / "2026-12-09_shape_checks"
R4 = ROOT / "results" / "2026-12-09_r4_half"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
SEEDS = (0, 1, 2, 3, 4, 5, 6)
_S: dict = {}


def light_group(stem: str) -> str:
    cond = ct.condition_of(stem)
    if any(d in stem for d in DIM1):
        return "brightness 1 (out of scope)"
    if cond.startswith("lamp"):
        return "lamp " + cond.split("_")[0][-1]
    if cond.startswith("overheaddim"):
        return "overhead dim"
    return "window / overhead / mixed"


def band(W: float | None) -> str:
    if W is None:
        return "?"
    return "under 20" if W < 20 else "20-30" if W < 30 else "30-45" if W < 45 else "over 45"


def occl_group(g, gts) -> str:
    """alone / half-hidden / touching / cut, for a labelled barrel (PREREG section 1, Groups)."""
    x0, y0, x1, y1 = g.bbox
    W = x1 - x0
    for o in gts:
        if o is g:
            continue
        a0, b0, a1, b1 = o.bbox
        vov = min(y1, b1) - max(y0, b0)
        gap = max(a0 - x1, x0 - a1)                                  # < 0: they overlap sideways
        if vov >= 0.5 * min(y1 - y0, b1 - b0) and gap <= 0.15 * W:
            return "touching" if "occluded" not in g.flags else "half-hidden"
    if "occluded" in g.flags:
        return "half-hidden"
    if "truncated" in g.flags:
        return "cut"
    return "alone"


def in_row(g, gts) -> bool:
    """Another labelled barrel overlaps this one or stands within 0.15 W at its side, sharing half the height."""
    x0, y0, x1, y1 = g.bbox
    W = x1 - x0
    for o in gts:
        if o is g:
            continue
        a0, b0, a1, b1 = o.bbox
        if min(y1, b1) - max(y0, b0) >= 0.5 * min(y1 - y0, b1 - b0) and max(a0 - x1, x0 - a1) <= 0.15 * W:
            return True
    return False


def kind_of(stem: str, bbox) -> str:
    cx = (bbox[0] + bbox[2]) / 2
    for part, a, b, k in _S["kinds"]:
        if part in stem and a <= cx <= b:
            return k
    return "other"


def _init(limit_seeds):
    half = json.loads((R4 / "half_H0.json").read_text())["rows"]
    by = defaultdict(list)
    for r in half:
        if r["seed"] in limit_seeds:
            by[r["stem"]].append(r)
    traps = defaultdict(list)
    for r in json.loads((HERE / "traps24.json").read_text())["rows"]:
        traps[r["stem"]].append(r)
    nspec = V.spec("N10S1")
    _S.update(half=by, traps=traps, seeds=limit_seeds,
              kinds=json.loads((ROOT / "experiments" / "2026-12-09_r4_half" / "kinds.json").read_text())["kinds"],
              today=V.make("today"), n10=V.make("N10S1"), twin=V.make({k: v for k, v in nspec.items() if k != "sized"}))


def _row(kind, stem, seed, bbox, color, m, **kw) -> dict:
    return {"kind": kind, "stem": stem, "seed": seed, "bbox": [int(round(v)) for v in bbox], "color": int(color),
            "place": ct.place_of(stem), "cond": ct.condition_of(stem), "light": light_group(stem),
            "dim1": any(d in stem for d in DIM1), "band": band(m["W"] if m else None), "m": m, **kw}


def _one(stem):
    f0 = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    frames, maps = {}, {}

    def fr(s):
        if s not in frames:
            frames[s] = f0 if s == 0 else M.noisy(f0, s, stem)
        return frames[s]

    def mp(s):
        if s not in maps:
            maps[s] = sc.maps(fr(s).rgb)
        return maps[s]
    rows = []
    # 1 and 2: the labelled barrels; today's boxes
    bt = list(_S["today"](f0))
    bf = list(pl.detect_frame(f0, contrast=False))
    ct_t = ct.classify_frame(stem, bt, gts, clean)
    ct_f = ct.classify_frame(stem, bf, gts, clean)
    for i, g in enumerate(gts):
        m = sc.measure(mp(0), g.bbox, g.color, CAM)
        rows.append(_row("gt", stem, 0, g.bbox, g.color, m, gi=i, flags=sorted(g.flags), occl=occl_group(g, gts),
                         row=in_row(g, gts), state_today=ct_t.gt[i], state_fixed=ct_f.gt[i],
                         others=[list(o.bbox) for o in gts if o is not g]))
    for i, b in enumerate(bt):
        m = sc.measure(mp(0), b.bbox, b.color, CAM)
        rows.append(_row("today", stem, 0, b.bbox, b.color, m, state=ct_t.boxes[i], source=b.source,
                         others=[list(o.bbox) for j, o in enumerate(bt) if j != i], empty=not gts, clean=clean))
    # 3: the half pass's boxes
    for r in _S["half"].get(stem, []):
        m = sc.measure(mp(r["seed"]), r["bbox"], r["color"], CAM)
        rows.append(_row("half", stem, r["seed"], r["bbox"], r["color"], m, base=r["base"], state=r["state"],
                         empty=r["empty"], clean=r["clean"], trap=kind_of(stem, r["bbox"]) if r["state"] not in ("found", "off") else ""))
    # 4: the boxes N10S1's patches add
    for s in _S["seeds"]:
        f = fr(s)
        bn = list(_S["n10"](f))
        tw = list(_S["twin"](f))
        cn_ = ct.classify_frame(stem, bn, gts, clean)
        for i, b in enumerate(bn):
            if any(o.color == b.color and ct.is_on(b, o) for o in tw):
                continue
            m = sc.measure(mp(s), b.bbox, b.color, CAM)
            rows.append(_row("patch", stem, s, b.bbox, b.color, m, state=cn_.boxes[i], source=b.source, empty=not gts, clean=clean,
                             others=[list(o.bbox) for j, o in enumerate(bn) if j != i],
                             trap=kind_of(stem, b.bbox) if cn_.boxes[i] not in ("found", "off") else ""))
    # 5: the logged traps
    for r in _S["traps"].get(stem, []):
        m = sc.measure(mp(0), r["bbox"], r["color"], CAM)
        rows.append(_row("trap24", stem, 0, r["bbox"], r["color"], m, state=r["state"], rule=r["rule"], solid=r["solid"],
                         stripe_h_ratio=r["stripe_h_ratio"], body_fill=r["body_fill"], empty=not gts, clean=clean))
    return stem, rows


def _clean(o):
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if hasattr(o, "item"):
        return o.item()
    return o


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="smoke test: about this many frames, seed 0 only")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    seeds = SEEDS
    out = OUT / "census.jsonl"
    if a.limit:
        stems, seeds, out = stems[::max(1, len(stems) // a.limit)], (0,), OUT / "census_smoke.jsonl"
    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    with Pool(a.jobs, initializer=_init, initargs=(seeds,)) as pool, out.open("w") as fh:
        for k, (stem, rows) in enumerate(pool.imap_unordered(_one, stems, chunksize=1)):
            for r in rows:
                fh.write(json.dumps(_clean(r)) + "\n")
            n += len(rows)
            if k % 20 == 0:
                print(f"{k + 1}/{len(stems)} frames, {n} rows", flush=True)
    print("written", out, n, "rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
