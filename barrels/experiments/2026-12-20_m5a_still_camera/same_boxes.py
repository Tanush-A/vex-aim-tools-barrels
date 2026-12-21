#!/usr/bin/env python3
"""M5a, stop condition S2: on the clean photos a version with ``still_gentle`` draws exactly its base's boxes.
Compares the ``boxes.json`` that ``check.py --clean`` wrote for each version with the stored clean boxes of its base
(results/2026-12-13_c2/versions_cal/C2 or N2: the base's own run of 2026-12-13). Nothing is run here.

    same_boxes.py DIR [DIR ...]        each DIR holds <version name>/boxes.json"""
from __future__ import annotations

import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "results" / "2026-12-13_c2" / "versions_cal"
BASES = {"No-correction": "C2", "With-correction": "N2"}


def main() -> int:
    bad = 0
    for d in sys.argv[1:]:
        for p in sorted(Path(d).glob("*/boxes.json")):
            name = p.parent.name
            base = next((b for b in BASES if name.startswith(b + "+")), None)
            if base is None:
                continue
            mine = json.loads(p.read_text())
            ref = json.loads((BASE / BASES[base] / "boxes.json").read_text())
            diff = sorted(s for s in set(mine) | set(ref) if mine.get(s) != ref.get(s))
            print(f"{name}: {len(mine)} frames, {sum(len(v) for v in mine.values())} boxes; frames whose boxes differ from {base}'s stored clean boxes: {len(diff)}"
                  + (f" ({', '.join(diff[:5])})" if diff else ""))
            bad += len(diff)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
