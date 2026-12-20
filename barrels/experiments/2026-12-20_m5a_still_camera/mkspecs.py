#!/usr/bin/env python3
"""M5a: write the spec files of the registered versions (PREREG.md). A version = its base's spec, as it is today, plus
``still_gentle``. Run once; the files in experiments/versions/specs/ are what the versions run from."""
from __future__ import annotations

import json
from pathlib import Path

SPECS = Path(__file__).resolve().parents[1] / "versions" / "specs"
LEAD = {"base": "vote", "memory": "touch"}
FALLBACK = {"memory": "touch"}
WHAT = ("a gentler still camera: a pixel is painted when two of the three copies paint it, each read on its own, and the memory keeps a "
        "pixel only where it touches such paint (M5a, 2026-12-20)")
ROWS = [
    ("No-correction+gentler-still-camera", "C2", LEAD, "No-correction with " + WHAT),
    ("With-correction+gentler-still-camera", "N2", LEAD, "With-correction with " + WHAT),
    ("No-correction+still-camera-touching-memory", "C2", FALLBACK,
     "No-correction with the still camera's memory kept only where it touches paint the median picture paints (M5a's fallback rule, 2026-12-20)"),
]


def main() -> None:
    for name, base, rule, note in ROWS:
        spec = json.loads((SPECS / f"{base}.json").read_text())["spec"]
        spec["still_gentle"] = rule
        (SPECS / f"{name}.json").write_text(json.dumps({"note": note, "from": "2026-12-20_m5a_still_camera", "base": base, "spec": spec}, indent=1) + "\n")
        print(name)


if __name__ == "__main__":
    main()
