"""The contrast-gaps additions re-judged under today's eval (plan: PREREG.md). Runs the 2026-11-27 experiment's own
``run.py`` (the same families, grids and fold rule) with its output in ``results/2026-12-02_contrast_gaps_rejudge/``.

    python barrels/experiments/2026-12-02_contrast_gaps_rejudge/rejudge.py              # leave one place out: E H S B O ALL
    python barrels/experiments/2026-12-02_contrast_gaps_rejudge/rejudge.py --insample   # second round, in-sample, report only
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BARRELS = HERE.parents[1]
OUT = BARRELS / "results" / "2026-12-02_contrast_gaps_rejudge"
os.environ["GAPS_OUT"] = str(OUT)                       # read by run.py at import (and so by its pool workers)
sys.path.insert(0, str(BARRELS / "src"))
sys.path.insert(0, str(BARRELS / "experiments" / "2026-11-27_contrast_gaps"))
import run as orig  # noqa: E402

assert orig.OUT == OUT, orig.OUT

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:2] == ["--insample"]:
        raise SystemExit(orig.main_insample())
    raise SystemExit(orig.main(sys.argv[1:] or list(orig.FAMILIES) + ["ALL"]))
