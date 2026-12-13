#!/usr/bin/env python3
"""Step 2 of L-g in one command (one wait for a shared heavy slot): ``measure.py``, then ``danger.py``.

    python experiments/2026-12-12_lg_table/step2.py --jobs 3
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import danger  # noqa: E402
import measure  # noqa: E402

if __name__ == "__main__":
    sys.exit(measure.main() or danger.main())
