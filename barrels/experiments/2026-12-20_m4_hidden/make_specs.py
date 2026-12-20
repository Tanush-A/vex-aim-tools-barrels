#!/usr/bin/env python3
"""M4 (2026-12-20): write the spec files of the judged versions into experiments/versions/specs/. Each is its base's
spec as it stands today plus the keys of the fix (a full copy: ``versions.py`` knows aliases, not "base plus keys"; if
C2.json or N2.json changes, run this again).

    python make_specs.py
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

SPECS = Path(__file__).resolve().parents[1] / "versions" / "specs"
BASES = {"Current": ("today", "Current"), "No-correction": ("C2", "No-correction (C2)"), "With-correction": ("N2", "With-correction (N2)")}
FIXES = {
    "occluder-edge": ({"x_side_photo": 1.0},
                      "a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's "
                      "straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and "
                      "numbers of 2026-11-27_occl_photo, arm cut)"),
    "occluder-edge-slack": ({"x_side_photo": 1.0, "x_side_slack": 0.1},
                            "the same with the allowance of 0.1 px per row for a box edge that curves a little (arm slack of 2026-11-27; "
                            "that number was chosen with occlx_03 in the fit: reported, in-sample)"),
}


def main() -> int:
    for base, (src, words) in BASES.items():
        spec0 = json.loads((SPECS / f"{src}.json").read_text()).get("spec", {})
        for fix, (det, note) in FIXES.items():
            spec = copy.deepcopy(spec0)
            spec["det"] = {**spec.get("det", {}), **det}
            name = f"{base}+{fix}"
            (SPECS / f"{name}.json").write_text(json.dumps({"note": f"{words} + {note} (M4, 2026-12-20)", "from": "2026-12-20_m4_hidden", "spec": spec}, indent=1) + "\n")
            print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
