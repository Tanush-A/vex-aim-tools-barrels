"""Writes the version files of R4 into experiments/versions/specs/ (one per base). Run once after changing ARMS.
A version = a base version's spec with stage 11 (``contrast``) fields changed."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPECS = HERE.parent / "versions" / "specs"
BASES = ("today", "R1", "N10S1")
ARMS = {  # suffix -> (ContrastConfig fields, the note)
    "P": ({"x_pass_mean": True}, "stage 11 strength over the passing columns only (x_pass_mean, the reference of 2026-12-04: FAILED alone)"),
}
if (HERE / "arms_r4.json").exists():
    ARMS.update({k: tuple(v) for k, v in json.loads((HERE / "arms_r4.json").read_text()).items()})

if __name__ == "__main__":
    for base in BASES:
        b = json.loads((SPECS / f"{base}.json").read_text())
        for suf, (con, note) in ARMS.items():
            spec = dict(b["spec"])
            spec["contrast"] = {**spec.get("contrast", {}), **con}
            out = {"note": f"{base} + {note}", "from": "2026-12-09_r4_half", "spec": spec}
            (SPECS / f"{base}_{suf}.json").write_text(json.dumps(out, indent=1) + "\n")
            print(f"{base}_{suf}")
