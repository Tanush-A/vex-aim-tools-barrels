#!/usr/bin/env python3
"""Stacking: the clean judge (S1-S4 and the reference arms) and the photo-noise check (S1-S4, seeds 1-6). Plan: PREREG.md.

    python barrels/experiments/2026-12-02_stack/run.py [--workers 7]

Writes results/2026-12-02_stack/judge_<arm>/, clean.json, noise.json, summary.md.
"""
from __future__ import annotations

import argparse
import json
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stack  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg, pipeline as pl  # noqa: E402

OUT = stack.BARRELS / "results" / "2026-12-02_stack"
BASE = "baseline"
CLEAN = ["R_none"] + list(stack.ARMS)
NOISY = ["S1", "S2", "S3", "S4"]
GAIN, SIGMA, SEEDS = 0.03, 2.0, (1, 2, 3, 4, 5, 6)
MARGIN = 5.70

_D: dict = {}


def noisy(frame, seed: int, stem: str):
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


def _none(stem, frame):
    return stack.run(frame, None, False, False)


def _init():
    global _D
    _D = {BASE: jg.fixed_detector(), "R_none": _none} | {a: stack.detector(a) for a in stack.ARMS}


def _one(stem):
    frame = jg.load_frame(stem)
    out = {(0, n): list(_D[n](stem, frame)) for n in [BASE] + CLEAN}
    for s in SEEDS:
        f = noisy(frame, s, stem)
        for n in [BASE] + NOISY:
            out[(s, n)] = list(_D[n](stem, f))
    return stem, out


def row(j) -> dict:
    b, c = j.total
    g = [x for x in j.changes if x.judged and x.kind == "gained"]
    lo = [x for x in j.changes if x.judged and x.kind == "lost"]
    return {"verdict": j.result, "found": round(c.found_w, 2), "base_found": round(b.found_w, 2), "d_found": round(c.found_w - b.found_w, 2),
            "per_frame": c.found, "base_per_frame": b.found, "gained": len(g), "lost": len(lo),
            "frames_gained": len({x.stem for x in g}), "frames_lost": len({x.stem for x in lo}),
            "extra": round(c.extra_w, 2), "base_extra": round(b.extra_w, 2), "clean_empty": c.clean_empty,
            "cluttered_empty": round(c.cluttered_empty_w, 2), "base_cluttered_empty": round(b.cluttered_empty_w, 2),
            "places": {p: round(cc.found_w - bb.found_w, 2) for p, (bb, cc) in j.places.items() if abs(cc.found_w - bb.found_w) > 1e-9},
            "reason": j.verdict.reason}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=7)
    args = ap.parse_args()
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    jg.require_train(stems)
    truth = jg.load_truth(stems)
    runs: dict = {}
    with Pool(args.workers, initializer=_init) as pool:
        for stem, out in pool.imap_unordered(_one, stems, chunksize=2):
            for k, preds in out.items():
                r = runs.setdefault(k, jg.Run(f"{k[1]}" + (f" seed {k[0]}" if k[0] else "")))
                r.boxes[stem] = preds
                r.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
    same = all([b.bbox for b in runs[(0, "R_none")].boxes[s]] == [b.bbox for b in runs[(0, BASE)].boxes[s]] for s in stems)
    OUT.mkdir(parents=True, exist_ok=True)
    clean = {"R_none_identical_to_detect_frame": same}
    for a in stack.ARMS:
        runs[(0, a)].name = a
        j = jg.compare(runs[(0, BASE)], runs[(0, a)], frames, truth)
        jg.write(j, OUT / f"judge_{a}")
        clean[a] = row(j)
        print(a, clean[a]["verdict"], clean[a]["found"], clean[a]["d_found"], flush=True)
    noise = {}
    for a in NOISY:
        noise[a] = []
        for s in SEEDS:
            j = jg.compare(runs[(s, BASE)], runs[(s, a)], frames, truth)
            noise[a].append({"seed": s} | row(j))
    (OUT / "clean.json").write_text(json.dumps(clean, indent=1) + "\n")
    (OUT / "noise.json").write_text(json.dumps(noise, indent=1) + "\n")
    L = [f"# Stacking: results (train frames; today = 168.08 of 219)", "", f"R_none identical to pipeline.detect_frame on all {len(stems)} frames: {same}", "",
         "| arm | verdict | found | Δ | gained / lost (frames) | boxes not on a barrel | clean-empty | clutter-empty |", "|---|---|---|---|---|---|---|---|"]
    for a in stack.ARMS:
        r = clean[a]
        L.append(f"| {a} | {r['verdict']} | {r['found']:.2f} | {r['d_found']:+.2f} | {r['gained']} / {r['lost']} ({r['frames_gained']} / {r['frames_lost']}) | "
                 f"{r['base_extra']:.2f} → {r['extra']:.2f} | {r['clean_empty']} | {r['base_cluttered_empty']:.1f} → {r['cluttered_empty']:.1f} |")
    L += ["", "| arm | Δ per seed 1-6 | min / mean / max | clean-empty on any seed | verdicts |", "|---|---|---|---|---|"]
    for a in NOISY:
        d = [r["d_found"] for r in noise[a]]
        L.append(f"| {a} | {', '.join(f'{x:+.2f}' for x in d)} | {min(d):+.2f} / {np.mean(d):+.2f} / {max(d):+.2f} | "
                 f"{sum(r['clean_empty'] for r in noise[a])} | {', '.join(r['verdict'].replace('NO CLEAR DIFFERENCE', 'no clear') for r in noise[a])} |")
    L += ["", "Places that moved (clean run):", ""] + [f"- {a}: {clean[a]['places']}" for a in stack.ARMS]
    (OUT / "summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
