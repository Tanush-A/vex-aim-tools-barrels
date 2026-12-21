#!/usr/bin/env python3
"""M1b: the numbers of the two rules, chosen on train PIXELS by the rule written in PREREG.md, leaving one place out.
No detector runs here and no box is looked at. Train frames only; brightness 1 is never opened.

    python fit.py            -> results/2026-12-20_m1b_warm_color/fit.json, fit.md

What is counted, per in-scope train frame (labels are used for measuring only):
- ``off``: pixels below row 50 that are off every label box (each grown as the table reader grows it): walls, jars,
  tiles, the table. A rule's NEW paint there (blue, where the fixed colors paint nothing) is its cost.
- ``target``: blue paint: the lid, upper body and lower body of every plain blue barrel, the stripe of every plain
  orange barrel, and the middle of the box of a blue barrel that is cut or held but not hidden. A rule's new paint
  there is its gain.

Rule 1 (blue follows the light), numbers (w0, h1, s1); ramp fixed at 0.05:
- a setting is ALLOWED when no training frame gets more than ``BUDGET`` px of new paint off the barrels;
- among the allowed settings the one that paints the most target pixels wins; ties go to the larger w0, then the
  larger s1, then the larger h1 (the most cautious).
Rule 2 (bluer than both sides), number delta; on from w_rel = w0 + ramp of the same fold; judged WITH the size guard:
- allowed when no training frame gets more than ``BUDGET`` px of new paint off the barrels after the guard;
- among the allowed ones the one that paints the most target pixels that the fixed colors and rule 1 leave; ties go
  to the larger delta. Stop conditions (PREREG.md): no delta is allowed; or the winner paints under 10 % of the
  target pixels rule 1 leaves in the frames where it is on.
"""
from __future__ import annotations

import itertools
import json
from dataclasses import replace

import numpy as np

import common as C
from common import ct, jg

from barrels import geometry as geo, pipeline as pl, warmcolor as wc  # noqa: E402
from barrels.io import BLUE, OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
BUDGET = 400
W0 = (0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.16)
H1 = (80, 85, 90, 95)
S1 = (25, 35, 45, 60)
DELTA = (0.5, 0.6, 0.8, 1.0, 1.2)
RAMP = wc.WarmConfig().ramp
HLO = 60                    # the hue histogram's first bin
TARGET_CODES = (20, 21, 23, 12)


def target_of(code, bi, gts):
    t = np.isin(code, TARGET_CODES)
    for i, g in enumerate(gts):
        if int(g.color) == BLUE and "occluded" not in g.flags:
            t |= (code == 50 + BLUE) & (bi == i)
    return t


def collect():
    """Per frame: the light reading, and for every (hue low end, saturation floor) the new blue pixels off the
    barrels and on target paint (cumulative histograms of the pixels the fixed colors leave "other")."""
    stems = C.train_stems()
    truth = jg.load_truth(C.train_stems(scope_only=False))
    model = pl.default_model()
    box = model.boxes[BLUE]
    cfg = wc.WarmConfig()
    rows = []
    for n, stem in enumerate(stems):
        fr = jg.load_frame(stem)
        gts = truth.gts[stem]
        code, bi, _ = C.zone_map(fr.shape, gts)
        fixed = pl.segment(fr, model)[0]
        hs = fr.hs(pl.HUE_SHIFT[BLUE])
        hue, sat = hs[..., 0].astype(np.int32), hs[..., 1].astype(np.int32)
        free = pl._fixed_keep(fr, model.cfg) & (fixed == OTHER) & (hue >= HLO) & (hue <= int(box.hi[0]))
        off, tgt = code <= C.OFF_BAND, target_of(code, bi, gts)
        cum = {}
        for name, zone in (("off", off), ("tgt", tgt)):
            sel = free & zone
            hist = np.zeros((int(box.hi[0]) - HLO + 1, 256), np.int64)
            np.add.at(hist, (hue[sel] - HLO, sat[sel]), 1)
            cum[name] = hist[::-1, ::-1].cumsum(0).cumsum(1)[::-1, ::-1]          # [h - HLO, s] = pixels with hue >= h and saturation >= s
        rows.append({"stem": stem, "place": ct.place_of(stem), "cond": ct.condition_of(stem), "w": wc.light_reading(fr.rgb, cfg),
                     "off": cum["off"], "tgt": cum["tgt"], "n_tgt": int(tgt.sum()), "n_tgt_fixed": int((tgt & (fixed == BLUE)).sum()),
                     "min_box": min(((g.bbox[2] - g.bbox[0]) * (g.bbox[3] - g.bbox[1]) for g in gts if not any(f in g.flags for f in C.PLAIN_BAD)), default=None)})
        if n % 50 == 0:
            print(n, "of", len(stems), flush=True)
    return rows


def at(r: dict, name: str, cfg: wc.WarmConfig, h0: int, s0: int) -> int:
    hlo, sfl = wc.blue_limits(r["w"], cfg, h0, s0)
    if hlo >= h0 and sfl >= s0:
        return 0
    return int(r[name][hlo - HLO, sfl])


