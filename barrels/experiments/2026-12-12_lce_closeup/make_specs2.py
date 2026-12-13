"""Part 2 (L-c): the versions with the one-sided stripe (``contrast.x_oneside_cut``). Called by ``make_specs.py --part2``."""
from __future__ import annotations

ONE = {"x_oneside_cut": True}
NOTE = "the one-sided stripe on the rows where the frame cuts the lower body (contrast_oneside, 2026-12-13)"


def with_one(sp: dict) -> dict:
    return {**sp, "contrast": {**sp.get("contrast", {}), **ONE}}


def part2(spec, put, extra: tuple = ()) -> None:
    put("C1s_O", f"L-c: C1s + {NOTE}", with_one(spec("C1s")))
    put("N10S1_O", f"L-c: N10S1 + {NOTE}", with_one(spec("N10S1")))
    put("C1s_YTO", f"L-c: C1s + close-up yield + two-color close-up + {NOTE}", with_one(spec("C1s_YT")))
    for base in extra:                                  # the finalist of L-e with the rule folded in (PREREG, Amendment 1)
        put(f"{base}_O", f"L-e + L-c: {base} + {NOTE}", with_one(spec(base)))
