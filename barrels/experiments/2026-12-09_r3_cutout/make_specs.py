"""Write the version files of R3 into experiments/versions/specs: each base (today, R1, N10S1) with the cutout (both
parts), with part a only (the colors), with part b only (the boundaries). ``python make_specs.py``."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

ARMS = {"R3": (True, "the cutout: wider colors inside a stripe's outline + no stripe join across two outlines"),
        "R3c": ({"cuts": False}, "the cutout, part a only: wider colors inside a stripe's outline"),
        "R3j": ({"colors": False}, "the cutout, part b only: no stripe join across two outlines")}

for base in ("today", "R1", "N10S1"):
    for arm, (opt, words) in ARMS.items():
        spec = dict(V.spec(base))
        spec["cutout"] = opt
        name = f"{arm}_{base}"
        (V.SPECS / f"{name}.json").write_text(json.dumps({"note": f"{base} + {words} (R3, 2026-12-09)", "from": "2026-12-09_r3_cutout", "spec": spec}, indent=1) + "\n")
        print(name)
