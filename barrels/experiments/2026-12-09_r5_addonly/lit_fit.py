#!/usr/bin/env python3
"""Part 2: "run the add pass only in the light where it helps" as ONE fitted number, and its leave-one-place-out fit
(PREREG.md, "Part 2, the rule").

The rule: the add pass of an add-only version runs only when a number read off the picture alone is at least t
(``cast``: the size of the color cast the half gray world would remove; ``gain``: the exposure gain). t is chosen
from a fixed grid to give the most (found - stray boxes), both in the judge's units (found per placement, stray
boxes per arrangement), as the mean of the clean run and the six photo-noise seeds, on the frames it is fitted on.
Ties go to the larger t (correct less often). "never" is on the grid.

    python lit_fit.py R1 R1A cast [--jobs 4] [--write-spec R1A_lit]     # the in-sample sweep, the pick per held-out place
    python tools/judge.py --cand-fit experiments/2026-12-09_r5_addonly/lit_fit.py:fit__R1__R1A__cast \
        --base-callable experiments/2026-12-09_r5_addonly/fns.py:R1 --name R1A_lit_lopo        # the judged, held-out run

``fit__<base>__<added>__<measure>(train_stems, held_place)`` is what ``tools/judge.py --cand-fit`` calls: it picks t
on ``train_stems`` (the other places) and returns the add-only version with that t for the held-out place.
Everything is read through the disk memo of ``addonly.py`` (fill.py first), so a fit costs seconds.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-09_r5_addonly"
os.environ.setdefault("R5_MEMO", str(OUT / "_memo"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import addonly as ao  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402

NEVER = 1e9
GRID = {"cast": [1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5, NEVER],
        "gain": [1.0, 1.05, 1.1, 1.2, 1.3, 1.5, 2.0, 3.0, NEVER]}
SEEDS = tuple(range(0, 7))                       # the clean run and the judge's six photo-noise seeds
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
_TAB: dict = {}
_TRUTH: dict = {}
_D: dict = {}


def tname(t: float) -> str:
    return "never" if t >= NEVER else f"{t:g}"


# ---------------------------------------------------------------- the table: per frame and run, the light and both counts

def _init(base, added):
    _D["base"], _D["added"] = V.make(base), V.make(added)


def _one(stem):
    import metric as M
    f0 = jg.load_frame(stem)
    t = jg.load_truth([stem])
    runs = []
    for s in SEEDS:
        f = f0 if s == 0 else M.noisy(f0, s, stem)
        runs.append({"seed": s, "light": ao.light(f.bgr),
                     "base": ct.classify_frame(stem, _D["base"](f), t.gts[stem], t.clean[stem]).to_dict(),
                     "added": ct.classify_frame(stem, _D["added"](f), t.gts[stem], t.clean[stem]).to_dict()})
    return stem, runs


def table(base: str, added: str, jobs: int = 1) -> dict:
    """stem -> runs (seed, light, the base's counts, the add-only version's counts), every train frame. Kept on disk."""
    key = (base, added)
    if key in _TAB:
        return _TAB[key]
    p = OUT / f"lit_counts_{added}.json"
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if p.exists():
        tab = json.loads(p.read_text())
        if tab.get("base") == base and sorted(tab["frames"]) == stems:
            _TAB[key] = tab["frames"]
            return _TAB[key]
    if jobs > 1:
        with Pool(jobs, initializer=_init, initargs=(base, added)) as pool:
            frames = dict(pool.imap_unordered(_one, stems, chunksize=4))
    else:
        _init(base, added)
        frames = dict(_one(s) for s in stems)
    OUT.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"base": base, "added": added, "seeds": list(SEEDS), "frames": frames}, default=float))
    _TAB[key] = frames
    return frames


def truth():
    if "t" not in _TRUTH:
        _TRUTH["t"] = jg.load_truth(sorted(jg.train_frames()[cnd.ORDINARY]))
    return _TRUTH["t"]


# ---------------------------------------------------------------- the score of a threshold on a set of frames

def counts(tab: dict, stems, seed_i: int, measure: str, t: float) -> dict:
    """Per frame, the counts the rule gives on run ``seed_i``: the add-only version's where the picture's number is at
    least t, the base's elsewhere (each run decides on its own picture)."""
    return {s: ct.FrameCount.from_dict(tab[s][seed_i]["added" if tab[s][seed_i]["light"][measure] >= t else "base"]) for s in stems}


