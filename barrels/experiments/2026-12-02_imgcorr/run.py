#!/usr/bin/env python3
"""Judge every correction x mode against today's default (plan: PREREG.md). Train frames only.

    python barrels/experiments/2026-12-02_imgcorr/run.py [--arms C_exposure:W,...] [--workers 6]

Every arm and the baseline run on the ordinary train frames (each frame in its own worker, each image read once);
then ``judge.compare`` per arm with the stored margins. Writes results/2026-12-02_imgcorr/judge_<arm>/ (judge.md,
judge.json, changes.csv), summary.md, summary.json, and timing.json (ms per frame of each correction alone).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corr  # noqa: E402

from barrels import conditions as cnd  # noqa: E402
from barrels import counting as ct, judge as jg  # noqa: E402

OUT = corr.BARRELS / "results" / "2026-12-02_imgcorr"
BASE = "baseline"
ALL_ARMS = [f"{n}:{m}" for n in corr.CORRECTIONS for m in corr.MODES]

_DETS: dict = {}
_TRUTH = None


def _init(arms):
    global _DETS
    _DETS = {BASE: jg.fixed_detector()} | {a: corr.detector_for(*a.split(":")) for a in arms}


def _one(stem):
    frame = jg.load_frame(stem)
    out, secs = {}, {}
    for n, d in _DETS.items():
        t0 = time.perf_counter()
        out[n] = list(d(stem, frame))
        secs[n] = time.perf_counter() - t0
    tc = {}
    for n, fn in corr.CORRECTIONS.items():
        t0 = time.perf_counter()
        fn(np.asarray(frame.bgr))
        tc[n] = time.perf_counter() - t0
    return stem, out, secs, tc


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default=",".join(ALL_ARMS))
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()
    arms = [a for a in args.arms.split(",") if a]
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    jg.require_train(stems)
    truth = jg.load_truth(stems)
    runs = {n: jg.Run(n, getattr(d, "describe", n)) for n, d in ({BASE: jg.fixed_detector()} | {a: corr.detector_for(*a.split(":")) for a in arms}).items()}
    tcorr = {n: [] for n in corr.CORRECTIONS}
    with Pool(args.workers, initializer=_init, initargs=(arms,)) as pool:
        for stem, out, secs, tc in pool.imap_unordered(_one, stems, chunksize=2):
            for n, preds in out.items():
                runs[n].boxes[stem] = preds
                runs[n].counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
                runs[n].seconds += secs[n]
            for n, t in tc.items():
                tcorr[n].append(t)
    timing = {n: round(1000 * float(np.mean(v)), 2) for n, v in tcorr.items()}
    timing["_baseline_pipeline_ms"] = round(1000 * runs[BASE].seconds / len(stems), 1)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "timing.json").write_text(json.dumps(timing, indent=1) + "\n")
    rows = []
    prev = json.loads((OUT / "summary.json").read_text()) if (OUT / "summary.json").exists() else {}
    for a in arms:
        runs[a].name = a
        j = jg.compare(runs[BASE], runs[a], frames, truth)
        jg.write(j, OUT / f"judge_{a.replace(':', '_')}")
        b, c = j.total
        gained = [ch for ch in j.changes if ch.judged and ch.kind == "gained"]
        lost = [ch for ch in j.changes if ch.judged and ch.kind == "lost"]
        fr_g = len({ch.stem for ch in gained}); fr_l = len({ch.stem for ch in lost})
        places = {p: round(cc.found_w - bb.found_w, 2) for p, (bb, cc) in j.places.items()}
        rows.append({"arm": a, "verdict": j.result, "found": round(c.found_w, 2), "base_found": round(b.found_w, 2), "d_found": round(c.found_w - b.found_w, 2),
                     "barrels_gained": len(gained), "barrels_lost": len(lost), "frames_gained": fr_g, "frames_lost": fr_l,
                     "extra": round(c.extra_w, 2), "base_extra": round(b.extra_w, 2), "clean_empty": c.clean_empty, "base_clean_empty": b.clean_empty,
                     "cluttered_empty": round(c.cluttered_empty_w, 2), "base_cluttered_empty": round(b.cluttered_empty_w, 2),
                     "per_frame_found": c.found, "base_per_frame_found": b.found, "barrels": b.barrels, "placements": b.placements,
                     "places": places, "reason": j.verdict.reason, "ms_correction": timing[a.split(":")[0]],
                     "ms_pipeline": round(1000 * runs[a].seconds / len(stems), 1)})
        print(f"{a:28s} {j.result:20s} found {b.found_w:.1f} -> {c.found_w:.1f} ({c.found_w - b.found_w:+.1f}); +{len(gained)}/-{len(lost)} barrels; "
              f"extra {b.extra_w:.1f} -> {c.extra_w:.1f}; clean-empty {c.clean_empty}; clutter-empty {c.cluttered_empty_w:.1f}", flush=True)
    allrows = {r["arm"]: r for r in prev.get("arms", [])} | {r["arm"]: r for r in rows}
    (OUT / "summary.json").write_text(json.dumps({"timing_ms": timing, "arms": list(allrows.values())}, indent=1) + "\n")


if __name__ == "__main__":
    main()
