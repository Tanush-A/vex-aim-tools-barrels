#!/usr/bin/env python3
"""M5a: the flicker run of a judged version beside its base's stored run, by place (brightness 1 left out).
Reads the two ``flicker.json`` files that ``check.py`` wrote; nothing is run.

    flicker_by_place.py MINE_DIR BASE_DIR        (each holds flicker.json)"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from barrels import conditions as cnd, counting as ct, flicker as fk

KEYS = ("steady", "flickering", "ever_found", "edge_moves", "boxes_compared", "strays_blinking", "shown_unsteady", "shown_jumpy")


def by_place(path: Path) -> dict:
    frames = json.loads((path / "flicker.json").read_text())["snapshot"]["frames"]
    groups: dict = defaultdict(list)
    for r in frames:
        if fk.is_gated(r["stem"]):
            groups[cnd.info(ct.condition_of(r["stem"])).place].append(r)
            groups["all"].append(r)
    return {p: fk.summarize(rows) for p, rows in groups.items()}


def main() -> int:
    mine, base = by_place(Path(sys.argv[1])), by_place(Path(sys.argv[2]))
    print("base -> this version, per place (brightness 1 left out)\n")
    print("| place | steady | flickering (of ever found) | edge moves (of compared) | stray boxes that come and go | shown on/off | shown jumps |")
    print("|---|---|---|---|---|---|---|")
    for p in sorted(mine, key=lambda x: (x == "all", x)):
        b, m = base[p], mine[p]
        print(f"| {p} | {b['steady']} -> {m['steady']} | {b['flickering']} of {b['ever_found']} -> {m['flickering']} of {m['ever_found']} | "
              f"{b['edge_moves']} of {b['boxes_compared']} -> {m['edge_moves']} of {m['boxes_compared']} | {b['strays_blinking']} -> {m['strays_blinking']} | "
              f"{b['shown_unsteady']} -> {m['shown_unsteady']} | {b['shown_jumpy']} -> {m['shown_jumpy']} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
