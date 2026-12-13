#!/usr/bin/env python3
"""L-d2 (2026-12-12): the judged runs of PREREG.md, in the stages of its amendment 1. One stage = ONE heavy command:

    PYTHONPATH=$W/src python <heavy.py> "L-d2 stage 1" -- python run_judged.py --stage 1 [--jobs 3]

Stage 1, clean photos only (``check.py --clean``: no seeds, no gate, no flicker), three short calls in one slot:
    clean_vs_today   today_low C1s_low N10S1_low against today
    clean_vs_C1s     C1s_low against C1s
    clean_vs_N10S1   N10S1_low against N10S1
Stage 2, only after a real clean gain, C1s_low alone:
    full_old         the full check under the old noise (six seeds, the count gate, the flicker run)
Stage 3, only if stage 2 passes, C1s_low alone:
    seeds_cal        its six seeds under the camera-matched noise (--skip gate,flicker)

Each call's output goes to results/2026-12-12_ld2_bottom/<tag>.log; a line per call to run_judged.log. Nothing here
changes a detector or a label. pytest is run by itself (``cd barrels && python -m pytest -q``).
"""
from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_ld2_bottom"
CHECK = str(ROOT / "experiments" / "versions" / "check.py")


def steps(stage: int, jobs: int) -> list[tuple[str, list[str]]]:
    py, j = sys.executable, ["--jobs", str(jobs)]
    if stage == 1:
        return [("clean_vs_today", [py, CHECK, "today_low", "C1s_low", "N10S1_low", "--clean", "--out", str(OUT / "clean_vs_today")] + j),
                ("clean_vs_C1s", [py, CHECK, "C1s_low", "--base", "C1s", "--clean", "--out", str(OUT / "clean_vs_C1s")] + j),
                ("clean_vs_N10S1", [py, CHECK, "N10S1_low", "--base", "N10S1", "--clean", "--out", str(OUT / "clean_vs_N10S1")] + j)]
    if stage == 2:
        return [("full_old", [py, CHECK, "C1s_low", "--noise", "old", "--out", str(OUT / "full_old")] + j)]
    if stage == 3:
        return [("seeds_cal", [py, CHECK, "C1s_low", "--noise", "cal", "--skip", "gate,flicker", "--out", str(OUT / "seeds_cal")] + j)]
    raise SystemExit("--stage is 1, 2 or 3")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, required=True)
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    for tag, cmd in steps(a.stage, a.jobs):
        t0 = time.time()
        with open(OUT / f"{tag}.log", "w") as fh:
            rc = subprocess.call(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
        with open(OUT / "run_judged.log", "a") as fh:
            fh.write(f"{dt.datetime.now():%m-%d %H:%M:%S} stage {a.stage} {tag}: rc {rc}, {time.time() - t0:.0f} s\n")
        bad += rc != 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
