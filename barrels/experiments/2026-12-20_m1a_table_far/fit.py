#!/usr/bin/env python3
"""M1a: the one fitted number (the distance T at which a pixel counts as far from the table), chosen from the
measuring step's histograms, leaving one place out; and the two pixel-level stop conditions. Measuring only.

    python fit.py            # writes results/2026-12-20_m1a_table_far/fit.md and fit.json

**The criterion (mechanical).** Window ``w35``, distance ``hs``, grid T in (2, 4, 6, 8, 12). T can only do one thing:
take the table itself out of the wider window. So it is read where the window paints the table: every (family,
place, class) with at least 1,000 added pixels per frame in the band. There J(T) = the share of the right pixels (on
labelled barrels) at distance >= T minus the share of the mid-zone pixels (the table farther away) at distance >= T.
The score of T is the mean of J over those pairs; the T with the highest score wins, the smaller on a tie. Leaving a
place out = dropping its pairs.

Also written: per place, how well each distance tells right pixels from everything else (pooled inside the place
only, so one big table does not speak for the others); the stop conditions at the fitted T; the missed barrels of the
warm-lamp sets one by one.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import tables as TB

OUT = TB.OUT
WIN, KEY, GRID = "w35", "hs", (2, 4, 6, 8, 12)
BAND_MIN = 1000.0           # added pixels per frame in the band: the window paints the table itself
KEEP_MIN = 0.5              # stop 1: the rule keeps under half of the missed barrels' wanted pixels
ELSE_MAX = 0.5              # stop 2: at any place over half of everything else (mid + far) survives ...
ELSE_PX = 1000.0            # ... and that is at least this many pixels per frame (a place with nothing to drop does not count)


def pairs(frames, E) -> dict:
    """(family, place, class) -> pooled histograms, for the pairs where the window paints the table."""
    out = {}
    for p, fs in TB.by(frames, lambda r: r["place"]).items():
        for fam in TB.FAMS:
            for color in ("orange", "blue"):
                P = TB.pool(fs, fam, WIN, color, KEY, E)
                if P["band"].n / len(fs) >= BAND_MIN and P["right"].n and P["mid"].n:
                    out[(fam, p, color)] = P
    return out


def score(P: dict, drop: str | None = None) -> dict:
    use = [v for (fam, p, c), v in P.items() if p != drop]
    return {t: sum(v["right"].share(t) - v["mid"].share(t) for v in use) / len(use) for t in GRID} if use else {}


def pick(sc: dict) -> int | None:
    return None if not sc else max(sorted(sc), key=lambda t: (round(sc[t], 6), -t))


def main() -> int:
    d = TB.load()
    frames, E = d["frames"], d["edges"]
    places = sorted({r["place"] for r in frames})
    P = pairs(frames, E)
    L = ["# M1a: the fitted distance T, leaving one place out; the stop conditions (measured; nothing judged)", "",
         f"Made by `experiments/2026-12-20_m1a_table_far/fit.py` from `measure.json.gz`. Window `{WIN}`, distance `{KEY}`, grid {GRID}.", "",
         "## 1. Where the window paints the table itself, and J(T) = right pixels kept minus mid-zone pixels kept", "",
         "| family | place | class | band px per frame | " + " | ".join(f"J({t})" for t in GRID) + " |", "|---|---|---|---|" + "---|" * len(GRID)]
    for (fam, p, c), v in sorted(P.items()):
        n = len([r for r in frames if r["place"] == p])
        L.append(f"| {fam} | {p} | {c} | {TB.num(v['band'].n / n)} | " + " | ".join(f"{v['right'].share(t) - v['mid'].share(t):+.2f}" for t in GRID) + " |")
    sc = score(P)
    t_all = pick(sc)
    L += ["", "## 2. The score of each T and the pick, all places and leaving one out", "", "| left out | pairs | " + " | ".join(f"T = {t}" for t in GRID) + " | pick |", "|---|---|" + "---|" * (len(GRID) + 1)]
    L.append(f"| none | {len(P)} | " + " | ".join(f"{sc[t]:+.3f}" for t in GRID) + f" | **{t_all}** |")
    folds = {}
    for p in places:
        s = score(P, p)
        folds[p] = pick(s)
        L.append(f"| {p} | {sum(1 for k in P if k[1] != p)} | " + " | ".join(f"{s[t]:+.3f}" for t in GRID) + f" | **{folds[p]}** |")
    same = len(set(folds.values())) == 1 and set(folds.values()) == {t_all}
    L += ["", f"Every fold picks the same T as all places together: **{same}**." + ("" if same else " The folds differ: the judged run uses each place's own held-out T."), ""]

    # ------------------------------------------------ by place: does any distance separate?
    L += ["## 3. By place: the chance that a right pixel is farther from the table than a pixel of everything else (mid + far)", "",
          "Pooled inside the place only. 0.5 = a coin; under 0.5 = everything else is the farther one. `-` = too few pixels (under 200 of either kind).", "",
          "| family | place | class | right px per frame | everything else px per frame | hs | ab | med_ab | med_abz |", "|---|---|---|---|---|---|---|---|---|"]
    for fam in TB.FAMS:
        for p, fs in sorted(TB.by(frames, lambda r: r["place"]).items()):
            for color in ("orange", "blue"):
                cells, nr, no = [], 0, 0
                for key in TB.GRID:
                    Q = TB.pool(fs, fam, WIN, color, key, E)
                    oth = TB.H(E[key])
                    oth.h = [a + b for a, b in zip(Q["mid"].h, Q["far"].h)]
                    oth.n = Q["mid"].n + Q["far"].n
                    nr, no = Q["right"].n, oth.n
                    a = TB.auc(Q["right"], oth) if nr >= 200 and no >= 200 else None
                    cells.append("-" if a is None else f"{a:.2f}")
                L.append(f"| {fam} | {p} | {color} | {TB.num(nr / len(fs))} | {TB.num(no / len(fs))} | " + " | ".join(cells) + " |")
    L.append("")

    # ------------------------------------------------ the stop conditions, each place at its held-out T
    L += ["## 4. The two pixel-level stop conditions, each place at its own held-out T", "",
          f"Stop 1: the rule keeps under {TB.pct(KEEP_MIN)} of the wanted pixels on the barrels the base misses (pooled over the in-scope frames, per family). "
          f"Stop 2: at some place over {TB.pct(ELSE_MAX)} of everything else (mid + far) survives, and that is at least {ELSE_PX:.0f} pixels per frame.", ""]
    res = {"grid": GRID, "win": WIN, "key": KEY, "t_all": t_all, "folds": folds, "same": same, "stop1": {}, "stop2": {}}
    L += ["| family | missed barrels' wanted pixels | kept at the held-out T | stop 1 |", "|---|---|---|---|"]
    for fam in TB.FAMS:
        n = k = 0
        for p, fs in TB.by(frames, lambda r: r["place"]).items():
            for color in ("orange", "blue"):
                Q = TB.pool(fs, fam, WIN, color, KEY, E)
                n += Q["missed"].n
                k += Q["missed"].ge(folds[p])
        hit = bool(n and k / n < KEEP_MIN)
        res["stop1"][fam] = {"px": n, "kept": k, "hit": hit}
        L.append(f"| {fam} | {n:,} | {TB.pct(k / n if n else None)} | {'HIT' if hit else 'no'} |")
    L += ["", "For information, the same barrel by barrel (each missed barrel once per frame; a barrel counts when the window adds at least 50 wanted pixels to it):", "",
          "| family | missed barrels | with at least 50 added pixels | of them at least half kept | of them none kept (under 5 %) |", "|---|---|---|---|---|"]
    for fam in TB.FAMS:
        tot = big = half = none = 0
        for r in frames:
            F = r["fam"][fam]
            for b in F["barrels"]:
                if b["state"] == "found":
                    continue
                tot += 1
                h = TB.H(E[KEY])
                h.add(b["win"][WIN], KEY, F["ok"])
                if h.n < 50:
                    continue
                big += 1
                s = h.share(folds[r["place"]])
                half += s >= 0.5
                none += s < 0.05
        res["stop1"][fam].update(barrels=tot, with_px=big, half_kept=int(half), none_kept=int(none))
        L.append(f"| {fam} | {tot} | {big} | {half} | {none} |")
    L += ["", "| family | place | T | class | everything else, px per frame | survives | px per frame left | stop 2 |", "|---|---|---|---|---|---|---|---|"]
    for fam in TB.FAMS:
        res["stop2"][fam] = []
        for p, fs in sorted(TB.by(frames, lambda r: r["place"]).items()):
            for color in ("orange", "blue"):
                Q = TB.pool(fs, fam, WIN, color, KEY, E)
                n = Q["mid"].n + Q["far"].n
                k = Q["mid"].ge(folds[p]) + Q["far"].ge(folds[p])
                hit = bool(n and k / n > ELSE_MAX and k / len(fs) >= ELSE_PX)
                if hit:
                    res["stop2"][fam].append([p, color])
                L.append(f"| {fam} | {p} | {folds[p]} | {color} | {TB.num(n / len(fs))} | {TB.pct(k / n if n else None)} | {TB.num(k / len(fs))} | {'HIT' if hit else 'no'} |")
    L.append("")
    for fam in TB.FAMS:
        L.append(f"Family {fam}: stop 1 {'HIT' if res['stop1'][fam]['hit'] else 'not hit'}; stop 2 hit at {len({p for p, _ in res['stop2'][fam]})} of {len(places)} places "
                 f"({', '.join(sorted({p for p, _ in res['stop2'][fam]})) or 'none'}).")
    L.append("")

    # ------------------------------------------------ the warm sets' missed barrels, one by one
    L += ["## 5. The barrels the bases miss in the five warm-lamp sets, one by one", "",
          "Parts' pixels in their own colors: painted by the fixed colors; added by `w35`; of the added, far from the table at the held-out T.", "",
          "| family | frame | barrel | flags | part px | fixed | + w35 | of it far | reader |", "|---|---|---|---|---|---|---|---|---|"]
    for fam in TB.FAMS:
        for r in frames:
            if r["cond"] not in TB.WARM:
                continue
            F = r["fam"][fam]
            for b in F["barrels"]:
                if b["state"] == "found":
                    continue
                px = sum(q["n"] for q in b["parts"].values())
                fx = sum(q["fixed"] for q in b["parts"].values())
                h = TB.H(E[KEY])
                h.add(b["win"][WIN], KEY, F["ok"])
                L.append(f"| {fam} | {r['stem']} | {b['color']} #{b['i']} ({b['state']}) | {', '.join(b['flags']) or 'plain'} | {px} | {TB.pct(fx / px if px else None)} | "
                         f"{TB.pct(h.n / px if px else None)} | {TB.pct(h.share(folds[r['place']]))} | {'ok' if F['ok'] else 'no answer'}, {F['closeups']} close-ups masked |")
    (OUT / "fit.md").write_text("\n".join(L) + "\n")
    (OUT / "fit.json").write_text(json.dumps(res, indent=1))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
