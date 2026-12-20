#!/usr/bin/env python3
"""M1a: writes the spec files of this experiment's versions into experiments/versions/specs/ (PREREG.md, section 5).
Each is its base's spec (No-correction = C2, With-correction = N2, as they stand when this runs) plus one key,
``table_far``. Run once; the files are committed.

    python specs.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

WIN = {"o_hi": 20, "b_lo": 95, "b_s": 35}                   # the wider window: With-correction's, with the blue floor at 35
PATCH = {"mode": "nodown", "link": 10, "fill": 0.4}          # With-correction's own patch numbers (its ``sized`` entry)
T_ALL, T_FOLDS = 4, (2, 6)                                   # fit.py: every place together picks 4; the folds without the glass table 2, without the wood desk 6
FROM = "2026-12-20_m1a_table_far"


def versions() -> dict[str, tuple[str, dict, str]]:
    """name -> (base name, the ``table_far`` entry, the note)."""
    out = {}
    for base in ("No-correction", "With-correction"):
        far = f"a pixel may take a wider color range (orange hue to 20, blue hue from 95, blue S from 35) only when its color is at least {{t}} hue steps from every color the table shows in the bottom rows"
        out[f"{base}+table-far-colors-in-patches"] = (base, {"win": WIN, "t": T_ALL, "patch": PATCH},
            f"{base} + wider colors far from the table, in barrel-sized patches: " + far.format(t=T_ALL) + ", and only in a patch the size of a barrel (M1a, 2026-12-20)")
        for t in T_FOLDS:
            out[f"{base}+table-far-colors-in-patches-T{t}"] = (base, {"win": WIN, "t": t, "patch": PATCH},
                f"the same with the distance {t}: the number picked when the {'glass table' if t == 2 else 'wood desk'} is left out of the fit; used only for that place's held-out frames (M1a, 2026-12-20)")
        out[f"{base}+wider-colors-in-patches"] = (base, {"win": WIN, "t": 0, "patch": PATCH},
            f"REFERENCE, no table test: {base} + the same wider colors in barrel-sized patches, whatever the table shows (M1a, 2026-12-20)")
        out[f"{base}+table-far-colors"] = (base, {"win": WIN, "t": T_ALL, "patch": None},
            f"REFERENCE, cannot enter (stopped at the pixel tables): {base} + wider colors far from the table, every such pixel, no patch rule: " + far.format(t=T_ALL) + " (M1a, 2026-12-20)")
    return out


def main() -> int:
    for name, (base, entry, note) in versions().items():
        spec = {**V.spec(base), "table_far": entry}
        (V.SPECS / f"{name}.json").write_text(json.dumps({"note": note, "from": FROM, "base": base, "spec": spec}, indent=1) + "\n")
        print(name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