def score(tab: dict, stems: list[str], measure: str, t: float) -> dict:
    pl_ = truth().placements
    rows = []
    for i in range(len(SEEDS)):
        ty = ct.tally(counts(tab, stems, i, measure, t), stems, pl_)
        rows.append((ty.found_w, ty.extra_w, ty.clean_empty, ty.cluttered_empty_w))
    a = np.array(rows, float)
    return {"t": t, "found": float(a[:, 0].mean()), "stray": float(a[:, 1].mean()), "score": float((a[:, 0] - a[:, 1]).mean()),
            "found_clean": float(a[0, 0]), "stray_clean": float(a[0, 1]), "found_noise": float(a[1:, 0].mean()), "stray_noise": float(a[1:, 1].mean()),
            "clean_empty": int(a[:, 2].sum()), "cluttered_empty": float(a[:, 3].mean()),
            "frames_on": int(sum(1 for s in stems if tab[s][0]["light"][measure] >= t))}


def pick(tab: dict, stems: list[str], measure: str) -> tuple[float, list[dict]]:
    sweep = [score(tab, stems, measure, t) for t in GRID[measure]]
    best = max(r["score"] for r in sweep)
    t = max(r["t"] for r in sweep if r["score"] >= best - 1e-9)          # ties: the larger t (correct less often)
    return t, sweep


# ---------------------------------------------------------------- the version with a threshold; the fit for the judge

def spec_with(added: str, measure: str, t: float) -> dict:
    """The add-only spec ``added`` with ``when: {<measure>_min: t}`` on every pass that uses the correction."""
    spec = copy.deepcopy(V.spec(added))
    for p in spec["addonly"]["passes"]:
        st = (p.get("set") or {}).get("stack")
        if (st and st[0]) or p.get("picture") in ("corr", "exposure", "halfgray"):
            p["when"] = {**(p.get("when") or {}), f"{measure}_min": t}
    return spec


def make_fit(base: str, added: str, measure: str):
    def fit(train_stems, held_place):
        tab = table(base, added)
        t, _ = pick(tab, sorted(train_stems), measure)
        d = V.make(base) if t >= NEVER else V.make(spec_with(added, measure, t))
        fit.picked[held_place] = t

        def detect_frame(stem, frame):
            return d(frame)
        detect_frame.describe = f"{added} with the add pass only when {measure} >= {tname(t)} (t fitted without {held_place})"
        return detect_frame
    fit.picked = {}
    fit.describe = f"{added}, the add pass only when {measure} >= t; t fitted leave one place out"
    return fit


_FITS: dict = {}


def __getattr__(name: str):
    if name.startswith("fit__"):
        if name not in _FITS:
            _, base, added, measure = name.split("__")
            _FITS[name] = make_fit(base, added, measure)
        return _FITS[name]
    raise AttributeError(name)


