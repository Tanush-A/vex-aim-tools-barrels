#!/usr/bin/env python3
"""L-f: how the asymmetric sandwich's two numbers are chosen (PREREG.md, "The numbers"). Reads ``measure.json`` only:
train frames, brightness 1 out, no detector run, nothing judged. Dave's frames are not in that file.

    python fit.py               # writes results/2026-12-12_lf_warm/fit.md and fit.json

The rule (the same for every set of places it is given):
1. the settings are S (the strong side's bar) x W (the weak side's bar) of ``measure.py``'s grid, weak side = the lower one;
2. a setting is allowed only when no version (today, C1s, N10S1) gets a candidate on a clean empty frame;
3. its score is, summed over the three versions: the missed barrels that get a candidate of their own color, minus the
   candidates on no barrel or of the wrong color;
4. the highest score wins; ties go to the larger S, then the larger W (the stricter rule).
Leave one place out: the rule is applied to the frames of the other nine places, and what its pick admits at the held-out
place is listed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tables as T  # noqa: E402

VAR = "low"
OFF = ("clean empty", "cluttered empty", "barrel frame")


def counts(frames: list, key: str) -> dict:
    out = {}
    for b in T.BASES:
        t = T.tally(frames, key, b)
        out[b] = {"gain": len(t["gain"]), "off": {k: len(t[k]) for k in OFF}, "gain_list": t["gain"], "off_list": [x for k in OFF for x in t[k]]}
    return out


def score(c: dict) -> tuple[bool, int]:
    allowed = all(c[b]["off"]["clean empty"] == 0 for b in T.BASES)
    return allowed, sum(c[b]["gain"] - sum(c[b]["off"].values()) for b in T.BASES)


def pick(frames: list, grid: dict):
    best = None
    for s in grid["strong"]:
        for w in grid["weak"]:
            ok, val = score(counts(frames, f"{s}|{w}|{VAR}"))
            if ok and (best is None or (val, s, w) > best):
                best = (val, s, w)
    return best


def main():
    D = T.load()
    frames, grid = D["frames"], D["grid"]
    L = ["# L-f: the fit of the asymmetric sandwich's two numbers (train frames, brightness 1 out; candidates, not boxes)", "",
         "Made by `experiments/2026-12-12_lf_warm/fit.py` from `measure.json`; the rule is in its docstring and in `PREREG.md`. The weak side is the lower one.", "",
         "Each cell, per version (today / C1s / N10S1): missed barrels that get a candidate ▏ candidates off a barrel on clean empty / cluttered empty / barrel frames. "
         "Then the score (barrels minus off-barrel candidates, summed over the three versions); `x` = not allowed (a candidate on a clean empty frame).", "",
         "| S \\ W | " + " | ".join(str(w) for w in grid["weak"]) + " |", "|---|" + "---|" * len(grid["weak"])]
    for s in grid["strong"]:
        cells = []
        for w in grid["weak"]:
            c = counts(frames, f"{s}|{w}|{VAR}")
            ok, val = score(c)
            cells.append("<br>".join(f"{c[b]['gain']} ▏ " + " / ".join(str(c[b]["off"][k]) for k in OFF) for b in T.BASES) + f"<br>**{val:+d}{'' if ok else ' x'}**")
        L.append(f"| {s} | " + " | ".join(cells) + " |")
    allp = pick(frames, grid)
    J = {"all_places": allp, "folds": []}
    L += ["", f"**All ten places: the rule picks S = {allp[1]}, W = {allp[2]} (score {allp[0]:+d}).**" if allp else "**No setting is allowed.**", ""]
    if allp:
        c = counts(frames, f"{allp[1]}|{allp[2]}|{VAR}")
        g = sum(c[b]["gain"] for b in T.BASES)
        f_ = sum(sum(c[b]["off"].values()) for b in T.BASES)
        J["pooled"] = {"gain": g, "off": f_, "per_base": {b: {"gain": c[b]["gain"], "off": c[b]["off"]} for b in T.BASES}}
        L += [f"At the pick, summed over the three versions: {g} missed barrels with a candidate, {f_} candidates off a barrel "
              f"(the stop condition of PREREG.md fires when the second is not smaller than the first).", "",
              "| version | missed barrels with a candidate | off a barrel: clean empty / cluttered empty / barrel frames |", "|---|---|---|"]
        for b in T.BASES:
            L.append(f"| {b} | {c[b]['gain']} | " + " / ".join(str(c[b]["off"][k]) for k in OFF) + " |")
        L += ["", "The barrels (frame, barrel number in the label, flags, light):", ""]
        byb = {(f["stem"], i): (f, f["barrels"][i]) for f in frames for i in range(len(f["barrels"]))}
        for b in T.BASES:
            L.append(f"- `{b}`: " + ("; ".join(f"{s[5:]} #{i} ({byb[(s, i)][1]['color']}, {', '.join(byb[(s, i)][1]['flags']) or 'plain'})" for s, i in c[b]["gain_list"]) or "none"))
        L += ["", "The places off a barrel:", ""]
        for b in T.BASES:
            L.append(f"- `{b}`: " + ("; ".join(f"{s[5:]} ({col} at {x}, {y}: {T.name_of(s, col, x, y, kind)})" for s, col, x, y, kind in c[b]["off_list"]) or "none"))
    places = sorted({f["place"] for f in frames})
    L += ["", "## Leave one place out", "", "| held-out place | pick without it (S, W) | score there | at the held-out place: missed barrels with a candidate (today / C1s / N10S1) | off a barrel there |", "|---|---|---|---|---|"]
    for p in places:
        rest = [f for f in frames if f["place"] != p]
        held = [f for f in frames if f["place"] == p]
        pk = pick(rest, grid)
        if pk is None:
            L.append(f"| {p} | none allowed | | | |")
            J["folds"].append({"held": p, "pick": None})
            continue
        c = counts(held, f"{pk[1]}|{pk[2]}|{VAR}")
        L.append(f"| {p} | {pk[1]}, {pk[2]} | {pk[0]:+d} | " + " / ".join(str(c[b]["gain"]) for b in T.BASES) + " | "
                 + " / ".join(str(sum(c[b]["off"].values())) for b in T.BASES) + " |")
        J["folds"].append({"held": p, "pick": [pk[1], pk[2]], "score": pk[0], "held_gain": {b: c[b]["gain"] for b in T.BASES},
                           "held_off": {b: sum(c[b]["off"].values()) for b in T.BASES}})
    same = allp is not None and all(f["pick"] == [allp[1], allp[2]] for f in J["folds"])
    L += ["", ("Every fold picks the same two numbers as all ten places: the versions judged with them are also the leave-one-place-out result."
               if same else "The folds do not all pick the same numbers: see PREREG.md, \"Leave one place out\", for how the judged run is composed.")]
    J["folds_agree"] = same
    (T.OUT / "fit.md").write_text("\n".join(L) + "\n")
    (T.OUT / "fit.json").write_text(json.dumps(J, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    main()
