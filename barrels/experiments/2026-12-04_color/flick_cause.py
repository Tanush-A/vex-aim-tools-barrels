"""Why a barrel flickers under photo noise, for any arm (the stack too): each train frame as 11 runs (clean + noise
seeds 1..10, as experiments/2026-12-03_flicker/metric.py). For every true barrel found in some runs and not in
others: is a box on it in every run (the box only moves across the scoring tolerance) or is there no box in some
runs; which stage drew the box; which edge moves most. No hints, no tracker. Measuring only.

    python flick_cause.py base N10 [--jobs 4]"""
import argparse, json, sys, zlib
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A
from barrels import counting as ct, judge as jg, pipeline as pl
OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-04_color"
GAIN, SIGMA = 0.03, 2.0
_D: dict = {}


def noisy(frame, seed: int, stem: str):
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


def work(args):
    arm, stem = args
    if arm not in _D:
        _D[arm] = A.make(arm)
    f0 = jg.load_frame(stem); t = jg.load_truth([stem]); gts = t.gts[stem]
    runs = []
    for s in range(11):
        bs = list(_D[arm](f0 if s == 0 else noisy(f0, s, stem)))
        runs.append((bs, ct.classify_frame(stem, bs, gts, t.clean[stem])))
    out = {"arm": arm, "stem": stem, "n_gt": len(gts), "always": 0, "ever": 0, "rows": [], "extra_blink": 0}
    for i, g in enumerate(gts):
        states = [r[1].gt[i] for r in runs]
        nf = sum(s == "found" for s in states)
        out["always"] += nf == 11; out["ever"] += nf > 0
        if nf in (0, 11):
            continue
        on = [[b for b in r[0] if b.color == g.color and ct.is_on(b, g)] for r in runs]
        boxes = np.array([o[0].bbox for o in on if o], float)
        H = g.bbox[3] - g.bbox[1]
        rg = (boxes.max(0) - boxes.min(0)) / H if len(boxes) else np.zeros(4)
        out["rows"].append({"stem": stem, "gt": list(g.bbox), "found": nf, "gone": sum(1 for o in on if not o),
                            "srcs": dict(Counter(o[0].source for o in on if o)), "range": [round(float(v), 2) for v in rg],
                            "states": "".join(s[0].upper() for s in states)})
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("arms", nargs="+"); ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    stems = sorted(jg.train_frames()["ordinary"])
    with Pool(a.jobs) as p:
        res = p.map(work, [(arm, s) for arm in a.arms for s in stems], chunksize=2)
    for arm in a.arms:
        rs = [r for r in res if r["arm"] == arm]
        rows = [x for r in rs for x in r["rows"]]
        (OUT / f"flick_cause_{arm}.json").write_text(json.dumps(rows, indent=0))
        ever, always = sum(r["ever"] for r in rs), sum(r["always"] for r in rs)
        move = [x for x in rows if x["gone"] == 0]
        gone = [x for x in rows if x["gone"] > 0]
        print(f"== {arm}: barrels ever found {ever}, always found {always}, flickering {len(rows)} ({100 * len(rows) / max(1, ever):.1f} % of ever found)")
        print(f"   a box is on it in every run, it only moves across the tolerance: {len(move)}")
        edge = Counter(("left", "top", "right", "bottom")[int(np.argmax(x["range"]))] for x in move)
        print(f"      the edge that moves most: {dict(edge)}; drawn by more than one stage across the runs: {sum(len(x['srcs']) > 1 for x in move)}")
        print(f"   no box on it in some runs: {len(gone)}; by the stage that draws it when it is there: {dict(Counter(max(x['srcs'], key=x['srcs'].get) if x['srcs'] else 'never' for x in gone))}")
        print(f"      of these, found in 9 or 10 of 11 runs: {sum(x['found'] >= 9 for x in gone)}; in 1 or 2: {sum(x['found'] <= 2 for x in gone)}")
        for x in sorted(rows, key=lambda x: min(x["found"], 11 - x["found"]), reverse=True)[:14]:
            print(f"      {x['stem'][5:]:32s} {x['states']} gone {x['gone']:2d} {x['srcs']} range l/t/r/b {x['range']}")
