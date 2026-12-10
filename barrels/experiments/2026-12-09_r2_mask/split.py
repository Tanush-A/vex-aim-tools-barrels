#!/usr/bin/env python3
"""Step 2b: how much of the flicker of BARRELS comes through the color mask?

Two things read the noisy picture: the color step (which makes the mask that stages 1-10 read), and everything that
reads the picture itself (stage 11 the stripe by contrast, the frame-edge rule, stage 12). Each train frame is played
as the judge's 11 runs three ways:

- ``both``  every part reads the noisy copy (the yardstick as it is; read from results/versions/<name>/flicker.json);
- ``mask``  only the color step reads the noisy copy, the rest reads the clean photo;
- ``rest``  only the rest reads the noisy copy, the color step reads the clean photo.

A barrel flickers when it is found (strict rule) in some of the 11 runs and not in others. No tracker here: raw boxes.

    python experiments/2026-12-09_r2_mask/split.py today R1 N10S1 [--jobs 4]
Writes results/2026-12-09_r2_mask/split_<name>.json and split.md. Measuring only.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
sys.path.insert(0, str(HERE.parent / "versions"))
import metric as M  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, judge as jg, pipeline as pl  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_mask"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
N = 11


def build(name: str):
    """``detect(picture, mask_frame)``: the version ``name`` with its color step fed ``mask_frame`` and the rest ``picture``."""
    A = V._arms()
    spec = V.spec(name)
    dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    m = A.model_for(spec.get("color", {}))
    wide = A.model_for(spec["sized"]["win"]) if "sized" in spec else None
    kw = {k: v for k, v in spec.get("sized", {}).items() if k != "win"}
    st = spec.get("stack")

    def seg_of(frame):
        fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(frame.bgr))) if (st and st[0]) else frame
        return A.colorx.sized(fc, m, wide, A.CAM, **kw) if wide is not None else pl.segment(fc, m)[0]

    def detect(picture, mask_frame):
        mask = seg_of(mask_frame)
        if st:
            return A.stack.run(picture, *st, model=m, cam=A.CAM, det_cfg=dcfg, seg=lambda fc: mask, ccfg=ccfg, yield_closeups=spec.get("yield", False))
        return pl.detect_frame(picture, m, A.CAM, dcfg, mask=mask, contrast_cfg=ccfg)
    return detect


def one(args):
    name, stem, check = args
    d = build(name)
    f0 = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts, clean = truth.gts[stem], truth.clean[stem]
    frames = [f0] + [M.noisy(f0, s, stem) for s in M.SEEDS]
    out = {"stem": stem, "mask": [0] * len(gts), "rest": [0] * len(gts)}
    for f in frames:
        for mode, (pic, mf) in (("mask", (f0, f)), ("rest", (f, f0))):
            c = ct.classify_frame(stem, list(d(pic, mf)), gts, clean)
            for i in range(len(gts)):
                out[mode][i] += int(c.gt[i] == ct.FOUND)
    if check:                                              # the split harness with both parts on one frame is the version itself
        ref = V.make(name)
        for f in frames[:3]:
            assert [b.bbox for b in d(f, f)] == [b.bbox for b in ref(f)], f"split harness differs from version {name} on {stem}"
    return name, out


def table(names) -> str:
    L = ["# Which part lets the noise in? Barrels that flicker over the 11 runs (raw boxes, no tracker)", "",
         "| version | scope | noise everywhere (the yardstick) | noise only in the color step | noise only in the rest (stage 11, frame edge, stage 12) | of the yardstick's flickering barrels: also flicker with the color step alone / with the rest alone / with either / with neither |",
         "|---|---|---|---|---|---|"]
    for n in names:
        rows = {r["stem"]: r for r in json.loads((OUT / f"split_{n}.json").read_text())}
        both = {r["stem"]: [b["n_found"] for b in r["barrels"]] for r in json.loads((ROOT / "results" / "versions" / n / "flicker.json").read_text())["noise"]}
        for scope in ("in scope", "all"):
            fb = fm = fr = am = ar = ae = an = 0
            for stem, r in rows.items():
                if scope == "in scope" and any(d in stem for d in DIM1):
                    continue
                for i in range(len(r["mask"])):
                    b, m, s = (0 < both[stem][i] < N), (0 < r["mask"][i] < N), (0 < r["rest"][i] < N)
                    fb, fm, fr = fb + b, fm + m, fr + s
                    if b:
                        am, ar, ae, an = am + m, ar + s, ae + (m or s), an + (not m and not s)
            L.append(f"| {n} | {scope} | {fb} | {fm} | {fr} | {am} / {ar} / {ae} / {an} |")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if not a.table:
        stems = sorted(jg.train_frames()[cnd.ORDINARY])
        if a.limit:
            stems = stems[::max(1, len(stems) // a.limit)]
        got = {n: [] for n in a.names}
        with Pool(a.jobs) as pool:
            for n, row in pool.imap_unordered(one, [(n, s, i % 20 == 0) for n in a.names for i, s in enumerate(stems)], chunksize=2):
                got[n].append(row)
        for n in a.names:
            (OUT / f"split_{n}.json").write_text(json.dumps(sorted(got[n], key=lambda r: r["stem"])))
        if a.limit:
            print({n: (sum(0 < x < N for r in got[n] for x in r["mask"]), sum(0 < x < N for r in got[n] for x in r["rest"])) for n in a.names})
            return 0
    t = table(a.names)
    (OUT / "split.md").write_text(t)
    print(t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
