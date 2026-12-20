#!/usr/bin/env python3
"""Found on the clean photos with brightness 1 left out (the headline since 2026-12-19), from the boxes a ``check.py``
run stored (``boxes.json``: every ordinary train frame's clean boxes). No detector run.

    python scope.py results/2026-12-13_c2/versions_cal/C2/boxes.json [MORE ...]

Prints, per file: found of the placements over every train frame (``check.py``'s "found of 219", brightness 1 averaged
in) and over the frames in scope (the conditions lampcool1_wood, lampmid1_wood, lampwarm1_wood left out), the black
table, boxes off a barrel and boxes on cluttered empty frames in scope.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg
from barrels.detect_types import Barrel

BLACK = "home_black"


def numbers(boxes_json: Path) -> dict:
    d = json.loads(Path(boxes_json).read_text())
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    assert set(stems) <= set(d), f"{boxes_json}: {len(set(stems) - set(d))} train frames have no boxes"
    truth = jg.load_truth(stems)
    counts = {s: ct.classify_frame(s, [Barrel(color=c, bbox=tuple(bb), source=src) for c, bb, src in d[s]], truth.gts[s], truth.clean[s]) for s in stems}
    scope = [s for s in stems if fk.is_gated(s)]
    black = [s for s in scope if ct.place_of(s) == BLACK]
    ta, ts, tb = (ct.tally(counts, x, truth.placements) for x in (stems, scope, black))
    return {"all": round(ta.found_w, 2), "placements": ta.placements, "scope": round(ts.found_w, 2), "scope_placements": ts.placements,
            "black": round(tb.found_w, 2), "black_placements": tb.placements, "extra_scope": round(ts.extra_w, 2),
            "cluttered_empty_scope": round(getattr(ts, "cluttered_empty_w", float("nan")), 2), "clean_empty": getattr(ts, "clean_empty", None)}


def main() -> int:
    for p in sys.argv[1:]:
        n = numbers(Path(p))
        print(f"{p}: found {n['all']} of {n['placements']} (every train frame); in scope {n['scope']} of {n['scope_placements']}; "
              f"black table {n['black']} of {n['black_placements']}; boxes off a barrel in scope {n['extra_scope']}; "
              f"on cluttered empty frames {n['cluttered_empty_scope']}; on clean empty frames {n['clean_empty']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
