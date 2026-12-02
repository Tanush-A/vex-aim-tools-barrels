#!/usr/bin/env python3
"""Round 2, part 1 (PREREG addendum): is D-W's gain luck? The photo re-shot (gain 0.97-1.03, Gaussian sigma 2; seeds
1-6, as experiments/2026-12-01_noise_contrast/run.py ``noisy``); today and each arm on the same noisy picture.

    python barrels/experiments/2026-12-02_imgcorr/noise.py [--workers 6]

Writes results/2026-12-02_imgcorr/noise.json and noise.md.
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
import corr  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg, pipeline as pl  # noqa: E402

OUT = corr.BARRELS / "results" / "2026-12-02_imgcorr"
GAIN, SIGMA, SEEDS = 0.03, 2.0, (1, 2, 3, 4, 5, 6)
ARMS = ("D_exposure_halfgray:W", "D_exposure_halfgray:K", "A2_gray_world_half:K")
BASE = "baseline"
MARGIN = 5.70

_DETS: dict = {}


def noisy(frame, seed: int, stem: str):
    """Exactly ``noisy`` of experiments/2026-12-01_noise_contrast/run.py."""
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


def _init():
    global _DETS
    _DETS = {BASE: jg.fixed_detector()} | {a: corr.detector_for(*a.split(":")) for a in ARMS}


def _one(stem):
    frame = jg.load_frame(stem)
    out = {}
    for seed in SEEDS:
        f = noisy(frame, seed, stem)
        for n, d in _DETS.items():
            out[(seed, n)] = list(d(stem, f))
    return stem, out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    jg.require_train(stems)
    truth = jg.load_truth(stems)
    names = (BASE,) + ARMS
    runs = {(s, n): jg.Run(f"{n} seed {s}") for s in SEEDS for n in names}
    with Pool(args.workers, initializer=_init) as pool:
        for stem, out in pool.imap_unordered(_one, stems, chunksize=2):
            for k, preds in out.items():
                runs[k].boxes[stem] = preds
                runs[k].counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
    rows = []
    for a in ARMS:
        for s in SEEDS:
            j = jg.compare(runs[(s, BASE)], runs[(s, a)], frames, truth)
            b, c = j.total
            rows.append({"arm": a, "seed": s, "verdict": j.result, "base_found": round(b.found_w, 2), "found": round(c.found_w, 2),
                         "d_found": round(c.found_w - b.found_w, 2), "base_extra": round(b.extra_w, 2), "extra": round(c.extra_w, 2),
                         "clean_empty": c.clean_empty, "base_clean_empty": b.clean_empty,
                         "cluttered_empty": round(c.cluttered_empty_w, 2), "base_cluttered_empty": round(b.cluttered_empty_w, 2),
                         "places": {p: round(cc.found_w - bb.found_w, 2) for p, (bb, cc) in j.places.items()}})
            print(f"{a:24s} seed {s}: {j.result:20s} today {b.found_w:.1f} arm {c.found_w:.1f} ({c.found_w - b.found_w:+.2f}); "
                  f"extra {b.extra_w:.1f} -> {c.extra_w:.1f}; clean-empty {b.clean_empty} -> {c.clean_empty}", flush=True)
    (OUT / "noise.json").write_text(json.dumps(rows, indent=1) + "\n")
    lines = ["# Round 2: photo-noise robustness (seeds 1-6; gain 0.97-1.03, sigma 2)", "",
             "| arm | seed | today | arm | Δ found | boxes not on a barrel (today → arm) | clean-empty | verdict |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['arm']} | {r['seed']} | {r['base_found']:.1f} | {r['found']:.1f} | {r['d_found']:+.2f} | {r['base_extra']:.1f} → {r['extra']:.1f} | "
                     f"{r['base_clean_empty']} → {r['clean_empty']} | {r['verdict']} |")
    lines += ["", "| arm | Δ min | Δ mean | Δ max | seeds Δ > 0 | seeds PASS and Δ > +5.70 |", "|---|---|---|---|---|---|"]
    for a in ARMS:
        d = [r["d_found"] for r in rows if r["arm"] == a]
        p = sum(r["verdict"] == jg.PASS and r["d_found"] > MARGIN for r in rows if r["arm"] == a)
        lines.append(f"| {a} | {min(d):+.2f} | {np.mean(d):+.2f} | {max(d):+.2f} | {sum(x > 0 for x in d)} of 6 | {p} of 6 |")
    (OUT / "noise.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-5:]))


if __name__ == "__main__":
    main()
