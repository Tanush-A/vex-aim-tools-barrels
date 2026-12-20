#!/usr/bin/env python3
"""M5a, step 1 (measuring only, no detector, no box): what the still camera does to the PAINT, and what each gentler
rule would do, on every train frame under both noise models.

    census.py [--noise old,cal] [--seeds 1,2,3] [--jobs 3] [--limit N] [--tables]

The paint is the fixed colors on the original picture (No-correction's color step). Per frame and noise model:

**Part A, the noise copy as check.py plays it** (per seed: three re-shot copies, the newest the copy a version without
the still camera reads). For the newest copy alone and for every rule of ``RULES``: pixels painted; against the newest
copy alone: paint dropped (thin = what a 3 x 3 opening of the newest copy's paint removes, else solid; on a labelled
barrel of that color or not) and paint added; against the CLEAN photo's paint: false paint (painted, not in the clean
photo's paint) and missing paint, on a barrel or not. The clean photo stands for the scene without noise.

**Part B, a long still scene as the flicker run plays it** (the photo, then ten re-shot copies in order; frames 4 to
11 are read). Paint that changes between one frame and the next (the flicker of the paint), on a barrel or not; and
the mean false and missing paint against the clean photo.

Writes results/2026-12-20_m5a_still_camera/census.md (and census_frames.json.gz, the counts per frame, kept local). Brightness 1 is left out of the pooled tables
(``flicker.is_gated``). EXPERIMENT ONLY; train frames only (``judge.load_frame`` refuses any other)."""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "2026-12-09_r2_mask"))
import gentle as G  # noqa: E402
import tavg  # noqa: E402

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg, pipeline as pl  # noqa: E402

OUT = HERE.parents[1] / "results" / "2026-12-20_m5a_still_camera"
Z0 = 2.0
NEW = "newest copy alone (no still camera)"
RULES = {
    "still camera today (median + memory)": {},
    "median only (no memory)": {"memory": "none"},
    "memory only where it touches": {"memory": "touch"},
    "today + newest copy's paint where it touches": {"newest": "touch"},
    "memory where it touches + newest where it touches": {"memory": "touch", "newest": "touch"},
    "today + newest copy's thin paint": {"newest": "thin"},
    "today + all of the newest copy's paint": {"newest": "all"},
    "vote of the three copies + memory": {"base": "vote"},
    "vote with 1 px tolerance + memory": {"base": "vote1"},
    "vote + memory where it touches": {"base": "vote", "memory": "touch"},
}
_SEEDS: tuple = (1, 2, 3)


def _init(seeds):
    global _SEEDS
    cv2.setNumThreads(1)
    _SEEDS = tuple(seeds)


def paint(z: dict, frame) -> np.ndarray:
    return G.compose({c: z[c] >= 0 for c in pl.CLASSES}, frame)


