#!/usr/bin/env python3
"""Step 1 tables (reads what ``measure.py`` kept; no detector run): where the pixels stage 12 paints sit on the fixed
distance and in noise units, by what they end as.

    python tables.py No-correction --noise cal --mode flicker --cache DIR  > results/2026-12-20_m3_stage12_noise/measure_cal_flicker/No-correction.md

The pixels are the ones still painted after the version's own rules (No-correction's clump-size rule), every run.
Columns: ``distance / limit`` (stage 12's own test is "under 1"); ``levels`` (that distance as gray levels at the
pixel's brightness); ``noise / limit`` (the noise of the distance, as a share of the limit); ``units inside`` (z_in:
how many noise units inside the limit); ``units from the color`` (z_ref: the distance from the barrel's color in
noise units); brightness (the brightest channel).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import measure as M  # noqa: E402

from barrels import counting as ct  # noqa: E402

SCENES = json.loads((ROOT / "results" / "2026-12-09_noise_calib" / "scenes.json").read_text())
NAMES = {"A": "on a barrel only stage 12 finds", "G": "on a barrel found anyway", "M": "on a missed barrel", "B": "in a stray stage 12 box",
         "C": "in a second or wrong-color stage 12 box", "R": "in a box the guard refused", "X": "nothing"}
BLACK, BATH = "home_black", "home_bathtile"
Q = (10, 50, 90)
K_IN = (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0)
K_REF = (2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 20.0)
T_RAW = (1.0, 0.9, 0.8, 0.7, 0.6, 0.5)


def load(cdir: Path):
    runs = json.loads((cdir / "_runs.json").read_text())["frames"]
    cols: dict = {}
    for i, stem in enumerate(runs):
        p = cdir / f"{stem}.npz"
        if not p.exists():
            continue
        z = np.load(p)
        n = len(z["fate"])
        for k in z.files:
            cols.setdefault(k, []).append(z[k])
        cols.setdefault("stem", []).append(np.full(n, i, np.int32))
    d = {k: np.concatenate(v) for k, v in cols.items()}
    d["z_in"] = (1.0 - d["ratio"]) / d["sdr"]
    d["z_bg"] = np.minimum(d["zbg"], 99.0) if "zbg" in d else np.full(len(d["fate"]), 99.0, np.float32)    # 99 = no background color near
    d["clear"] = np.minimum(d["z_in"], d["z_bg"])
    stems = list(runs)
    places = sorted({ct.place_of(s) for s in stems})
    d["place"] = np.array([places.index(ct.place_of(s)) for s in stems], np.int16)[d["stem"]]
    d["dim"] = np.array([SCENES[s]["scene"] == "dim" for s in stems])[d["stem"]]
    return runs, stems, places, d


def q(v) -> str:
    return " / ".join(f"{x:.2f}" for x in np.percentile(v, Q)) if len(v) else "-"


def row(label: str, d: dict, sel: np.ndarray) -> str:
    n = int(sel.sum())
    if not n:
        return f"| {label} | 0 | - | - | - | - | - | - | - |"
    return (f"| {label} | {n} | {q(d['ratio'][sel])} | {q(d['levels'][sel])} | {q(d['sdr'][sel])} | {q(d['z_in'][sel])} | {q(d['z_bg'][sel])} | "
            f"{q(d['z_ref'][sel])} | {q(d['v'][sel].astype(float))} |")


HEAD = ["| pixels | count | distance / limit | levels | noise / limit | units inside the limit | units clear of the background colors (99 = none near) | "
        "units from the color | brightness |", "|---|---:|---|---|---|---|---|---|---|"]


def auc(a: np.ndarray, b: np.ndarray, rng) -> float:
    """The chance that a pixel drawn from ``a`` reads higher than one drawn from ``b`` (0.5 = the axis tells nothing)."""
    if not len(a) or not len(b):
        return float("nan")
    x, y = rng.choice(a, 200_000), rng.choice(b, 200_000)
    return float(((x > y).sum() + 0.5 * (x == y).sum()) / len(x))


def kept_table(d: dict, groups: dict) -> list[str]:
    L = []
    for title, key, ks, test in (("units inside the limit at least k", "z_in", K_IN, lambda v, k: v >= k),
                                 ("units clear of the nearest background color at least k", "z_bg", K_IN, lambda v, k: v >= k),
                                 ("both tests passed by at least k units (the smaller of the two)", "clear", K_IN, lambda v, k: v >= k),
                                 ("units from the barrel's color at most K", "z_ref", K_REF, lambda v, k: v <= k),
                                 ("the fixed distance at most t x the limit (no noise model: a smaller fixed distance)", "ratio", T_RAW, lambda v, k: v <= k)):
        L += ["", f"Share of the pixels kept, {title}:", "", "| pixels | " + " | ".join(str(k) for k in ks) + " |", "|---|" + "---:|" * len(ks)]
        for lab, sel in groups.items():
            v = d[key][sel]
            L.append(f"| {lab} | " + " | ".join(f"{100 * float(test(v, k).mean()):.0f} %" if len(v) else "-" for k in ks) + " |")
    return L


def per_box(d: dict, sel: np.ndarray) -> dict:
    """Per stage 12 box and run (frame, run, object): the indices of its pixels."""
    key = d["stem"][sel].astype(np.int64) * 1_000_000 + d["run"][sel].astype(np.int64) * 10_000 + (d["obj"][sel].astype(np.int64) + 1)
    idx = np.flatnonzero(sel)
    order = np.argsort(key, kind="stable")
    cut = np.flatnonzero(np.diff(key[order])) + 1
    return {int(key[order][s[0]]): idx[order][s] for s in np.split(np.arange(len(order)), cut) if len(s)}


def box_table(d: dict, groups: dict, key: str = "z_in", what: str = "units inside the limit at least k") -> list[str]:
    L = ["", f"Per stage 12 box and run: the share of its paint that would be left (10th / 50th / 90th percentile over the boxes), {what}:", "",
         "| boxes | box-runs | paint, pixels | " + " | ".join(f"k = {k}" for k in K_IN[1:]) + " |", "|---|---:|---|" + "---|" * (len(K_IN) - 1)]
    for lab, sel in groups.items():
        boxes = per_box(d, sel)
        if not boxes:
            L.append(f"| {lab} | 0 | - |" + " - |" * (len(K_IN) - 1))
            continue
        size = [len(i) for i in boxes.values()]
        cells = [q([float((d[key][i] >= k).mean()) for i in boxes.values()]) for k in K_IN[1:]]
        L.append(f"| {lab} | {len(boxes)} | {q(size)} | " + " | ".join(cells) + " |")
    return L


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--mode", default="flicker")
    ap.add_argument("--cache", required=True)
    a = ap.parse_args()
    runs, stems, places, d = load(Path(a.cache) / f"{a.name}_{a.noise}_{a.mode}")
    rng = np.random.default_rng(0)
    fin = d["final"]
    fate = np.array(list(M.FATES))[d["fate"]]
    clean_run = d["run"] == 0
    L = [f"# Where stage 12's paint sits: {a.name}, noise {a.noise}, {a.mode} replay ({len(stems)} train frames, {len(next(iter(runs.values()))['runs'])} runs each)", "",
         f"Pixels stage 12 paints before any rule, all runs: {len(fin)}; still painted after the version's own rules: {int(fin.sum())}. "
         "Every table below is on the pixels still painted. Three numbers in a cell are the 10th / 50th / 90th percentile.", ""]
    kinds = [(r.get("kind"), SCENES[s]["scene"], i == 0) for s, rec in runs.items() for i, r in enumerate(rec["runs"]) if r.get("kind")]
    L += [f"Scene kind read from the picture stage 12 reads against the kind of the clean photo: the same in "
          f"{sum(1 for k, s, c in kinds if k == s)} of {len(kinds)} runs with stage 12 "
          f"(read dim on a bright photo {sum(1 for k, s, c in kinds if k == 'dim' and s == 'bright')}, read bright on a dim photo {sum(1 for k, s, c in kinds if k == 'bright' and s == 'dim')}).", ""]
    for title, runsel in (("every run", np.ones(len(fin), bool)), ("the clean photo only (run 0)", clean_run), ("the noisy runs only", ~clean_run)):
        L += [f"## By what the pixel ends as, {title}", ""] + HEAD
        for f in "AGMBCRX":
            L.append(row(NAMES[f], d, fin & runsel & (fate == f)))
        L.append("")
    L += ["## Barrels only stage 12 finds and stray stage 12 boxes, by place (every run)", ""] + HEAD
    for f in "AB":
        for pi, p in enumerate(places):
            sel = fin & (fate == f) & (d["place"] == pi)
            if sel.any():
                L.append(row(f"{NAMES[f]}, {p}", d, sel))
    L.append("")
    A, B = fin & (fate == "A"), fin & (fate == "B")
    pb, pt = places.index(BLACK) if BLACK in places else -1, places.index(BATH) if BATH in places else -1
    groups = {"barrels only stage 12 finds, black table": A & (d["place"] == pb), "barrels only stage 12 finds, other places": A & (d["place"] != pb),
              "stray stage 12 boxes, bathroom tile": B & (d["place"] == pt), "stray stage 12 boxes, other places": B & (d["place"] != pt),
              "on a barrel found anyway": fin & (fate == "G"), "nothing": fin & (fate == "X")}
    L += ["## Does an axis tell the black-table barrels from the bathroom specks?", "",
          "The chance that a pixel of a black-table barrel only stage 12 finds reads better than a pixel of a stray box at the bathroom tile "
          "(0.5 = the axis tells nothing, 1 = it tells them apart every time):", "",
          "| axis | black-table barrels against bathroom strays | all barrels only stage 12 finds against all its stray boxes |", "|---|---:|---:|"]
    a1, b1 = groups["barrels only stage 12 finds, black table"], groups["stray stage 12 boxes, bathroom tile"]
    for lab, key, sign in (("the fixed distance (smaller is better)", "ratio", -1), ("units inside the limit (larger is better)", "z_in", 1),
                           ("units clear of the nearest background color (larger)", "z_bg", 1), ("the smaller of those two (larger)", "clear", 1),
                           ("units from the barrel's color (smaller is better)", "z_ref", -1), ("brightness (larger)", "v", 1),
                           ("noise / limit (smaller)", "sdr", -1)):
        v = sign * d[key].astype(np.float64)
        L.append(f"| {lab} | {auc(v[a1], v[b1], rng):.2f} | {auc(v[A], v[B], rng):.2f} |")
    L += kept_table(d, groups)
    s12g = {k: v for k, v in groups.items() if "stage 12" in k}
    L += box_table(d, s12g)
    L += box_table(d, s12g, "clear", "both tests passed by at least k units")
    # d and the limit per place
    L += ["", "## The distance between the two references (d), per place: runs with stage 12", "", "| place | runs | d: 10 / 50 / 90 % | runs with one reference only |", "|---|---:|---|---:|"]
    for p in places:
        ds = [r["d"] for s, rec in runs.items() if ct.place_of(s) == p for r in rec["runs"] if r.get("d")]
        one = sum(1 for s, rec in runs.items() if ct.place_of(s) == p for r in rec["runs"] if r.get("d") and len(r.get("refs") or []) == 1)
        L.append(f"| {p} | {len(ds)} | {q(ds)} | {one} |")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
