#!/usr/bin/env python3
"""Checks of the R2 mask code against what runs by default. No judged number comes from here.

- ``maskx.margins``: ``z >= 0`` is exactly ``pipeline.segment`` (today's windows and N10S1's wide windows);
- hystA never removes a pixel today paints;
- a version with ``avg`` reads one still photo exactly as its base does (``still([photo])`` and a fresh first frame).

    python experiments/2026-12-09_r2_mask/selfcheck.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
import maskx  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, judge as jg, pipeline as pl  # noqa: E402


def main() -> int:
    A = V._arms()
    m = pl.default_model()
    wide = A.model_for(V.spec("N10S1")["sized"]["win"])
    stems = sorted(jg.train_frames()[cnd.ORDINARY])[::20]
    pairs = [(n, n.rsplit("_", 1)[0]) for n in V.names() if n.rsplit("_", 1)[-1] in ("med3", "avg3", "med5", "avg5", "stick", "med3stick")]
    dets = {n: V.make(n) for pair in pairs for n in pair}
    grow = []
    for stem in stems:
        f = jg.load_frame(stem)
        for mdl in (m, wide):
            assert (maskx.segment(f, mdl, {"kind": "plain"}) == pl.segment(f, mdl)[0]).all(), f"margins differ from pipeline.segment on {stem}"
        t = pl.segment(f, m)[0]
        a = maskx.segment(f, m, maskx.FIXES["hystA"])
        b = maskx.segment(f, m, maskx.FIXES["hystB"])
        assert (a[t > 0] == t[t > 0]).all(), f"hystA removed a pixel on {stem}"
        grow.append((int((t > 0).sum()), int((a > 0).sum()), int((b > 0).sum())))
        for n, base in pairs:
            ref = [x.bbox for x in dets[base](f)]
            assert [x.bbox for x in dets[n].still([f])] == ref, f"{n}.still([photo]) differs from {base} on {stem}"
            dets[n].reset()
            assert [x.bbox for x in dets[n](f)] == ref, f"{n} on a first frame differs from {base} on {stem}"
            dets[n].reset()
    g = np.array(grow).sum(0)
    print(f"{len(stems)} frames: margins == pipeline.segment; still-photo identity holds for {[n for n, _ in pairs]}")
    print(f"painted pixels: today {g[0]}, hystA {g[1]} ({100 * (g[1] / g[0] - 1):+.1f} %), hystB {g[2]} ({100 * (g[2] / g[0] - 1):+.1f} %)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
