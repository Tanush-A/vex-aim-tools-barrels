#!/usr/bin/env python3
"""The pass rule on the clean frames and the six photo-noise seeds, LEAVE ONE PLACE OUT (PREREG.md, step 2): the seed
loop of ``experiments/versions/check.py`` with the candidate's g_min fitted without the frame's own place.

    python lopo_seeds.py today [--jobs 3]

Writes results/2026-12-09_r6_glare/lopo_<base>/ (judge pages of the clean run, rows.json, summary.md).
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import check as CK  # noqa: E402
import fit as FT  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r6_glare"
_D: dict = {}


def _init(base, gmins):
    global _D
    _D = {"base": V.make(base), "cand": {p: V.make(FT.spec_with(base, g)) for p, g in gmins.items()}}


def _one(stem):
    f0 = jg.load_frame(stem)
    place = ct.place_of(stem)
    out = {}
    for s in (0,) + CK.SEEDS:
        f = f0 if s == 0 else CK.M.noisy(f0, s, stem)
        out[(s, "base")] = list(_D["base"](f))
        out[(s, "cand")] = list(_D["cand"][place](f))
    return stem, out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    places = sorted({ct.place_of(s) for s in stems})
    gmins = {p: FT.gmin_for([s for s in stems if ct.place_of(s) != p]) for p in places}
    print("g_min per held-out place:", gmins, flush=True)
    runs: dict = {}
    with Pool(a.jobs, initializer=_init, initargs=(a.base, gmins)) as pool:
        for stem, out in pool.imap_unordered(_one, stems, chunksize=2):
            for k, preds in out.items():
                r = runs.setdefault(k, jg.Run(f"{a.base}{' + glare route (LOPO)' if k[1] == 'cand' else ''}{f' seed {k[0]}' if k[0] else ''}"))
                r.boxes[stem] = preds
                r.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
    od = OUT / f"lopo_{a.base}"
    od.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in (0,) + CK.SEEDS:
        j = jg.compare(runs[(s, "base")], runs[(s, "cand")], frames, truth)
        if s == 0:
            jg.write(j, od / "judge_clean")
        rows.append({"seed": s} | CK.row(j))
    (od / "rows.json").write_text(json.dumps({"gmins": gmins, "rows": rows}, indent=1))
    L = [f"# {a.base} + the glare route, leave one place out", "", f"g_min per held-out place: {gmins}", "",
         "| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        tag = "clean" if r["seed"] == 0 else f"noise seed {r['seed']}"
        L.append(f"| {tag} | {r['verdict']} | {r['base_found']} -> {r['found']} | {r['d_found']:+.2f} | {r['gained']} / {r['lost']} | "
                 f"{r['base_extra']} -> {r['extra']} | {r['clean_empty']} | {r['base_cluttered_empty']} -> {r['cluttered_empty']} |")
    d = [r["d_found"] for r in rows[1:]]
    L += ["", f"Noise seeds: change {min(d):+.2f} to {max(d):+.2f}, mean {np.mean(d):+.2f}.", "", "| place | base | cand |", "|---|---|---|"]
    L += [f"| {p} | {b} | {c} |" for p, (b, c) in rows[0]["places"].items()]
    L += ["", f"Reason (clean): {rows[0]['reason']}"]
    text = "\n".join(L)
    (od / "summary.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
