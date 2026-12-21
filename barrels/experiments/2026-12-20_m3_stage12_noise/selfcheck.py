#!/usr/bin/env python3
"""Checks of ``noise12.py`` (no detector run, a few seconds):

1. ``feature_cov`` against a simulation: channel noise with the model's sizes and its 0.513 likeness between channels
   is drawn 200 000 times around a pixel, stage 12's features are computed on each draw, and their covariance is
   compared with the first-order formula. Dark and bright pixels, bright and dim scenes.
2. ``measure``: z_in and the limit agree with stage 12's own test (dist < match x d) on made-up pixels.

    python selfcheck.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import noise12 as N  # noqa: E402

from barrels import stage12 as s12  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

CFG = s12.Stage12Config(g_extent=True)


def simulate(px, kind, n=200_000, seed=0):
    rng = np.random.default_rng(seed)
    sig = N.channel_sigma(np.array([px]), kind)[0]
    shared = rng.standard_normal(n)
    own = rng.standard_normal((n, 3))
    noise = sig * (np.sqrt(N.RHO) * shared[:, None] + np.sqrt(1 - N.RHO) * own)
    f = N.features(np.clip(np.asarray(px, np.float64) + noise, 0, 255), CFG)      # the camera clips at 0 and 255
    return np.cov(f.T)


def main() -> int:
    worst = 0.0
    print("pixel (R, G, B)      scene   feature sd, formula            feature sd, simulated          largest covariance gap (share of the largest variance)")
    for px in ((30, 22, 18), (45, 30, 25), (60, 60, 70), (120, 60, 30), (40, 60, 120), (200, 110, 60), (230, 230, 230)):
        for kind in ("bright", "dim"):
            S = N.feature_cov(np.array([px]), N.channel_sigma(np.array([px]), kind), CFG)[0]
            M = simulate(px, kind)
            gap = float(np.abs(S - M).max() / np.diag(M).max())
            worst = max(worst, gap) if min(px) >= 40 or kind == "bright" else worst
            print(f"{str(px):20s} {kind:6s}  {np.round(np.sqrt(np.diag(S)), 4)}  {np.round(np.sqrt(np.diag(M)), 4)}  {gap:.3f}")
    print(f"largest gap on pixels the first-order formula should hold for: {worst:.3f}")
    # 2. measure against stage 12's own test
    rng = np.random.default_rng(1)
    rgb = rng.integers(20, 250, (40, 40, 3)).astype(np.uint8)
    paint = np.where(rng.random((40, 40)) < 0.5, ORANGE, BLUE).astype(np.uint8)
    paint[:3] = OTHER
    refs = {ORANGE: np.array([0.6, -0.4, 2.2]), BLUE: np.array([-0.5, 0.5, 2.0])}
    d = float(np.linalg.norm(refs[ORANGE] - refs[BLUE]))
    m = N.measure(rgb, paint, refs, d, CFG, "dim")
    ys, xs, f = s12._feat_at(rgb, paint != OTHER, CFG)
    dist = np.where(paint[ys, xs] == ORANGE, s12._dist(f, refs[ORANGE]), s12._dist(f, refs[BLUE]))
    assert np.array_equal(ys, m["ys"]) and np.array_equal(xs, m["xs"])
    assert np.allclose(dist, m["dist"], atol=1e-4), "the distance is not stage 12's"
    assert np.array_equal(m["z_in"] > 0, m["dist"] < m["limit"]), "z_in > 0 is not 'inside the limit'"
    assert N.kept(m, {}).all() and np.array_equal(N.kept(m, {"limit": 1.0}), m["dist"] + m["sd"] <= m["limit"])
    assert (m["sd"] > 0).all() and (m["z_ref"] >= 0).all()
    assert np.isinf(m["z_bg"]).all(), "no background colors: z_bg is inf"
    bgs = [np.array([0.1, 0.0, 2.1]), np.array([0.5, -0.2, 2.3]), np.array([-0.3, 0.3, 1.9])]
    m = N.measure(rgb, paint, refs, d, CFG, "dim", bgs)
    dbg = np.stack([s12._dist(f, b) for b in bgs], 0).min(0)
    assert np.allclose(dbg, m["dbg"], atol=1e-4), "the background distance is not stage 12's"
    assert np.array_equal(m["z_bg"] > 0, m["dist"] < m["dbg"]), "z_bg > 0 is not 'nearer the barrel's color than any background color'"
    assert np.array_equal(N.kept(m, {"both": 1.5}), (m["z_in"] >= 1.5) & (m["z_bg"] >= 1.5))
    assert np.array_equal(N.kept(m, {"background": 2.0}), m["z_bg"] >= 2.0)
    # z_bg against a simulation on one pixel: the sd of (dbg - dist) under the model's channel noise
    # (first order, and the nearest background color may change under the noise: close on a bright pixel, rougher on a dark one)
    col = ORANGE
    one = np.full((1, 1), col, np.uint8)
    rng = np.random.default_rng(2)
    gaps = []
    for p, kind in (((200, 150, 110), "bright"), ((120, 90, 70), "dim"), ((70, 52, 40), "bright")):
        px = np.array([p])
        m1 = N.measure(px.reshape(1, 1, 3).astype(np.uint8), one, refs, d, CFG, kind, bgs)
        sig = N.channel_sigma(px, kind)[0]
        noise = sig * (np.sqrt(N.RHO) * rng.standard_normal(200_000)[:, None] + np.sqrt(1 - N.RHO) * rng.standard_normal((200_000, 3)))
        fs = N.features(np.clip(px + noise, 0, 255), CFG)
        diff = np.stack([np.linalg.norm(fs - b, axis=1) for b in bgs], 0).min(0) - np.linalg.norm(fs - refs[col], axis=1)
        want = (m1["dbg"][0] - m1["dist"][0]) / diff.std()
        gaps.append(abs(want - m1["z_bg"][0]) / abs(want))
        print(f"z_bg, pixel {p} in a {kind} scene: formula {m1['z_bg'][0]:.2f}, simulated {want:.2f}")
    assert gaps[0] < 0.1 and max(gaps) < 0.25, gaps
    print("measure: the distance is stage 12's, z_in > 0 and z_bg > 0 are its two tests, the rules are as written: ok")
    return 0 if worst < 0.1 else 1


if __name__ == "__main__":
    sys.exit(main())
