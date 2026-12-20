#!/usr/bin/env python3
"""M5, second half (diagnosis only, one frame, no detector changed): the blue boxes With-correction draws on the
cluttered empty glass frame under the camera-matched noise. What does stage 12 learn from there, and what does the
still camera change?

    python glass.py [--stem window_glass_occlx_16] [--seeds 0 4] [--noise cal]

Seed 0 is the clean photo; any other seed is the judge's noise copy of that seed (``check.py``'s ``_one``: a fresh still
scene of three re-shots for a version with the still camera, the newest re-shot alone for one without). For each
variant it prints: the boxes stage 12 starts from, with the step that drew each (these are what it learns its colors
from) and how many pixels of each color each one gives to the reference; d and the limit; how many pixels stage 12
paints; the boxes it adds and the ones its guard refuses; the final boxes.

Variants of With-correction (N2): as it is; without the still camera (no median, no sticky pixels: the newest copy
alone); with the median only; with the sticky pixels only; then N10S1_Cs, N10S1 and No-correction by name.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import flicker as fk, judge as jg, stage12 as s12  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

NAME = {ORANGE: "orange", BLUE: "blue"}


def variants() -> dict[str, dict]:
    n2 = V.spec("With-correction")
    drop = lambda *ks: {k: v for k, v in n2.items() if k not in ks}     # noqa: E731
    out = {"With-correction": n2, "With-correction, no still camera (newest copy alone)": drop("avg", "x_mask"),
           "With-correction, median of 3 only": drop("x_mask"), "With-correction, sticky pixels only": drop("avg")}
    for n in ("N10S1_Cs", "N10S1", "No-correction"):
        if n in V.load():
            out[n] = V.spec(n)
    return out


def run(spec: dict, f0, stem: str, seed: int, noise: str):
    sp = {**spec, "s12_noise": {}}
    d = V.make(sp)
    N = V._arms()._noise12()
    k = getattr(d, "k", 1)
    feed = [f0] if seed == 0 else [fk.reshot(f0, 1000 * j + seed, stem, noise) for j in range(k - 1, 0, -1)] + [fk.reshot(f0, seed, stem, noise)]
    N.RECORD = rec = []
    boxes = list(d.still(feed)) if getattr(d, "still", None) else list(d(feed[-1]))
    N.RECORD = None
    return boxes, (rec[-1] if rec else None)


def show(name: str, boxes, rec) -> None:
    fmt = lambda b: f"{NAME[b.color]} {b.source} {tuple(int(v) for v in b.bbox)}"     # noqa: E731
    print(f"  {name}")
    if rec is None:
        print(f"    stage 12 did not run. final boxes: {[fmt(b) for b in boxes]}")
        return
    base, res, cfg, frame = rec["base"], rec["res"], rec["cfg"], rec["frame"]
    v = np.asarray(frame.rgb).max(-1)
    good = (v >= cfg.v_min) & (v < cfg.clip)
    print(f"    stage 12 starts from {len(base.boxes)} box(es):")
    for b in base.boxes:
        x0, y0, x1, y1 = (int(t) for t in b.bbox)
        sub, g = base.painted[max(0, y0):y1, max(0, x0):x1], good[max(0, y0):y1, max(0, x0):x1]
        print(f"      {fmt(b)}: gives {int(((sub == ORANGE) & g).sum())} orange and {int(((sub == BLUE) & g).sum())} blue pixels to the references")
    info = res.info
    refs = info.get("_refs") or {}
    print(f"    references: {[NAME[c] for c in refs]} (a color needs {cfg.min_ref_px} pixels); d {info.get('d')}; limit {round(cfg.match * info['_d'], 3) if info.get('_d') else None}; "
          f"background colors {info.get('n_bg')}; share of the frame painted per color {info.get('flood')}; pixels painted {info.get('painted')}")
    for c, r in refs.items():
        print(f"      {NAME[c]} reference (log R/G, log B/G, half log brightness): {np.round(r, 3).tolist()}")
    print(f"    stage 12 adds: {[fmt(b) for b in res.added]}; its guard refuses: {[(tuple(int(t) for t in bb), why) for bb, why in info.get('refused', [])]}")
    print(f"    final boxes: {[fmt(b) for b in boxes]}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stem", default="window_glass_occlx_16")
    ap.add_argument("--seeds", nargs="*", type=int, default=[0, 4])
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--only", nargs="*", default=None)
    a = ap.parse_args()
    stem = a.stem if a.stem.startswith("4A8B_") else "4A8B_" + a.stem
    f0 = jg.load_frame(stem)
    for seed in a.seeds:
        print(f"{stem}, {'the clean photo' if seed == 0 else f'noise copy {seed} ({a.noise})'}")
        for name, spec in variants().items():
            if a.only and not any(o in name for o in a.only):
                continue
            show(name, *run(spec, f0, stem, seed, a.noise))
    return 0


if __name__ == "__main__":
    sys.exit(main())
