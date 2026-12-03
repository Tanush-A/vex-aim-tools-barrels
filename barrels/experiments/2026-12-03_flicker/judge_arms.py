"""The pass rule for the arms of arms.py (plan: PROPOSALS.md): each arm against today on the clean train frames
(``judge.compare``, the standard margins), and on photo-noise seeds 1..6 (the same arm and today on the same re-shot
photo; as experiments/2026-12-02_stack). Arms with hints are the same as their arm without hints on a still photo.

    python barrels/experiments/2026-12-03_flicker/judge_arms.py F1a F1b [--jobs 9]
Writes results/2026-12-03_flicker/judge_<arm>/ and judge_<arm>.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A  # noqa: E402
import metric as M  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402

OUT = M.OUT
SEEDS = (1, 2, 3, 4, 5, 6)
_ARMS: list = []
_D: dict = {}


def _init(arms):
    global _D
    _D = {a: A.make(a) for a in ["base"] + list(arms)}


def _one(stem):
    f0 = jg.load_frame(stem)
    out = {}
    for s in (0,) + SEEDS:
        f = f0 if s == 0 else M.noisy(f0, s, stem)
        for n, d in _D.items():
            out[(s, n)] = list(d(f))
    return stem, out


def row(j) -> dict:
    b, c = j.total
    g = [x for x in j.changes if x.judged and x.kind == "gained"]
    lo = [x for x in j.changes if x.judged and x.kind == "lost"]
    return {"verdict": j.result, "found": round(c.found_w, 2), "base_found": round(b.found_w, 2), "d_found": round(c.found_w - b.found_w, 2),
            "per_frame": c.found, "base_per_frame": b.found, "gained": len(g), "lost": len(lo), "extra": round(c.extra_w, 2),
            "base_extra": round(b.extra_w, 2), "clean_empty": c.clean_empty, "cluttered_empty": round(c.cluttered_empty_w, 2),
            "base_cluttered_empty": round(b.cluttered_empty_w, 2),
            "places": {p: round(cc.found_w - bb.found_w, 2) for p, (bb, cc) in j.places.items() if abs(cc.found_w - bb.found_w) > 1e-9},
            "reason": j.verdict.reason}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("arms", nargs="+")
    ap.add_argument("--jobs", type=int, default=9)
    a = ap.parse_args()
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    runs: dict = {}
    with Pool(a.jobs, initializer=_init, initargs=(a.arms,)) as pool:
        for stem, out in pool.imap_unordered(_one, stems, chunksize=2):
            for k, preds in out.items():
                r = runs.setdefault(k, jg.Run(k[1] + (f" seed {k[0]}" if k[0] else "")))
                r.boxes[stem] = preds
                r.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
    same = all([b.bbox for b in runs[(0, "base")].boxes[s]] == [b.bbox for b in jg.fixed_detector()(s, jg.load_frame(s))] for s in stems[:40])
    print("base identical to detect_frame (first 40 frames):", same)
    for arm in a.arms:
        j = jg.compare(runs[(0, "base")], runs[(0, arm)], frames, truth)
        jg.write(j, OUT / f"judge_{arm}")
        res = {"clean": row(j), "noise": [{"seed": s} | row(jg.compare(runs[(s, "base")], runs[(s, arm)], frames, truth)) for s in SEEDS]}
        (OUT / f"judge_{arm}.json").write_text(json.dumps(res, indent=1))
        d = [r["d_found"] for r in res["noise"]]
        c = res["clean"]
        print(f"{arm}: {c['verdict']} found {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}), gained {c['gained']} lost {c['lost']}, "
              f"stray {c['base_extra']} -> {c['extra']}, clean-empty {c['clean_empty']}, places {c['places']}")
        print(f"   noise d_found {d} min {min(d):+.2f} mean {np.mean(d):+.2f}; verdicts {[r['verdict'] for r in res['noise']]}; clean-empty {[r['clean_empty'] for r in res['noise']]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
