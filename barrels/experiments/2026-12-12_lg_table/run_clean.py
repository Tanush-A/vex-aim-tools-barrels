#!/usr/bin/env python3
"""Stage 1 of L-g (PREREG.md, Amendment 3): every version on the clean photos only, against its base.
Two calls of ``experiments/versions/check.py --clean``, one after the other, in one shared heavy slot.

    python experiments/2026-12-12_lg_table/run_clean.py [--jobs 3]

Writes results/2026-12-12_lg_table/clean_vs_C1s, clean_vs_N10S1.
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
C = ["C1s_tr", "C1s_ta", "C1s_tg", "C1s_p"]
N = ["N10S1_q2p", "N10S1b_tr", "N10S1b_ta", "N10S1_tg"]


def main() -> int:
    jobs = sys.argv[sys.argv.index("--jobs") + 1] if "--jobs" in sys.argv else "3"
    calls = [(C, ["--base", "C1s"], "clean_vs_C1s"), (N, ["--base", "N10S1"], "clean_vs_N10S1")]
    rc = 0
    for names, extra, out in calls:
        t0 = time.time()
        cmd = [sys.executable, str(CHECK), *names, *extra, "--clean", "--out", str(OUT / out), "--jobs", jobs]
        print("RUN", " ".join(cmd), flush=True)
        r = subprocess.run(cmd).returncode
        print(f"DONE {out}: rc {r}, {time.time() - t0:.0f} s", flush=True)
        rc = rc or r
    return rc


if __name__ == "__main__":
    sys.exit(main())
