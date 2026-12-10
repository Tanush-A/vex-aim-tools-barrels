#!/usr/bin/env python3
"""Write the version specs of this experiment (PREREG section 4) into experiments/versions/specs/: each base's spec plus
``"shape": {"checks": ..., "on": ...}``. The numbers are ``ShapeConfig``'s defaults (PREREG section 3).

    python mkspecs.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPECS = HERE.parent / "versions" / "specs"
WHAT = {"s2": "outline support (rank 2): removed when both sides and the base read no better than the decoy outlines",
        "s3": "around and inside (rank 3): removed when the sides run on above the top with no top edge and no box on top, "
              "or the stripe layout score is under 0.25",
        "s23": "ranks 2 and 3 combined: removed by the run-on rule, or when the soft score (outline margin and layout) is under 0.4"}
ON = {"today_H0": ("half", "the boxes the half pass adds (no structure check)"),
      "R1_H0": ("half", "the boxes the half pass adds (no structure check)"),
      "N10S1": ("patch", "the boxes the wider windows in patches add (on no box of N10S1 without them)")}


def main():
    for base, (on, which) in ON.items():
        b = json.loads((SPECS / f"{base}.json").read_text())
        for c, text in WHAT.items():
            spec = dict(b["spec"])
            spec["shape"] = {"checks": c, "on": on}
            out = {"note": f"{base} + shape check {c} on {which}: {text} (2026-12-09)", "from": "2026-12-09_shape_checks", "spec": spec}
            (SPECS / f"{base}_{c}.json").write_text(json.dumps(out, indent=1) + "\n")
            print("wrote", f"{base}_{c}")


if __name__ == "__main__":
    main()