def one(job):
    stem, noise = job
    mx = G._maskx()
    f0 = jg.load_frame(stem)
    gts, _ = ct.load_gts([stem], None)
    m = pl.default_model()
    on = {c: np.zeros(f0.shape, bool) for c in pl.CLASSES}
    for g in gts[stem]:
        x0, y0, x1, y1 = (int(round(v)) for v in g.bbox)
        on[int(g.color)][max(0, y0):y1, max(0, x0):x1] = True
    on_any = np.logical_or.reduce(list(on.values()))

    def zf(f):
        return mx.margins(f, m, mx.SIGMA)
    clean = paint(zf(f0), f0)
    acc: dict = defaultdict(int)

    # ---- part A
    for s in _SEEDS:
        cp = [fk.reshot(f0, 1000 * j + s, stem, noise) for j in (2, 1)] + [fk.reshot(f0, s, stem, noise)]
        st = tavg.Still(3, "median")
        pics = [st.push(f) for f in cp]
        zc = [zf(f) for f in cp]
        zp = [zc[0], zf(pics[1]), zf(pics[2])]
        P = paint(zc[-1], cp[-1])
        thinP = {c: G.thin(P == c) for c in pl.CLASSES}

        def tally(name, S):
            for c in pl.CLASSES:
                Sc, Pc, Cc, oc = S == c, P == c, clean == c, on[c]
                acc["A", name, "paint"] += int(Sc.sum())
                d, a = Pc & ~Sc, Sc & ~Pc
                acc["A", name, "drop_thin_on"] += int((d & thinP[c] & oc).sum())
                acc["A", name, "drop_thin_off"] += int((d & thinP[c] & ~oc).sum())
                acc["A", name, "drop_solid_on"] += int((d & ~thinP[c] & oc).sum())
                acc["A", name, "drop_solid_off"] += int((d & ~thinP[c] & ~oc).sum())
                acc["A", name, "add_on"] += int((a & oc).sum())
                acc["A", name, "add_off"] += int((a & ~oc).sum())
                fa, mi = Sc & ~Cc, Cc & ~Sc
                acc["A", name, "false_on"] += int((fa & oc).sum())
                acc["A", name, "false_off"] += int((fa & ~oc).sum())
                acc["A", name, "miss_on"] += int((mi & oc).sum())
                acc["A", name, "miss_off"] += int((mi & ~oc).sum())
        tally(NEW, P)
        for name, rule in RULES.items():
            prev = None
            for t in range(3):
                prev = G.step(rule, zp[t], zc if t == 2 else None, prev, Z0, t == 2)
            S = G.compose(prev, pics[2])
            tally(name, S)
            if not rule and s == _SEEDS[0]:             # self-check: the empty rule is the still camera as the versions run it
                mem: dict = {}
                ref = [mx.segment(p, m, {"kind": "sticky", "z0": Z0}, mem) for p in pics][-1]
                assert np.array_equal(ref, S), f"{stem}: the empty rule is not maskx's sticky mask"
        acc["A", "_", "scenes"] += 1

    # ---- part B
    fr = [f0] + [fk.reshot(f0, s, stem, noise) for s in fk.SEEDS]
    st = tavg.Still(3, "median")
    pics = [st.push(f) for f in fr]
    zc = [zf(f) for f in fr]
    zp = [zc[0]] + [zf(p) for p in pics[1:]]
    seqs = {NEW: [paint(zc[t], fr[t]) for t in range(len(fr))]}
    for name, rule in RULES.items():
        prev, seq = None, []
        for t in range(len(fr)):
            full = t >= 2
            prev = G.step(rule, zp[t], zc[t - 2:t + 1] if full else None, prev, Z0, full)
            seq.append(G.compose(prev, pics[t]))
        seqs[name] = seq
    for name, seq in seqs.items():
        for t in range(fk.WARMUP, len(seq)):
            x = seq[t] != seq[t - 1]
            acc["B", name, "toggle_on"] += int((x & on_any).sum())
            acc["B", name, "toggle_off"] += int((x & ~on_any).sum())
            for c in pl.CLASSES:
                Sc, Cc, oc = seq[t] == c, clean == c, on[c]
                acc["B", name, "paint"] += int(Sc.sum())
                acc["B", name, "false_on"] += int((Sc & ~Cc & oc).sum())
                acc["B", name, "false_off"] += int((Sc & ~Cc & ~oc).sum())
                acc["B", name, "miss_on"] += int((Cc & ~Sc & oc).sum())
                acc["B", name, "miss_off"] += int((Cc & ~Sc & ~oc).sum())
    acc["B", "_", "steps"] += len(fr) - fk.WARMUP
    return stem, noise, {"|".join(k): v for k, v in acc.items()}


