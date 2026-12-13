#!/usr/bin/env python3
"""The census of 2026-12-10_c1s_strays (every stray box of a version's flicker run, with the step that made it), run
for this experiment's versions and written under results/2026-12-12_lb_specks/census_<noise>/.

    python census_run.py C1s_solid N10S1_solid --noise cal --jobs 3 --stored results/2026-12-12_lb_specks/versions_cal

Same arguments as that ``census.py``; only the output folder differs. Measuring only.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "2026-12-10_c1s_strays"))
import census as CS  # noqa: E402

CS.OUT = ROOT / "results" / "2026-12-12_lb_specks"

if __name__ == "__main__":
    sys.exit(CS.main())
