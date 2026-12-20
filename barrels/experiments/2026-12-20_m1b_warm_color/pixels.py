#!/usr/bin/env python3
"""M1b step 1c: one pixel table of the in-scope train frames, for measuring where barrel paint and everything else
sit in color space. MEASURING ONLY: no detector is changed, nothing is judged. Train frames only; brightness 1 is
never opened. Needs ``cache.py`` first (the base versions' masks).

    python pixels.py      -> results/2026-12-20_m1b_warm_color/cache/pixels.npz, frames.json, barrels.json  (not committed)

Per frame:
- the light, read several ways (nothing is decided from it here): ``lightcolor.light_warmth`` of the brightest 20 %
  of rows 0-49 (``w_top``) and of the whole frame's brightest 5 % (``w_all``); what the picture correction K would do
  (``addonly.light``: exposure ``gain``, ``cast``, ``warm`` = log(mean red / mean blue) of the readable pixels); the
  table from the bottom rows (``tablerow.read`` with the boxes of stages 1 to 10 on the fixed colors); the medians of
  hue, saturation, brightness and of q = log((R+8)/(B+8)) below row 50.
- the pixels (``common.zone_map``): every pixel of every barrel part (lid, upper body, stripe, lower body of a plain
  barrel, from the label box and the camera geometry as ``2026-12-12_lf_warm/measure.py``; the middle of the box of a
  barrel that is hidden, cut or held), and every fourth pixel (both ways) that is off every label box and below row
  50, split into the bottom band (the table) and the rows above it (walls, jars, tiles, far table).
- per pixel: R, G, B on the photo and on the corrected picture (K), what the fixed colors, No-correction's final mask,
  With-correction's color step and its final mask say, and ``rel_or`` / ``rel_bl`` (``warmcolor.sandwich``): how much
  redder / bluer in q the pixel's small neighbourhood is than the boxes one barrel-width to its left and right on the
  same rows (the smaller of the two sides; the width is that of a barrel whose stripe is at this row).
"""
from __future__ import annotations

import json

import numpy as np

import common as C
from common import ct, jg

from barrels import detector as det, geometry as geo, lightcolor as lc, pipeline as pl, tablerow as tr, warmcolor as wc  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
STRIDE = 4


def readings(frame, fixed: np.ndarray) -> dict:
    R5 = C.load_module("r5_addonly", C.HERE.parent / "2026-12-09_r5_addonly" / "addonly.py")
    rgb = frame.rgb
    boxes = det.detect(fixed, det.DetConfig(), CAM)
    t = tr.read(rgb, boxes, CAM)
    low = slice(C.GATE, None)
    hsv = np.stack([frame.hs(0)[..., 0][low], frame.hs(0)[..., 1][low], np.asarray(frame.val)[low]], -1).reshape(-1, 3)
    x = rgb[low].reshape(-1, 3).astype(np.float64)
    return {"w_top": lc.light_warmth(rgb[:C.GATE], 20.0), "w_all": lc.light_warmth(rgb, 5.0), "w": wc.light_reading(rgb), **R5.light(np.asarray(frame.bgr)),
            "table_ok": bool(t.ok), "table_rgb": None if t.rgb is None else [round(v, 1) for v in t.rgb],
            "table_hsv": None if t.hsv is None else [round(v, 1) for v in t.hsv], "table_q": None if t.q is None else round(t.q, 4),
            "med_h": float(np.median(hsv[:, 0])), "med_s": float(np.median(hsv[:, 1])), "med_v": float(np.median(hsv[:, 2])),
            "q_med": float(np.median(wc.q_of(rgb[low]))), "mean_rgb": [round(float(v), 2) for v in x.mean(0)]}


def main():
    corr = C.V._arms().stack.corr
    stems = C.train_stems()
    truth = jg.load_truth(C.train_stems(scope_only=False))
    stored = {n: C.stored_boxes(n) for n in C.BASES}
    model = pl.default_model()
    cols = {k: [] for k in ("f", "y", "x", "rgb", "rgbc", "code", "bi", "m_fixed", "m_nc", "m_wcc", "m_wc", "rel_or", "rel_bl")}
    frames, barrels = [], []
    for fi, stem in enumerate(stems):
        fr = jg.load_frame(stem)
        h, w = fr.shape
        rgb = np.asarray(fr.rgb)
        rgbc = np.ascontiguousarray(corr.exposure_then_half_gray(np.asarray(fr.bgr))[..., ::-1])
        fixed = pl.segment(fr, model)[0]
        z = np.load(C.CACHE / f"{stem}.npz")
        nck = sorted(k for k in z.files if k.startswith("nc__") and not k.endswith("boxes"))
        wck = sorted(k for k in z.files if k.startswith("wc__") and not k.endswith("boxes"))
        m_nc, m_wc = z[nck[-1]], z[wck[-1]]
        m_wcc = z[[k for k in wck if k.endswith("__sized")][0]]
        gts = truth.gts[stem]
        cond = ct.condition_of(stem)
        states = {n: ct.classify_frame(stem, stored[n][stem], gts, truth.clean[stem]).gt for n in C.BASES}
        code, bi_local, rows = C.zone_map((h, w), gts)
        bi = np.full((h, w), -1, np.int32)
        for i, g in enumerate(gts):
            gid = len(barrels)
            bi[bi_local == i] = gid
            barrels.append({"gid": gid, "f": fi, "stem": stem, "i": i, "color": int(g.color), "flags": sorted(g.flags), **rows[i],
                            "bbox": [int(v) for v in g.bbox], "state": {n: states[n][i] for n in C.BASES}})
        rel_or, rel_bl = wc.sandwich(wc.q_of(rgb), wc.width_at_rows(CAM, h))
        grid = np.zeros((h, w), bool)
        grid[::STRIDE, ::STRIDE] = True
        sel = ((code <= C.OFF_BAND) & grid) | ((code >= 10) & (code != C.SKIP))
        ys, xs = np.nonzero(sel)
        n = len(ys)
        cols["f"].append(np.full(n, fi, np.uint16)); cols["y"].append(ys.astype(np.uint16)); cols["x"].append(xs.astype(np.uint16))
        cols["rgb"].append(rgb[ys, xs].astype(np.uint8)); cols["rgbc"].append(rgbc[ys, xs].astype(np.uint8))
        cols["code"].append(code[ys, xs]); cols["bi"].append(bi[ys, xs])
        for k, m in (("m_fixed", fixed), ("m_nc", m_nc), ("m_wcc", m_wcc), ("m_wc", m_wc)):
            cols[k].append(np.asarray(m)[ys, xs].astype(np.uint8))
        cols["rel_or"].append(rel_or[ys, xs].astype(np.float16)); cols["rel_bl"].append(rel_bl[ys, xs].astype(np.float16))
        frames.append({"f": fi, "stem": stem, "cond": cond, "place": ct.place_of(stem), "lamp": C.lamp_of(cond), "n_gt": len(gts),
                       "clean": bool(truth.clean[stem]), **readings(fr, fixed)})
        if fi % 40 == 0:
            print(fi, "of", len(stems), stem, n, flush=True)
    np.savez(C.CACHE / "pixels.npz", **{k: np.concatenate(v) for k, v in cols.items()})
    (C.CACHE / "frames.json").write_text(json.dumps(frames))
    (C.CACHE / "barrels.json").write_text(json.dumps(barrels))
    print("pixels", sum(len(v) for v in cols["f"]), "frames", len(frames), "barrels", len(barrels))


if __name__ == "__main__":
    main()
