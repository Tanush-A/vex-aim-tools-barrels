#!/usr/bin/env python3
"""M1b step 1b: the class masks of No-correction and With-correction on every in-scope train frame, kept on disk so
that the measuring scripts need no detector. MEASURING ONLY: no version is changed. Train frames only; brightness 1 is
never opened.

    python cache.py [--jobs 3] [--limit N]     -> results/2026-12-20_m1b_warm_color/cache/<stem>.npz  (not committed)

Per frame and version: the mask after each step of the traced run (``gallery.trace_run``: the run the gallery's step
view shows; the still camera reads one clean photo unchanged), and the traced run's boxes. Keys: ``<tag>__<i>__<step>``
with tag ``nc`` (No-correction) or ``wc`` (With-correction); ``<tag>__boxes`` = rows (color, x0, y0, x1, y1).
"""
from __future__ import annotations

import argparse
from multiprocessing import Pool

import numpy as np

import common as C
from common import V, jg

TAGS = {"nc": "No-correction", "wc": "With-correction"}
_G: dict = {}


def _init():
    import cv2
    cv2.setNumThreads(1)
    _G["gallery"] = C.load_module("gallery", C.HERE.parent / "versions" / "gallery.py")
    _G["spec"] = {t: V.spec(n) for t, n in TAGS.items()}


def one(stem: str):
    out = C.CACHE / f"{stem}.npz"
    if out.exists():
        return stem, True
    fr = jg.load_frame(stem)
    d = {}
    for tag, spec in _G["spec"].items():
        boxes, steps, _, _ = _G["gallery"].trace_run(spec, fr)
        for i, (k, m) in enumerate(steps):
            d[f"{tag}__{i:02d}__{k}"] = np.asarray(m, np.uint8)
        d[f"{tag}__boxes"] = np.array([[int(b.color), *[int(v) for v in b.bbox]] for b in boxes], np.int32).reshape(-1, 5)
    np.savez_compressed(out, **d)
    return stem, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    stems = C.train_stems()
    if a.limit:
        stems = stems[:: max(1, len(stems) // a.limit)]
    C.CACHE.mkdir(parents=True, exist_ok=True)
    (C.CACHE / ".gitignore").write_text("*\n")
    with Pool(a.jobs, initializer=_init) as pool:
        for n, (s, had) in enumerate(pool.imap_unordered(one, stems, chunksize=2)):
            if n % 30 == 0:
                print(n, "of", len(stems), s, "(cached)" if had else "", flush=True)
    print("done", len(stems))


if __name__ == "__main__":
    main()
