#!/usr/bin/env python3
"""Use 1 of L-g, the choice (PREREG.md, Amendment 1): does a limit on the table reading, fitted on nine places, pick the
safe frames of the tenth? Reads results/2026-12-12_lg_table/danger.json only: no detector is run, no frame is opened.

    python experiments/2026-12-12_lg_table/switch.py

Writes results/2026-12-12_lg_table/switch.md and switch.json.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_lg_table"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
NEED = 3                                    # Amendment 1: the held-out total must beat "always" and "never" by this
MEASURES = {"in_wide": "max", "S": "max", "V": "max", "hue_gap": "min"}     # safe when at most / at least the limit
SWITCHES = {"N_patch": ("N", "patch"), "C_patch": ("C", "patch"), "N_wide": ("N", "wide")}

from barrels import counting as ct  # noqa: E402


def frames(rows: list[dict], fam: str, kind: str) -> list[dict]:
    out = []
    for r in rows:
        if ct.condition_of(r["stem"]) in DIM1:
            continue
        d, rd = r["det"], r["fam"][fam]["read"]
        f = lambda k, a: d[f"{fam}_{a}"][k]
        if kind == "patch":
            dfound, dbox = f("found", "patch") - f("found", "core"), f("extra", "patch") - f("extra", "core")
        else:
            dfound, dbox = f("found", "wide") - f("found", "patch"), f("extra", "wide") - f("extra", "patch")
        out.append({"stem": r["stem"], "place": ct.place_of(r["stem"]), "ok": rd["ok"], "dfound": dfound, "dbox": dbox, "gain": dfound - dbox,
                    "in_wide": rd["in_wide"], "S": None if rd["hsv"] is None else rd["hsv"][1], "V": None if rd["hsv"] is None else rd["hsv"][2],
                    "hue_gap": rd["hue_gap"]})
    return out


def is_safe(f: dict, m: str, t: float) -> bool:
    if not f["ok"] or f[m] is None:
        return False
    return f[m] <= t if MEASURES[m] == "max" else f[m] >= t


def limits(fs: list[dict], m: str) -> list[float]:
    """Every limit worth trying, from "never safe" to "always safe", in the order fewer -> more frames called safe."""
    v = sorted({f[m] for f in fs if f["ok"] and f[m] is not None})
    mids = [(a + b) / 2 for a, b in zip(v[:-1], v[1:])]
    if MEASURES[m] == "max":
        return [float("-inf")] + mids + [float("inf")]
    return [float("inf")] + mids[::-1] + [float("-inf")]


def fit(fs: list[dict], m: str) -> float:
    """The limit with the largest summed gain; ties go to the limit that calls fewer frames safe (the first in order)."""
    best, best_t = None, None
    for t in limits(fs, m):
        g = sum(f["gain"] for f in fs if is_safe(f, m, t))
        if best is None or g > best:
            best, best_t = g, t
    return best_t


def total(fs: list[dict], m: str, t: float) -> dict:
    on = [f for f in fs if is_safe(f, m, t)]
    return {"safe": len(on), "gain": sum(f["gain"] for f in on), "dfound": sum(f["dfound"] for f in on), "dbox": sum(f["dbox"] for f in on)}


def _t(t: float) -> str:
    return "never" if t in (float("-inf"),) else "always" if t == float("inf") else f"{t:.3f}"


def _lim(m: str, t: float) -> str:
    if MEASURES[m] == "max":
        return "never safe" if t == float("-inf") else "always safe" if t == float("inf") else f"at most {t:.3f}"
    return "never safe" if t == float("inf") else "always safe" if t == float("-inf") else f"at least {t:.3f}"


def main() -> int:
    rows = json.loads((OUT / "danger.json").read_text())["rows"]
    L = ["# L-g use 1: is there a table rule that picks the safe frames of a place it has not seen? (Amendment 1)", "",
         "From `danger.json` only. Gain of a frame = barrels found minus boxes off a barrel, of the 'on' side against the 'off' side.",
         "`N_patch`: N10S1's patches against fixed colors. `C_patch`: the same patches on C1 against C1. `N_wide`: the wide",
         "windows frame-wide against N10S1's patches. Held out = each place judged with the limit fitted on the other nine.",
         f"GO needs the held-out total at least {NEED} above 'always' and at least {NEED} above 'never' (0).", ""]
    res = {}
    for sw, (fam, kind) in SWITCHES.items():
        fs = frames(rows, fam, kind)
        places = sorted({f["place"] for f in fs})
        always = sum(f["gain"] for f in fs)
        L += [f"## {sw}", "", f"{len(fs)} frames. Always on: gain {always:+d} (barrels {sum(f['dfound'] for f in fs):+d}, boxes off a barrel {sum(f['dbox'] for f in fs):+d}). Never: 0.",
              f"Frames where 'on' adds a box off a barrel: {sum(f['dbox'] > 0 for f in fs)}; where it finds a barrel more: {sum(f['dfound'] > 0 for f in fs)}; where it loses one: {sum(f['dfound'] < 0 for f in fs)}.", "",
              "| measure | limit fitted on all 10 places | its gain in-sample (frames safe) | held-out total: gain (barrels, boxes; frames safe) | against always | against never | the ten held-out limits | verdict |",
              "|---|---|---|---|---|---|---|---|"]
        res[sw] = {"always": always, "measures": {}}
        best = None
        for m in MEASURES:
            t_all = fit(fs, m)
            ins = total(fs, m, t_all)
            held = {"safe": 0, "gain": 0, "dfound": 0, "dbox": 0}
            folds = {}
            for p in places:
                t = fit([f for f in fs if f["place"] != p], m)
                h = total([f for f in fs if f["place"] == p], m, t)
                folds[p] = {"limit": t, **h}
                for k in held:
                    held[k] += h[k]
            go = held["gain"] >= always + NEED and held["gain"] >= NEED
            res[sw]["measures"][m] = {"limit_all": t_all, "in_sample": ins, "held_out": held, "folds": {p: {**v, "limit": _lim(m, v["limit"])} for p, v in folds.items()}, "go": go}
            lims = sorted({_lim(m, v["limit"]) for v in folds.values()})
            L.append(f"| {m} | {_lim(m, t_all)} | {ins['gain']:+d} ({ins['safe']}) | {held['gain']:+d} ({held['dfound']:+d}, {held['dbox']:+d}; {held['safe']}) | "
                     f"{held['gain'] - always:+d} | {held['gain']:+d} | {'; '.join(lims)} | {'GO' if go else 'stop'} |")
            if best is None or held["gain"] > best[1]:
                best = (m, held["gain"], go)
        res[sw]["best"] = {"measure": best[0], "held_out_gain": best[1], "go": best[2]}
        L += ["", f"**{sw}: best measure held out `{best[0]}` ({best[1]:+d}; always {always:+d}, never 0): {'GO' if best[2] else 'STOP'}.**", "",
              "Per place, the best measure (held-out limit; frames safe / frames; gain with the switch; gain always on):", "",
              "| place | held-out limit | safe / frames | gain with the switch (barrels, boxes) | gain always on (barrels, boxes) |", "|---|---|---|---|---|"]
        byp = defaultdict(list)
        for f in fs:
            byp[f["place"]].append(f)
        for p in places:
            v = res[sw]["measures"][best[0]]["folds"][p]
            a = byp[p]
            L.append(f"| {p} | {v['limit']} | {v['safe']} / {len(a)} | {v['gain']:+d} ({v['dfound']:+d}, {v['dbox']:+d}) | "
                     f"{sum(f['gain'] for f in a):+d} ({sum(f['dfound'] for f in a):+d}, {sum(f['dbox'] for f in a):+d}) |")
        L.append("")
    (OUT / "switch.json").write_text(json.dumps(res, indent=1))
    (OUT / "switch.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
