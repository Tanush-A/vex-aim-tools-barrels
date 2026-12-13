#!/usr/bin/env python3
"""The judged runs of L-g use 2 for one noise model (PREREG.md, Amendment 2): three calls of
``experiments/versions/check.py``, one after the other, so that the whole set holds one shared heavy slot.

    python experiments/2026-12-12_lg_table/run_checks.py old|cal [--jobs 3]

Run it through the slot wrapper (``.claude/heavy/heavy.py``). Writes results/2026-12-12_lg_table/versions_<noise>,
vs_C1s_<noise>, vs_N10S1_<noise>.
"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CHECK = ROOT / "experiments" / "versions" / "check.py"
OUT = ROOT / "results" / "2026-12-12_lg_table"
C, N = ["C1s_tr", "C1s_ta"], ["N10S1_q2p", "N10S1b_tr", "N10S1b_ta"]


def main() -> int:
    noise = sys.argv[1]
    assert noise in ("old", "cal")
    jobs = sys.argv[sys.argv.index("--jobs") + 1] if "--jobs" in sys.argv else "3"
    calls = [(C, ["--base", "C1s", "--skip", "gate,flicker"], f"vs_C1s_{noise}"),
             (N, ["--base", "N10S1", "--skip", "gate,flicker"], f"vs_N10S1_{noise}"),
             (C + N, [], f"versions_{noise}")]
    rc = 0
    for names, extra, out in calls:
        t0 = time.time()
        cmd = [sys.executable, str(CHECK), *names, *extra, "--noise", noise, "--out", str(OUT / out), "--jobs", jobs]
        print("RUN", " ".join(cmd), flush=True)
        r = subprocess.run(cmd).returncode
        print(f"DONE {out}: rc {r}, {time.time() - t0:.0f} s", flush=True)
        rc = rc or r
    return rc


if __name__ == "__main__":
    sys.exit(main())
