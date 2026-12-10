#!/usr/bin/env python3
"""Writes the version specs of R5 into experiments/versions/specs (one json per version). Run once; re-run after
editing. ``python mkspecs.py`` prints the names. The plan for each group is in PREREG.md."""
from __future__ import annotations

import json
from pathlib import Path

SPECS = Path(__file__).resolve().parents[1] / "versions" / "specs"
FROM = "2026-12-09_r5_addonly"
R1 = json.loads((SPECS / "R1.json").read_text())["spec"]
TODAY: dict = {}
C10 = {"win": {"o_hi": 20, "b_lo": 95, "b_s": 60}, "mode": "nodown", "link": 10, "fill": 0.4}     # 2026-12-04_color, unchanged


def corr_set(base: dict, mode: str) -> dict:
    """The keys that turn a base spec into 'the same, color step on the corrected picture' (mode K or W)."""
    st = base.get("stack") or [None, False, False]
    return {"stack": [mode, st[1], st[2]]}


def add(base: dict, *passes: dict) -> dict:
    return {**base, "addonly": {"passes": list(passes)}}


OUT: dict[str, tuple[str, dict]] = {}
for bn, base in (("today", TODAY), ("R1", R1)):
    K, W = corr_set(base, "K"), corr_set(base, "W")
    P = {"sized": C10}
    # part 1: correction replacing the colors (references) and add-only
    OUT[f"{bn}K"] = (f"REFERENCE: {bn} with the corrected picture REPLACING the picture for the color step (mode K)", {**base, **K})
    OUT[f"{bn}W"] = (f"REFERENCE: {bn} on the corrected picture, color step, stage 11 and stage 12 (mode W)", {**base, **W})
    OUT[f"{bn}A"] = (f"{bn} + add-only correction: {bn}'s boxes kept; {bn} with the corrected color step (mode K) only adds boxes on no kept box",
                     add(base, {"tag": "corr", "set": K}))
    OUT[f"{bn}AW"] = (f"{bn} + add-only correction, mode W (the added pass reads the corrected picture everywhere)",
                      add(base, {"tag": "corr", "set": W}))
    # part 4: the same boxes as XA, stage 11's photo-only work computed once for both passes (a speed note)
    OUT[f"{bn}As"] = (f"{bn}A with stage 11's photo-only work (the contrast response) shared between the two passes: the same boxes, less time",
                      {**base, "addonly": {"passes": [{"tag": "corr", "set": K}], "share": True}})
    # part 1b: the control (a second look with no correction) and the two halves of the correction alone
    OUT[f"{bn}A0"] = (f"CONTROL: {bn} + add-only pass of {bn} itself on the same picture shot again with camera-like noise. No correction",
                      add(base, {"tag": "shot2", "picture": "second_shot"}))
    OUT[f"{bn}Aex"] = (f"{bn} + add-only pass of {bn} on the picture with the exposure gain only (first half of the correction; whole pass, as mode W)",
                       add(base, {"tag": "exposure", "picture": "exposure"}))
    OUT[f"{bn}Agw"] = (f"{bn} + add-only pass of {bn} on the picture with half of a gray-world white balance only (second half of the correction; whole pass, as mode W)",
                       add(base, {"tag": "halfgray", "picture": "halfgray"}))
    # part 3: the wider color windows in barrel-sized patches (C10) on top
    OUT[f"{bn}P"] = (f"REFERENCE: {bn} with the color patches (C10) in its color step, no correction", {**base, **P})
    OUT[f"{bn}KP"] = (f"REFERENCE: {bn} with correction (mode K) and the color patches both replacing the color step", {**base, **K, **P})
    OUT[f"{bn}AP_a"] = (f"{bn} + add-only pass: corrected picture (K) with the color patches. Patches only in the add pass",
                        add(base, {"tag": "corrP", "set": {**K, **P}}))
    OUT[f"{bn}AP_b"] = (f"{bn} + add-only pass 1: the color patches on the original picture; + add-only pass 2: corrected picture (K) with the patches",
                        add(base, {"tag": "P", "set": P}, {"tag": "corrP", "set": {**K, **P}}))
    OUT[f"{bn}AP_b0"] = (f"{bn} + add-only pass 1: corrected picture (K), no patches; + add-only pass 2: the color patches on the original picture",
                         add(base, {"tag": "corr", "set": K}, {"tag": "P", "set": P}))
    OUT[f"{bn}AP"] = (f"{bn} + add-only correction (mode K) + add-only color patches (C10) on the original picture: {bn}'s boxes kept, each pass only adds; "
                      f"the safest patch form of R5 (= {bn}AP_b0)", add(base, {"tag": "corr", "set": K}, {"tag": "P", "set": P}))
    OUT[f"{bn}AP_c"] = (f"{bn} with the color patches in the BASE pass (not add-only) + add-only pass: corrected picture (K) with the patches",
                        add({**base, **P}, {"tag": "corrP", "set": K}))


def main() -> None:
    for name, (note, spec) in OUT.items():
        p, text = SPECS / f"{name}.json", json.dumps({"note": note, "from": FROM, "spec": spec}, indent=1) + "\n"
        if not p.exists() or p.read_text() != text:          # an unchanged file is not rewritten (other runs may be reading it)
            p.write_text(text)
    print(" ".join(OUT))


if __name__ == "__main__":
    main()