def fit1(rows: list, h0: int, s0: int) -> dict:
    """Rule 1 on these frames: the allowed setting that paints the most target pixels (see the module docstring)."""
    best, n_allowed = None, 0
    for w0, h1, s1 in itertools.product(W0, H1, S1):
        cfg = wc.WarmConfig(light=True, w0=w0, h1=h1, s1=s1)
        worst = max(at(r, "off", cfg, h0, s0) for r in rows)
        if worst > BUDGET:
            continue
        n_allowed += 1
        gain = sum(at(r, "tgt", cfg, h0, s0) for r in rows)
        key = (gain, w0, s1, h1)
        if best is None or key > best[0]:
            best = (key, {"w0": w0, "h1": h1, "s1": s1, "gain": gain, "worst_off": worst})
    out = dict(best[1]) if best else {"w0": None}
    out["allowed"] = n_allowed
    return out


def rule2_counts(rows: list, fold_of: dict, h0: int, s0: int) -> None:
    """Adds to each frame, for every delta: the new pixels of rule 2 alone, off the barrels (raw and after the size
    guard) and on target paint that the fixed colors and rule 1 (with the numbers of the frame's training folds) leave."""
    truth = jg.load_truth(C.train_stems(scope_only=False))
    model = pl.default_model()
    w_min = min(W0) + RAMP
    for n, r in enumerate(rows):
        r["rel"] = {}
        if r["w"] < w_min:
            continue
        fr = jg.load_frame(r["stem"])
        gts = truth.gts[r["stem"]]
        code, bi, _ = C.zone_map(fr.shape, gts)
        fixed = pl.segment(fr, model)[0]
        keep = pl._fixed_keep(fr, model.cfg) & (fixed == OTHER)
        off, tgt = code <= C.OFF_BAND, target_of(code, bi, gts)
        q = wc.q_of(fr.rgb)
        _, rel_bl = wc.sandwich(q, wc.width_at_rows(CAM, fr.shape[0]))
        base = wc.WarmConfig()
        r1 = {}
        for key, p in fold_of.items():                     # rule 1's own paint under each fold's numbers (to count what it leaves)
            if p.get("w0") is None:
                continue
            c1 = wc.WarmConfig(light=True, w0=p["w0"], h1=p["h1"], s1=p["s1"])
            sig = (p["w0"], p["h1"], p["s1"])
            if sig not in r1:
                m = wc.light_blue(fr, model, r["w"], c1)
                r1[sig] = np.zeros(fr.shape, bool) if m is None else (m & (fixed == OTHER))
        for d in DELTA:
            raw = keep & (rel_bl >= d) & (q < base.q_max)
            kept = wc.fits_barrel(fixed == BLUE, raw, CAM, base)
            r["rel"][str(d)] = {"off_raw": int((raw & off).sum()), "off": int((kept & off).sum()), "tgt": int((kept & tgt).sum()),
                                "left": {"|".join(map(str, sig)): [int((kept & tgt & ~m1).sum()), int((tgt & (fixed != BLUE) & ~m1).sum())] for sig, m1 in r1.items()}}
        if n % 40 == 0:
            print("rule 2:", n, "of", len(rows), flush=True)


def fit2(rows: list, p1: dict) -> dict:
    """Rule 2 on these frames, given rule 1's numbers ``p1`` of the same fold."""
    if p1.get("w0") is None:
        return {"delta": None, "why": "rule 1 has no allowed setting"}
    w_rel = round(p1["w0"] + RAMP, 4)
    sig = f"{p1['w0']}|{p1['h1']}|{p1['s1']}"
    on = [r for r in rows if r["w"] >= w_rel and r["rel"]]
    best, table = None, {}
    for d in DELTA:
        worst = max((r["rel"][str(d)]["off"] for r in on), default=0)
        gain = sum(r["rel"][str(d)]["left"][sig][0] for r in on)
        left = sum(r["rel"][str(d)]["left"][sig][1] for r in on)
        table[str(d)] = {"worst_off": worst, "frames_over": sum(r["rel"][str(d)]["off"] > BUDGET for r in on), "gain": gain, "left": left,
                         "share": round(gain / left, 4) if left else 0.0}
        if worst <= BUDGET and (best is None or (gain, d) > best[0]):
            best = ((gain, d), d)
    out = {"w_rel": w_rel, "frames_on": len(on), "by_delta": table, "delta": best[1] if best else None}
    if best:
        out["share"] = table[str(best[1])]["share"]
    return out