def run(noises, seeds, jobs, limit) -> dict:
    stems = fk.gate_stems()
    if limit:
        stems = stems[::max(1, len(stems) // limit)]
    jg.require_train(stems)
    todo = [(s, n) for n in noises for s in stems]
    per: dict = {}
    with Pool(jobs, initializer=_init, initargs=(seeds,)) as pool:
        for i, (stem, noise, acc) in enumerate(pool.imap_unordered(one, todo, chunksize=2)):
            per.setdefault(noise, {})[stem] = acc
            if (i + 1) % 50 == 0:
                print(f"  {i + 1} of {len(todo)}", flush=True)
    return {"seeds": list(seeds), "flicker_seeds": list(fk.SEEDS), "frames": len(stems), "per": per}


def pooled(per: dict, keep) -> dict:
    tot: dict = defaultdict(int)
    n = 0
    for stem, acc in per.items():
        if keep(stem):
            n += 1
            for k, v in acc.items():
                tot[tuple(k.split("|"))] += v
    tot["frames"] = n
    return tot


def tables(data: dict) -> str:
    L = ["# M5a census: what the still camera does to the paint, and what each rule would do", "",
         f"Train frames, the fixed colors on the original picture. Part A seeds {data['seeds']} (three copies each, as check.py plays a noise copy); "
         f"part B the photo and ten copies in order (frames 4 to 11 read). Brightness 1 left out. Pixels per frame (a mean over the frames and seeds), unless said.", ""]
    names = [NEW] + list(RULES)
    for noise, per in data["per"].items():
        title = {"old": "the judge's noise", "cal": "the camera-matched noise"}[noise]
        for scope, keep in (("every place", fk.is_gated), ("the home white table", lambda s: fk.is_gated(s) and cnd.info(ct.condition_of(s)).place == "home_white")):
            T = pooled(per, keep)
            nA, nB = max(1, T["A", "_", "scenes"]), max(1, T["B", "_", "steps"])
            L += [f"## {title}, {scope} ({T['frames']} frames)", "",
                  "Part A, one noise copy. Dropped and added are against the newest copy alone; false and missing against the clean photo's paint.", "",
                  "| rule | painted | dropped: thin, on a barrel | thin, off | solid, on a barrel | solid, off | added: on a barrel | off | false paint: on a barrel | off | missing paint: on a barrel | off | false + missing |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
            for nm in names:
                v = lambda k: T["A", nm, k] / nA
                err = sum(T["A", nm, k] for k in ("false_on", "false_off", "miss_on", "miss_off")) / nA
                L.append(f"| {nm} | {v('paint'):.0f} | {v('drop_thin_on'):.1f} | {v('drop_thin_off'):.1f} | {v('drop_solid_on'):.1f} | {v('drop_solid_off'):.1f} | {v('add_on'):.1f} | {v('add_off'):.1f} | "
                         f"{v('false_on'):.1f} | {v('false_off'):.1f} | {v('miss_on'):.1f} | {v('miss_off'):.1f} | {err:.1f} |")
            tog = {nm: (T["B", nm, "toggle_on"] + T["B", nm, "toggle_off"]) / nB for nm in names}
            removed = tog[NEW] - tog[list(RULES)[0]]
            L += ["", "Part B, a long still scene. Paint that changes from one frame to the next; \"given back\" = the share of the flicker the still camera removes today that the rule brings back.", "",
                  "| rule | paint that changes per frame: on a barrel | off | all | given back | false paint: on a barrel | off | missing paint: on a barrel | off |", "|---|---|---|---|---|---|---|---|---|"]
            for nm in names:
                v = lambda k: T["B", nm, k] / nB
                back = "" if nm == NEW else f"{100 * (tog[nm] - tog[list(RULES)[0]]) / removed:+.0f} %" if removed > 0 else "n/a"
                L.append(f"| {nm} | {v('toggle_on'):.1f} | {v('toggle_off'):.1f} | {tog[nm]:.1f} | {back} | {v('false_on'):.1f} | {v('false_off'):.1f} | {v('miss_on'):.1f} | {v('miss_off'):.1f} |")
            L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--noise", default="old,cal")
    ap.add_argument("--seeds", default="1,2,3")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="a smoke test on about this many frames (written to census_smoke.*)")
    ap.add_argument("--tables", action="store_true", help="only write census.md again from census.json")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    tag = "census_smoke" if a.limit else "census"
    if a.tables:
        data = json.loads(gzip.decompress((OUT / f"{tag}_frames.json.gz").read_bytes()))
    else:
        data = run(a.noise.split(","), [int(s) for s in a.seeds.split(",")], a.jobs, a.limit)
        (OUT / f"{tag}_frames.json.gz").write_bytes(gzip.compress(json.dumps(data).encode()))   # the counts per frame, 6 MB unpacked: kept local
    text = tables(data)
    (OUT / f"{tag}.md").write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
