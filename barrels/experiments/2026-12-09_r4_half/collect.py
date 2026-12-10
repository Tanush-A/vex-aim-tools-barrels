#!/usr/bin/env python3
"""R4 Part 1: what does a stage 11 version add to its base, barrel by barrel and box by box?

For each base version and each frame (clean = seed 0, and photo-noise seeds): the base and the candidate version are
run; every true barrel whose state changes is listed; every box of the candidate that is on no box of the base is
listed with its state (found, off, second, wrong_color, nothing), the stage 11 candidate that made it and that
candidate's structure numbers (``half_look.cand_numbers``, ``box_numbers``).

    python collect.py --bases today,R1 --suffix P --seeds 0 [--jobs 4] [--tag P]
Writes results/2026-12-09_r4_half/collect_<tag>.json. MEASURING ONLY."""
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
import half_look as hl  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r4_half"
_A: dict = {}


def _init(bases, suffix, seeds):
    _A.update(bases=bases, suffix=suffix, seeds=seeds, det={n: V.make(n) for b in bases for n in (b, f"{b}_{suffix}")})


def _one(stem):
    f0 = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    rows, changes, tallies = [], [], []
    for seed in _A["seeds"]:
        f = f0 if seed == 0 else M.noisy(f0, seed, stem)
        for base in _A["bases"]:
            cand = f"{base}_{_A['suffix']}"
            B, C = list(_A["det"][base](f)), list(_A["det"][cand](f))
            cb, cc = ct.classify_frame(stem, B, gts, clean), ct.classify_frame(stem, C, gts, clean)
            tallies.append({"stem": stem, "seed": seed, "base": base, "b": cb.to_dict(), "c": cc.to_dict()})
            for i, (x, y) in enumerate(zip(cb.gt, cc.gt)):
                if x != y:
                    changes.append({"stem": stem, "seed": seed, "base": base, "gt": i, "gt_box": list(gts[i].bbox), "color": int(gts[i].color),
                                    "before": x, "after": y})
            new = [(b, s) for b, s in zip(C, cc.boxes) if not any(ct.is_on(b, o) and o.color == b.color for o in B)]
            gone = [(b, s) for b, s in zip(B, cb.boxes) if not any(ct.is_on(b, o) and o.color == b.color for o in C)]
            if not new and not gone:
                continue
            tr = hl.trace(V.spec(cand), f)
            for b, s in new:
                cs = [c for c in tr.cands if c.info.get("painted") and cn._inside(b.bbox, c.x, c.row)]
                cs.sort(key=lambda c: (c.color != b.color, -c.strength))
                c = cs[0] if cs else None
                on = max(range(len(gts)), key=lambda i: ct.on_share(b.bbox, gts[i].bbox), default=None) if gts else None
                if on is not None and ct.on_share(b.bbox, gts[on].bbox) < ct.ON_SHARE:
                    on = None
                rows.append({"stem": stem, "seed": seed, "base": base, "state": s, "empty": not gts, "clean": bool(clean), "gt": on,
                             "box": hl.box_numbers(b, c, tr) | {"color": int(b.color)}, "cand": hl.cand_numbers(c, tr) if c is not None else None})
            for b, s in gone:
                rows.append({"stem": stem, "seed": seed, "base": base, "state": "GONE_" + s, "empty": not gts, "clean": bool(clean), "gt": None,
                             "box": {"bbox": list(b.bbox), "color": int(b.color), "src": b.source, "rule": b.source, "flags": sorted(b.flags)}, "cand": None})
    return rows, changes, tallies


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bases", default="today,R1")
    ap.add_argument("--suffix", default="P")
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--tag", default="")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    bases = a.bases.split(",")
    seeds = [int(s) for s in a.seeds.split(",")]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    rows, changes, tallies = [], [], []
    with Pool(a.jobs, initializer=_init, initargs=(bases, a.suffix, seeds)) as pool:
        for r, c, t in pool.imap_unordered(_one, stems, chunksize=2):
            rows += r
            changes += c
            tallies += t
    OUT.mkdir(parents=True, exist_ok=True)
    tag = a.tag or a.suffix
    (OUT / f"collect_{tag}.json").write_text(json.dumps({"bases": bases, "suffix": a.suffix, "seeds": seeds, "rows": rows, "changes": changes,
                                                          "tallies": tallies}))
    for base in bases:
        for seed in seeds:
            ch = [c for c in changes if c["base"] == base and c["seed"] == seed]
            nb = [r for r in rows if r["base"] == base and r["seed"] == seed and not r["state"].startswith("GONE")]
            g = sum(1 for c in ch if c["after"] == "found")
            lo = sum(1 for c in ch if c["before"] == "found")
            bad = [r for r in nb if r["state"] in ("nothing", "second", "wrong_color")]
            print(f"{base:8s} seed {seed}: gained {g:3d} lost {lo:2d} | new boxes {len(nb):3d}: found {sum(r['state'] == 'found' for r in nb)}, off {sum(r['state'] == 'off' for r in nb)}, "
                  f"not on their barrel {len(bad)} (on empty frames {sum(r['empty'] for r in bad)}, clean-empty {sum(r['empty'] and r['clean'] for r in bad)})")


if __name__ == "__main__":
    main()
