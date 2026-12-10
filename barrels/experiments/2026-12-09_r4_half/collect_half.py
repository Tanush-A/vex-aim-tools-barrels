#!/usr/bin/env python3
"""R4 Part 1b: every box the half pass adds, and every candidate it refuses, with the structure numbers it read.

For each base version and each frame (clean = seed 0, and photo-noise seeds) the base and its half-pass version are
run. ``contrast.half_pass`` is wrapped so that its own log is kept: one entry per half candidate with its run numbers
(``contrast.half_checks``), what refused it, and how many pixels it painted. Each added box (source "contrast_half")
is listed with its state (found, off, second, wrong_color, nothing) and the candidate it belongs to.

It also checks the promise of the half pass on every frame: the version's boxes without the half boxes are exactly
the base's boxes (it only adds).

    python collect_half.py --bases today,R1,N10S1 --suffix H0 --seeds 0,1,2,3,4,5,6 [--jobs 4]
Writes results/2026-12-09_r4_half/half_<suffix>.json. MEASURING ONLY."""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import versions as V  # noqa: E402
import metric as M  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r4_half"
_A: dict = {}
_CAP: list = []
_NAMES = ("rgb", "base", "painted", "boxes", "cands", "cam", "det_cfg", "cfg", "log")


def _wrap(orig):
    def half_pass(*args, **kw):
        kw = {**dict(zip(_NAMES, args)), **kw}
        user, mine = kw.get("log"), []
        kw["log"] = mine
        out = orig(**kw)
        _CAP.extend(mine)
        if user is not None:
            user.extend(mine)
        return out
    return half_pass


def _init(bases, suffix, seeds):
    cn.half_pass = _wrap(cn.half_pass)
    _A.update(bases=bases, suffix=suffix, seeds=seeds, det={n: V.make(n) for b in bases for n in (b, f"{b}_{suffix}")})


def _one(stem):
    f0 = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    rows, refused, changes, bad = [], [], [], []
    for seed in _A["seeds"]:
        f = f0 if seed == 0 else M.noisy(f0, seed, stem)
        for base in _A["bases"]:
            B = list(_A["det"][base](f))
            _CAP.clear()
            C = list(_A["det"][f"{base}_{_A['suffix']}"](f))
            log = [dict(e) for e in _CAP]
            if [b.bbox for b in C if b.source != cn.HALF_SOURCE] != [b.bbox for b in B]:
                bad.append({"stem": stem, "seed": seed, "base": base})
            cb, cc = ct.classify_frame(stem, B, gts, clean), ct.classify_frame(stem, C, gts, clean)
            for i, (x, y) in enumerate(zip(cb.gt, cc.gt)):
                if x != y:
                    changes.append({"stem": stem, "seed": seed, "base": base, "gt": i, "gt_box": list(gts[i].bbox), "color": int(gts[i].color),
                                    "before": x, "after": y})
            used = set()
            for b, s in zip(C, cc.boxes):
                if b.source != cn.HALF_SOURCE:
                    continue
                es = [k for k, e in enumerate(log) if e["painted"] and e["color"] == b.color and cn._inside(b.bbox, e["x"], e["row"]) and k not in used]
                k = es[0] if es else None
                if k is not None:
                    used.add(k)
                on = max(range(len(gts)), key=lambda i: ct.on_share(b.bbox, gts[i].bbox), default=None) if gts else None
                if on is not None and ct.on_share(b.bbox, gts[on].bbox) < ct.ON_SHARE:
                    on = None
                rows.append({"stem": stem, "seed": seed, "base": base, "state": s, "empty": not gts, "clean": bool(clean), "gt": on,
                             "bbox": [int(v) for v in b.bbox], "color": int(b.color), "flags": sorted(b.flags), "cand": log[k] if k is not None else None})
            for k, e in enumerate(log):
                if k not in used:
                    g = next((i for i, gt in enumerate(gts) if gt.color == e["color"] and cn._inside(gt.bbox, e["x"], e["row"])), None)
                    refused.append({"stem": stem, "seed": seed, "base": base, "on_gt": g, "gt_state": cc.gt[g] if g is not None else None, "cand": e})
    return rows, refused, changes, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bases", default="today,R1,N10S1")
    ap.add_argument("--suffix", default="H0")
    ap.add_argument("--seeds", default="0,1,2,3,4,5,6")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    bases = a.bases.split(",")
    seeds = [int(s) for s in a.seeds.split(",")]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    rows, refused, changes, bad = [], [], [], []
    with Pool(a.jobs, initializer=_init, initargs=(bases, a.suffix, seeds)) as pool:
        for r, x, c, b in pool.imap_unordered(_one, stems, chunksize=2):
            rows += r
            refused += x
            changes += c
            bad += b
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"half_{a.suffix}.json").write_text(json.dumps({"bases": bases, "suffix": a.suffix, "seeds": seeds, "rows": rows, "refused": refused,
                                                           "changes": changes, "not_add_only": bad}))
    print(f"frames where the version is NOT the base plus half boxes: {len(bad)} {bad[:5]}")
    for base in bases:
        for seed in seeds:
            ch = [c for c in changes if c["base"] == base and c["seed"] == seed]
            nb = [r for r in rows if r["base"] == base and r["seed"] == seed]
            badb = [r for r in nb if r["state"] in ("nothing", "second", "wrong_color")]
            print(f"{base:8s} seed {seed}: gained {sum(c['after'] == 'found' for c in ch):3d} lost {sum(c['before'] == 'found' for c in ch):2d} | half boxes {len(nb):3d}: "
                  f"found {sum(r['state'] == 'found' for r in nb)}, off {sum(r['state'] == 'off' for r in nb)}, not on their barrel {len(badb)} "
                  f"(on empty frames {sum(r['empty'] for r in badb)}, clean-empty {sum(r['empty'] and r['clean'] for r in badb)})")


if __name__ == "__main__":
    main()