def main():
    model = pl.default_model()
    h0, s0 = int(model.boxes[BLUE].lo[0]), int(model.boxes[BLUE].lo[1])
    rows = collect()
    places = sorted({r["place"] for r in rows})
    folds = {"all": fit1(rows, h0, s0)}
    for p in places:
        folds[p] = fit1([r for r in rows if r["place"] != p], h0, s0)
    rule2_counts(rows, folds, h0, s0)
    f2 = {"all": fit2(rows, folds["all"])}
    for p in places:
        f2[p] = fit2([r for r in rows if r["place"] != p], folds[p])
    # ---- the pages
    small = min(r["min_box"] for r in rows if r["min_box"])
    L = ["# M1b: the numbers of the two rules, chosen on train pixels, leaving one place out", "",
         f"Made by `experiments/2026-12-20_m1b_warm_color/fit.py`. {len(rows)} in-scope train frames at {len(places)} places; no detector ran. Fixed blue limits: hue from {h0}, saturation from {s0}.",
         f"Budget: {BUDGET} px of new paint off the barrels in any one training frame (the smallest plain barrel's label box is {small} px).", "",
         "## Rule 1, blue follows the light", "",
         f"Grid: w0 in {W0}, h1 in {H1}, s1 in {S1}; the ramp is {RAMP} wide. A setting is allowed when no training frame goes over the budget; the allowed setting that paints the most target pixels wins.", "",
         "| fitted without | w0 | h1 | s1 | allowed settings (of 112) | worst training frame, new px off the barrels | held-out place: frames the rule changes | held-out: worst frame, new px off the barrels | held-out: frames over the budget | held-out: target px painted, fixed colors -> with the rule (of all target px) |",
         "|---|---|---|---|---|---|---|---|---|---|"]

    def held(p, par):
        hr = rows if p == "all" else [r for r in rows if r["place"] == p]
        if par.get("w0") is None:
            return "- | - | - | -"
        cfg = wc.WarmConfig(light=True, w0=par["w0"], h1=par["h1"], s1=par["s1"])
        offs = [at(r, "off", cfg, h0, s0) for r in hr]
        nt, nf = sum(r["n_tgt"] for r in hr), sum(r["n_tgt_fixed"] for r in hr)
        g = sum(at(r, "tgt", cfg, h0, s0) for r in hr)
        return (f"{sum(wc.blue_limits(r['w'], cfg, h0, s0) != (h0, s0) for r in hr)} of {len(hr)} | {max(offs)} | {sum(o > BUDGET for o in offs)} | "
                f"{100 * nf / max(nt, 1):.0f} % -> {100 * (nf + g) / max(nt, 1):.0f} % ({nt})")
    for p in ["all"] + places:
        par = folds[p]
        name = "nothing (all ten places; the numbers the named versions carry)" if p == "all" else p
        L.append(f"| {name} | {par.get('w0')} | {par.get('h1')} | {par.get('s1')} | {par['allowed']} | {par.get('worst_off')} | {held(p, par)} |")
    L += ["", "For the first row the last four columns are over all frames (in-sample). For the others they are the held-out place under the numbers fitted without it.", "",
          "The frames that decide (in-sample winner): new px off the barrels, the ten largest:", "", "| frame | light reading | limits (hue from, saturation from) | new px off the barrels |", "|---|---|---|---|"]
    if folds["all"].get("w0") is not None:
        cfg = wc.WarmConfig(light=True, w0=folds["all"]["w0"], h1=folds["all"]["h1"], s1=folds["all"]["s1"])
        for r in sorted(rows, key=lambda r: -at(r, "off", cfg, h0, s0))[:10]:
            L.append(f"| {r['stem']} | {r['w']:.3f} | {wc.blue_limits(r['w'], cfg, h0, s0)} | {at(r, 'off', cfg, h0, s0)} |")
    L += ["", "## Rule 2, bluer than both sides (with the size guard)", "",
          f"Grid: delta in {DELTA}. On from w_rel = w0 + {RAMP} of the same fold. Allowed when no training frame where it is on goes over the budget after the guard.", "",
          "| fitted without | w_rel | frames where it is on | " + " | ".join(f"delta {d}: worst frame px / frames over / share of the target paint rule 1 leaves" for d in DELTA) + " | chosen delta |",
          "|---|---|---|" + "---|" * (len(DELTA) + 1)]
    for p in ["all"] + places:
        x = f2[p]
        if "by_delta" not in x:
            L.append(f"| {p} | - | - |" + " - |" * len(DELTA) + " none |")
            continue
        cells = [f"{x['by_delta'][str(d)]['worst_off']} / {x['by_delta'][str(d)]['frames_over']} / {100 * x['by_delta'][str(d)]['share']:.0f} %" for d in DELTA]
        L.append(f"| {p} | {x['w_rel']} | {x['frames_on']} | " + " | ".join(cells) + f" | {x['delta']} |")
    stop = f2["all"]["delta"] is None or f2["all"].get("share", 0) < 0.10
    L += ["", f"**Stop condition for rule 2: {'FIRED' if stop else 'not fired'}** (no allowed delta, or the winner paints under 10 % of the target paint rule 1 leaves, in-sample).", ""]
    C.OUT.mkdir(parents=True, exist_ok=True)
    (C.OUT / "fit.md").write_text("\n".join(L) + "\n")
    js = {"budget": BUDGET, "ramp": RAMP, "rule1": folds, "rule2": f2, "rule2_stop": bool(stop),
          "frames": [{k: r[k] for k in ("stem", "place", "cond", "w", "n_tgt", "n_tgt_fixed")} | {"rel": r["rel"]} for r in rows]}
    (C.OUT / "fit.json").write_text(json.dumps(js, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    main()
