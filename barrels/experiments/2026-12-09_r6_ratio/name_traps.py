"""Name the logged traps among the off-barrel stage 11 candidates (written after LOOKING at the crop sheets of
``measure13.py crops``, by object position; no angle column is read here). Writes traps.json.

Objects (all logged in docs/EXPERIMENTS.md or the weak-stripe ENTRY): the red-and-white package (campus), the red jar
with the teal label and gold lid (bathroom floor and glass table; its label and its lid band), the red cube toy and the
Vaseline tin (bathroom), the blue tins on glass (the one with a barcode, the flat one), the blue tube (glass), the
cream tin with the blue lid (ABP white board, pale wood), the red pill blister packs (gray board, pale wood), the
cardboard edge at the logged box on the wood desk (``lampwarm3_wood_occl_01``)."""
import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def name(r):
    s, p, c, k = r["stem"][5:], r["place"], r["color"], r["cand"]
    x0, y0, x1, y1 = [int(v) for v in r["box"].split()]
    if s == "campus_light_neg_04" or (s == "campus_light_neg_05" and k == "1"):
        return "red-and-white package"
    if p == "home_bathtile":
        if 505 <= x0 <= 540 and 99 <= y0 <= 114:
            return "red jar (teal label, gold lid)"
        if 215 <= x0 <= 225 and c == "blue":
            return "red cube toy"
        if 298 <= x0 < 340 and 88 <= y0 < 98 and c == "blue":
            return "Vaseline tin"
        return None
    if p == "home_glass":
        if 550 <= x0 < 560 or x0 >= 598:
            return "red jar (teal label, gold lid)"
        if 388 <= x0 < 405:
            return "flat blue tin"
        if 70 <= x0 < 90:
            return "blue tin (barcode)"
        if s == "window_glass_occlx_16" and k == "1":
            return "blue tube"
        return None
    if s == "window_abpwhite_occlx_15" or (s == "overheaddim_palewood_neg_02" and k == "0"):
        return "cream tin, blue lid"
    if (s == "both_abpgray_neg_02" and k in ("0", "1")) or (s == "overheaddim_palewood_neg_02" and k == "2"):
        return "pill blister pack"
    if s == "lampwarm3_wood_occl_01" and k == "1":
        return "cardboard edge (logged box)"
    return None


def main():
    out = []
    for r in csv.DictReader(open(HERE / "candidates.csv")):
        if r["kind"] == "on":
            continue
        n = name(r)
        if n:
            out.append({"stem": r["stem"], "cand": int(r["cand"]), "object": n, "color": r["color"], "strength": float(r["strength"])})
    (HERE / "traps.json").write_text(json.dumps(out, indent=1))
    print(len(out), Counter(o["object"] for o in out))


if __name__ == "__main__":
    main()
