"""Write the version files of R3k (part b with the fix: boundaries only between ADJACENT outlines, only for that body
color; PREREG.md, second addendum) for today, R1 and N10S1. ``python make_specs_k.py``."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

for base in ("today", "R1", "N10S1"):
    spec = dict(V.spec(base))
    spec["cutout"] = {"colors": False, "adjacent": True}
    note = f"{base} + the cutout, part b only, fixed: no stripe join across the boundary between two ADJACENT outlines of one color, for that color only (R3, 2026-12-09)"
    (V.SPECS / f"R3k_{base}.json").write_text(json.dumps({"note": note, "from": "2026-12-09_r3_cutout", "spec": spec}, indent=1) + "\n")
    print(f"R3k_{base}")
