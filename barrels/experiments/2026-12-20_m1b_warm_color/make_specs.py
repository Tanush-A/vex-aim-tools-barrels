#!/usr/bin/env python3
"""M1b: write the spec files of the versions PREREG.md names (a base's own spec plus the key ``warm``), with the
numbers ``fit.py`` chose on all ten places (results/2026-12-20_m1b_warm_color/fit.json).

    python make_specs.py      -> experiments/versions/specs/<base>+<what it adds>.json
"""
from __future__ import annotations

import json

import common as C
from common import V

BASES = {"No-correction": "C2", "With-correction": "N2"}


def variants(fit: dict) -> dict:
    r1 = fit["rule1"]["all"]
    light = {"light": True, "w0": r1["w0"], "h1": r1["h1"], "s1": r1["s1"]}
    r2 = fit["rule2"]["all"]
    rel = {"relative": True, "w_rel": r2["w_rel"], "delta": r2["delta"]}
    wood = fit["rule2"]["home_wooddesk"]
    r1w = fit["rule1"]["home_wooddesk"]
    return {
        "light-following-blue": (light, "blue follows the light (under lamp light the blue hue range and saturation floor go down), in barrel-sized patches, as an add-only pass after the version's answer"),
        "light-following-blue-no-size-guard": ({**light, "patch": False}, "blue follows the light, without the size guard, as an add-only pass"),
        "light-following-blue-in-color-step": ({**light, "where": "color"}, "blue follows the light, in barrel-sized patches, painted in the color step (not add-only)"),
        "light-following-blue+bluer-than-sides": ({**light, **rel}, "blue follows the light, and under full lamp light a pixel bluer than both sides is blue; in barrel-sized patches, as an add-only pass"),
        "light-following-blue+bluer-than-sides-fit-without-wooddesk": (
            {"light": True, "w0": r1w["w0"], "h1": r1w["h1"], "s1": r1w["s1"], "relative": True, "w_rel": wood["w_rel"], "delta": wood["delta"]},
            "HELD-OUT HELPER: the same with the numbers fitted without the wood desk; only its wood-desk frames are used"),
    }


def main():
    fit = json.loads((C.OUT / "fit.json").read_text())
    for base, code in BASES.items():
        spec = V.load()[code]["spec"]
        for name, (warm, note) in variants(fit).items():
            out = {"note": f"{base} + {note} (M1b, 2026-12-20)", "from": "2026-12-20_m1b_warm_color", "spec": {**spec, "warm": warm}}
            p = V.SPECS / f"{base}+{name}.json"
            p.write_text(json.dumps(out, indent=1) + "\n")
            print(p.name, warm)


if __name__ == "__main__":
    main()
