#!/usr/bin/env python3
"""Do existing versions still give their stored boxes? Compares ``<dir>/<name>/boxes.json`` (written by
``check_multi.py`` on this branch) with the stored ``results/versions/<name>/boxes.json`` on every frame.

    python same_boxes.py results/2026-12-12_lce_closeup/versions_old today C1s N10S1
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    folder, names = Path(sys.argv[1]), sys.argv[2:]
    bad = 0
    for n in names:
        new = json.loads((folder / n / "boxes.json").read_text())
        ref = ROOT / "results" / "versions" / n / "boxes.json"
        if not ref.exists():
            print(f"{n:10s} no stored boxes at {ref}")
            continue
        old = json.loads(ref.read_text())
        diff = [s for s in sorted(set(new) | set(old)) if new.get(s) != old.get(s)]
        bad += len(diff)
        print(f"{n:10s} {len(new)} frames, {sum(len(v) for v in new.values())} boxes: "
              + ("identical to the stored boxes" if not diff else f"{len(diff)} frames DIFFER: {diff[:5]}"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