# ---------------------------------------------------------------- the command: sweep, picks, a held-out table per run

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("added")
    ap.add_argument("measure", choices=sorted(GRID))
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--write-spec", default=None, help="register the in-sample pick as this version name")
    a = ap.parse_args()
    tab = table(a.base, a.added, a.jobs)
    stems = sorted(tab)
    scope = [s for s in stems if not any(d in s for d in DIM1)]
    t_in, sweep = pick(tab, stems, a.measure)
    L = [f"# The rule for {a.added}: the add pass only when {a.measure} >= t", "",
         f"Base {a.base}. Score = found - stray boxes (placements; boxes per arrangement), mean of the clean run and six noise seeds. t = {tname(NEVER)} is the base alone; "
         f"t = {GRID[a.measure][0]:g} is {a.added} as it is.", "",
         "## In-sample sweep (every train frame; the number this picks is IN-SAMPLE)", "",
         "| t | frames with the add pass (clean) | found, clean | stray, clean | found, noise mean | stray, noise mean | score | boxes on clean empty frames, 7 runs | cluttered-empty, mean |", "|---|---|---|---|---|---|---|---|---|"]
    for r in sweep:
        L.append(f"| {tname(r['t'])}{' **picked**' if r['t'] == t_in else ''} | {r['frames_on']} of {len(stems)} | {r['found_clean']:.2f} | {r['stray_clean']:.2f} | {r['found_noise']:.2f} | "
                 f"{r['stray_noise']:.2f} | {r['score']:.2f} | {r['clean_empty']} | {r['cluttered_empty']:.2f} |")
    t_sc, sweep_sc = pick(tab, scope, a.measure)
    L += ["", f"Fitted with brightness 1 left out, the pick is t = {tname(t_sc)} (scores: " + ", ".join(f"{tname(r['t'])}: {r['score']:.2f}" for r in sweep_sc) + ").", "",
          "## Leave one place out: the t picked without each place", "", "| held-out place | frames | t picked on the other places | the runner-up's score gap |", "|---|---|---|---|"]
    places = sorted({ct.place_of(s) for s in stems})
    held: dict = {}
    for p in places:
        rest = [s for s in stems if ct.place_of(s) != p]
        t_p, sw = pick(tab, rest, a.measure)
        sc = sorted((r["score"] for r in sw), reverse=True)
        held[p] = t_p
        L.append(f"| {p} | {sum(1 for s in stems if ct.place_of(s) == p)} | {tname(t_p)} | {sc[0] - sc[1]:.2f} |")
    # the held-out composition, per run: each frame scored with the t picked without its place
    pl_ = truth().placements
    L += ["", "## Held out, per run (each frame with the t picked without its place); the judged verdict is tools/judge.py's on the clean run", "",
          f"| run | {a.base}: found, stray | {a.added} (always): found, stray | the rule, held out: found, stray | the rule, in-sample t = {tname(t_in)}: found, stray |", "|---|---|---|---|---|"]
    acc = {k: [] for k in ("base", "always", "lopo", "insample")}
    for i, s_ in enumerate(SEEDS):
        cells = {}
        for k in acc:
            c = {}
            for s in stems:
                t = {"base": NEVER, "always": -1.0, "lopo": held[ct.place_of(s)], "insample": t_in}[k]
                c[s] = ct.FrameCount.from_dict(tab[s][i]["added" if tab[s][i]["light"][a.measure] >= t else "base"])
            ty = ct.tally(c, stems, pl_)
            cells[k] = (ty.found_w, ty.extra_w, ty.clean_empty)
            acc[k].append(cells[k])
        L.append(f"| {'clean' if s_ == 0 else f'noise seed {s_}'} | " + " | ".join(f"{cells[k][0]:.2f}, {cells[k][1]:.2f}" for k in acc) + " |")
    m = {k: np.array(v, float) for k, v in acc.items()}
    L.append("| **mean of the six seeds** | " + " | ".join(f"{m[k][1:, 0].mean():.2f}, {m[k][1:, 1].mean():.2f}" for k in acc) + " |")
    L += ["", "Boxes on clean empty frames over the 7 runs: " + ", ".join(f"{k} {int(m[k][:, 2].sum())}" for k in acc) + ".", ""]
    gain_always = m["always"][:, 0] - m["base"][:, 0]
    gain_lopo = m["lopo"][:, 0] - m["base"][:, 0]
    L += [f"Held out, the rule keeps {100 * gain_lopo[0] / max(gain_always[0], 1e-9):.0f} % of the add pass's found gain on the clean run "
          f"({gain_lopo[0]:+.2f} of {gain_always[0]:+.2f}) and {100 * gain_lopo[1:].mean() / max(gain_always[1:].mean(), 1e-9):.0f} % as the mean of the seeds "
          f"({gain_lopo[1:].mean():+.2f} of {gain_always[1:].mean():+.2f}); stray boxes: always {m['always'][0, 1]:.2f} clean / {m['always'][1:, 1].mean():.2f} seeds, "
          f"the rule {m['lopo'][0, 1]:.2f} / {m['lopo'][1:, 1].mean():.2f}, the base {m['base'][0, 1]:.2f} / {m['base'][1:, 1].mean():.2f}.", ""]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"lit_{a.added}_{a.measure}.md").write_text("\n".join(L) + "\n")
    (OUT / f"lit_{a.added}_{a.measure}.json").write_text(json.dumps({"base": a.base, "added": a.added, "measure": a.measure, "in_sample_t": t_in,
                                                                    "in_scope_t": t_sc, "held_out_t": held, "sweep": sweep}, indent=1, default=float))
    print("\n".join(L))
    if a.write_spec:
        if t_in >= NEVER:
            print(f"the in-sample pick is 'never': {a.write_spec} would be {a.base}; no spec written")
        else:
            note = (f"{a.added} with the add pass only when {a.measure} >= {t_in:g} (the picture's own number; t chosen IN-SAMPLE on the train frames by found - stray boxes; "
                    f"judged leave one place out in results/2026-12-09_r5_addonly)")
            (V.SPECS / f"{a.write_spec}.json").write_text(json.dumps({"note": note, "from": "2026-12-09_r5_addonly", "spec": spec_with(a.added, a.measure, t_in)}, indent=1) + "\n")
            print("written", V.SPECS / f"{a.write_spec}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
