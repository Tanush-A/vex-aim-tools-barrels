#!/usr/bin/env python3
"""Step 0: run the four detector versions on every ordinary train frame, clean and on noise seeds 1-6, and store
their boxes, each box's state (counting.classify_frame) and its HOG on that same photo; also the labelled boxes
(and mirrors) and the random boxes of each frame with their HOG. One file per frame in results/.../cache/.

    python collect.py [--jobs 6] [--limit N]
"""
from __future__ import annotations

import argparse
import json
import time
from multiprocessing import Pool

import numpy as np

import common as C

_D = {}


def _init():
    V = C.versions_module()
    for n in C.VERSIONS:
        _D[n] = V.make(n)


def one(args):
    stem, rows = args
    out = C.CACHE / f"{stem}.npz"
    if out.exists():
        return stem, None
    M = C.metric_module()
    from barrels import pipeline as pl
    f0 = C.jg.load_frame(stem)
    gts, clean = C.ct.load_gts([stem])
    gts, clean = gts[stem], clean[stem]
    g0 = C.gray_of(f0)
    gt_bb = [g.bbox for g in gts]
    rnd = C.random_boxes(stem, gts, f0.rgb.shape, rows)
    rec = {"gt_bb": np.array(gt_bb, float).reshape(-1, 4), "gt_f": C.feats(g0, gt_bb), "gt_fm": C.feats(g0, gt_bb, mirror=True),
           "rnd_bb": np.array(rnd, float).reshape(-1, 4), "rnd_f": C.feats(g0, rnd)}
    seeds, vers, bbs, cols, states, fs, srcs = [], [], [], [], [], [], []
    secs = {}
    same_today = None
    for s in C.SEEDS:
        f = f0 if s == 0 else M.noisy(f0, s, stem)
        g = g0 if s == 0 else C.gray_of(f)
        for vi, n in enumerate(C.VERSIONS):
            t = time.perf_counter()
            boxes = list(_D[n](f))
            secs[f"{n}:{s}"] = time.perf_counter() - t
            if s == 0 and n == "today":
                same_today = [b.bbox for b in boxes] == [b.bbox for b in pl.detect_frame(f)]
            st = C.ct.classify_frame(stem, boxes, gts, clean).boxes
            for b, k in zip(boxes, st):
                seeds.append(s); vers.append(vi); bbs.append(b.bbox); cols.append(int(b.color)); states.append(k); srcs.append(str(b.source))
            if boxes:
                fs.append(C.feats(g, [b.bbox for b in boxes]))
    rec.update(p_seed=np.array(seeds, int), p_ver=np.array(vers, int), p_bb=np.array(bbs, float).reshape(-1, 4),
               p_col=np.array(cols, int), p_state=np.array(states, dtype="U12"), p_src=np.array(srcs, dtype="U40"),
               p_f=(np.concatenate(fs) if fs else np.zeros((0, C.DIM), np.float32)))
    np.savez_compressed(out, **rec)
    return stem, {"secs": secs, "same_today": same_today, "clean": bool(clean), "n_gt": len(gts)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    C.CACHE.mkdir(parents=True, exist_ok=True)
    stems = C.ordinary_stems()
    if a.limit:
        stems = stems[:: max(1, len(stems) // a.limit)]
    # the bottom-row range of the labelled train boxes (all 261 ordinary frames; labels only, no pixels)
    bots = [g.bbox[3] for s, v in C.ct.load_gts(C.ordinary_stems())[0].items() for g in v]
    rows = (float(min(bots)), float(max(bots)))
    meta_p = C.OUT / "collect_meta.json"
    meta = C.load_json(meta_p) if meta_p.exists() else {}
    meta.update({"versions_root": str(C.VROOT), "versions_commit": C.VERSIONS_COMMIT, "versions": C.VERSIONS, "seeds": C.SEEDS,
                 "bottom_rows": rows})
    meta.setdefault("frames", {})
    t0 = time.time()
    with Pool(a.jobs, initializer=_init) as pool:
        for i, (stem, info) in enumerate(pool.imap_unordered(one, [(s, rows) for s in stems], chunksize=1)):
            if info:
                meta["frames"][stem] = info
            if i % 20 == 0:
                print(f"{i + 1}/{len(stems)} {time.time() - t0:.0f}s", flush=True)
    meta_p.write_text(json.dumps(meta, indent=0))
    bad = [s for s, v in meta["frames"].items() if v.get("same_today") is False]
    print("version 'today' identical to pipeline.detect_frame on every clean frame:", not bad, bad[:5])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
