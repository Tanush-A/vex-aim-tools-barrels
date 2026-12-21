#!/usr/bin/env python3
"""M5a, a quick identity check: on ONE clean photo the still camera does nothing, so a version with ``still_gentle``
must draw exactly its base's boxes. Every 13th train frame, both bases, the rules given (JSON) or the two lead rules.
The full proof is ``check.py NAME --clean --base BASE`` (0 gained, 0 lost) and the boxes.json files compared.

    clean_spot.py ['{"memory": "touch"}' ...]"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, judge as jg  # noqa: E402


def main() -> int:
    cv2.setNumThreads(1)
    rules = [json.loads(a) for a in sys.argv[1:]] or [{"memory": "touch", "newest": "touch"}, {"base": "vote", "memory": "touch"}]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])[::13]
    bad = 0
    for base in ("No-correction", "With-correction"):
        b = V.make(base)
        ds = [V.make(dict(V.spec(base), still_gentle=r)) for r in rules]
        same = [0] * len(rules)
        for s in stems:
            f = jg.load_frame(s)
            ref = [(x.color, x.bbox, x.source) for x in b.still([f])]
            for i, d in enumerate(ds):
                same[i] += ref == [(x.color, x.bbox, x.source) for x in d.still([f])]
        print(f"{base}: one clean photo, identical boxes on {same} of {len(stems)} frames (rules {rules})")
        bad += sum(len(stems) - n for n in same)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
