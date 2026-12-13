#!/usr/bin/env python3
"""L-d2 (2026-12-12): the judged runs of PREREG.md, one after the other, as ONE heavy command (one shared slot):

    PYTHONPATH=$W/src python <heavy.py> "L-d2 judged" -- python run_judged.py [--jobs 3] [--only TAG,TAG]

1. versions_old   check.py today_low C1s_low N10S1_low            (against today: pass rule, six seeds, gate, flicker)
2. vs_C1s_old     check.py C1s_low --base C1s --skip gate,flicker  (against its own base: pass rule, six seeds)
3. vs_N10S1_old   check.py N10S1_low --base N10S1 --skip gate,flicker
4. versions_cal, 5. vs_C1s_cal, 6. vs_N10S1_cal: the same under the camera-matched noise
7. pytest         python -m pytest -q

Each step's output goes to results/2026-12-12_ld2_bottom/<tag>.log; a line per step to run_judged.log. A step that
fails does not stop the next one. Nothing here changes a detector or a label.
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


def steps(jobs: int) -> list[tuple[str, list[str], Path]]:
    py = sys.executable
    out = []
    for noise in ("old", "cal"):
        out.append((f"versions_{noise}", [py, CHECK, "today_low", "C1s_low", "N10S1_low", "--noise", noise, "--out", str(OUT / f"versions_{noise}"),
                                          "--jobs", str(jobs)], ROOT))
        for base in ("C1s", "N10S1"):
            out.append((f"vs_{base}_{noise}", [py, CHECK, f"{base}_low", "--base", base, "--skip", "gate,flicker", "--noise", noise,
                                               "--out", str(OUT / f"vs_{base}_{noise}"), "--jobs", str(jobs)], ROOT))
    out.append(("pytest", [py, "-m", "pytest", "-q"], ROOT))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--only", default="", help="comma list of step tags")
    a = ap.parse_args()
    only = set(filter(None, a.only.split(",")))
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    for tag, cmd, cwd in steps(a.jobs):
        if only and tag not in only:
            continue
        t0 = time.time()
        with open(OUT / f"{tag}.log", "w") as fh:
            rc = subprocess.call(cmd, cwd=cwd, stdout=fh, stderr=subprocess.STDOUT)
        with open(OUT / "run_judged.log", "a") as fh:
            fh.write(f"{dt.datetime.now():%m-%d %H:%M:%S} {tag}: rc {rc}, {time.time() - t0:.0f} s\n")
        bad += rc != 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
