"""Look at frames by eye, ZOOMED on the barrels (R3, 2026-12-09). Per frame and version one row of four panels:

1. the photo, true boxes thin white, the version's boxes thick in their color;
2. the color step: today's windows strong; the wider windows (orange hue to 20, blue hue from 95, blue S from 60) pale
   where the version's color step accepts them and DARK where it does not (or where the version has no wider windows);
3. the mask after stage 11's paint, with the stripes stage 2 finds on the color step's mask (green boxes) and the
   stage-11 candidates (yellow box = painted, gray = refused, a cross at the stripe point);
4. the stage-11 sandwich score: blue = a band bluer than above and below (an orange barrel's stripe), red = redder.

    python look.py OUTDIR version1,version2 stem1 stem2 ...      (a stem may be a path to a picture; --full: no crop)
Also prints the stripes, the reason log near the barrels and the candidates. Measuring only: nothing is judged here."""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

A = V._arms()
from barrels import contrast as cn, detector as det, judge, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = A.CAM
COL = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}
PALE = {ORANGE: (120, 200, 255), BLUE: (255, 200, 140)}
DARK = {ORANGE: (0, 60, 110), BLUE: (110, 50, 0)}
WIDE = {"o_hi": 20, "b_lo": 95, "b_s": 60}


def parts(spec: dict, frame):
    """(the color-step frame, core mask, wide mask, the version's color mask) of a version on one frame."""
    fc = frame
    if spec.get("stack") and spec["stack"][0]:
        fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(frame.bgr)))
    core = pl.segment(fc, A.model_for({}))[0]
    wide = pl.segment(fc, A.model_for(spec.get("sized", {}).get("win", WIDE)))[0]
    if spec.get("cutout"):
        return fc, core, wide, A._cutout().for_spec(spec, frame)[2]
    return fc, core, wide, A.color_mask(spec, frame)


def crop_of(gts, shape, full: bool, pad: int = 45):
    h, w = shape[:2]
    if full or not gts:
        return 0, 0, w, h
    x0 = max(0, min(g.bbox[0] for g in gts) - pad); y0 = max(0, min(g.bbox[1] for g in gts) - pad)
    x1 = min(w, max(g.bbox[2] for g in gts) + pad); y1 = min(h, max(g.bbox[3] for g in gts) + pad)
    return x0, y0, x1, y1


def zoom(img, c, z, interp=cv2.INTER_NEAREST):
    x0, y0, x1, y1 = c
    return cv2.resize(np.ascontiguousarray(img[y0:y1, x0:x1]), None, fx=z, fy=z, interpolation=interp)


def rect(im, box, c, z, color, t=1):
    x0, y0 = c[0], c[1]
    cv2.rectangle(im, (int((box[0] - x0) * z), int((box[1] - y0) * z)), (int((box[2] - x0) * z) - 1, int((box[3] - y0) * z) - 1), color, t)


def panel(name, spec: dict, frame, gts, c, z, extra=None, say=print):
    dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    bgr = np.asarray(frame.bgr)
    fc, core, wide, m0 = parts(spec, frame)
    boxes = V.make(name)(frame) if isinstance(name, str) and name in V.names() else A.make(spec)(frame)
    p1 = zoom(bgr, c, z, cv2.INTER_CUBIC)
    for g in gts:
        rect(p1, g.bbox, c, z, (255, 255, 255), 1)
    for b in boxes:
        rect(p1, b.bbox, c, z, COL.get(b.color, (0, 255, 0)), 2)
    cv2.putText(p1, str(name), (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    v = np.full(bgr.shape, 40, np.uint8)
    for k in (ORANGE, BLUE):
        v[(wide == k) & (m0 != k)] = DARK[k]
        v[(m0 == k) & (core != k)] = PALE[k]
        v[core == k] = COL[k]
    p2 = zoom(v, c, z)
    for g in gts:
        rect(p2, g.bbox, c, z, (255, 255, 255), 1)
    log: list = []
    mdet = m0.copy()
    if dcfg.x_horizon_clip:
        mdet[:det._horizon_rows(CAM)] = 0
    say(f"  [{name}] boxes: " + "; ".join(f"c{b.color} {tuple(b.bbox)} {b.source}" for b in boxes))
    outs = []
    if spec.get("cutout"):                                     # R3: the outlines (magenta = fits, dark = does not) and the boundaries
        outs, _, _, dcfg = A._cutout().for_spec(spec, frame)
    b10 = det.detect(m0, dcfg, CAM, log)
    stripes, _ = det.find_stripes(mdet, CAM, dcfg, cuts=tuple(dcfg.x_cuts))
    painted, cands = cn.contrast_mask(frame.rgb, m0, CAM, ccfg, skip_boxes=tuple(b.bbox for b in b10))
    v = np.full(bgr.shape, 40, np.uint8)
    for k in (ORANGE, BLUE):
        v[painted == k] = PALE[k]
        v[m0 == k] = COL[k]
    p3 = zoom(v, c, z)
    for s in stripes:
        rect(p3, s.bbox, c, z, (0, 255, 0), 1)
    for cd in cands:
        col = (0, 255, 255) if cd.info.get("painted") else (150, 150, 150)
        rect(p3, cd.box, c, z, col, 1)
        cv2.drawMarker(p3, (int((cd.x - c[0]) * z), int((cd.row - c[1]) * z)), col, cv2.MARKER_CROSS, 8, 1)
    for o in outs:
        rect(p2, o.box, c, z, (255, 0, 255) if o.fits else (110, 0, 110), 1)
        say(f"    outline c{o.color} x {o.x} row {o.row} box {o.box} strength {o.strength:.2f} agree {o.agree} clash {o.clash} body {o.body_share:.2f} stripe run {o.run} {'fits' if o.fits else 'DOES NOT FIT: ' + o.why}")
    for col, t, b, *_ in dcfg.x_cuts:
        cv2.line(p2, (int((col - c[0]) * z), int((t - c[1]) * z)), (int((col - c[0]) * z), int((b - c[1]) * z)), (255, 0, 255), 1)
        cv2.line(p3, (int((col - c[0]) * z), int((t - c[1]) * z)), (int((col - c[0]) * z), int((b - c[1]) * z)), (255, 0, 255), 1)
        say(f"    boundary at column {col:.0f}, rows {t} to {b}")
    if extra is not None:
        extra(p3, c, z, m0, frame)
    resp = cn.respond(frame.rgb, CAM, ccfg)
    sc = np.clip(resp.score / 2.0, -1, 1)
    v = np.full(bgr.shape, 40, np.uint8)
    v[..., 0] = np.where(sc > 0, 40 + 215 * sc, 40)
    v[..., 2] = np.where(sc < 0, 40 - 215 * sc, 40)
    p4 = zoom(v, c, z)
    for g in gts:
        rect(p4, g.bbox, c, z, (255, 255, 255), 1)
    for s in stripes:
        if s.bbox[2] > c[0] and s.bbox[0] < c[2] and s.bbox[3] > c[1] and s.bbox[1] < c[3]:
            at = s.at
            say(f"    stripe body c{s.body} {s.bbox} n {s.n_other} row {s.center_row:.0f} W {at.W:.0f} H {at.H:.0f} Hs {at.Hs:.1f} w/W {(s.bbox[2] - s.bbox[0]) / at.W:.2f}"
                f"{' thin' if s.thin else ''}{' cut_from ' + str(s.cut_from) if s.cut_from else ''}")
    for e in log:
        bb = e["bbox"]
        if e["why"] not in ("kept", "covered") and bb[2] > c[0] and bb[0] < c[2] and bb[3] > c[1] and bb[1] < c[3] and (bb[2] - bb[0]) * (bb[3] - bb[1]) >= 30:
            say(f"    log {e['stage']:7s} {e['why']:18s} {bb}")
    for cd in cands:
        if c[0] <= cd.x < c[2] and c[1] <= cd.row < c[3]:
            say(f"    cand c{cd.color} x {cd.x} row {cd.row} strength {cd.strength:.2f} W {cd.width:.0f} painted {cd.info.get('painted', 0)} {cd.info.get('reasons', [])}")
    return np.hstack([p1, p2, p3, p4])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    full = "--full" in sys.argv
    out, names, stems = Path(args[0]), args[1].split(","), args[2:]
    out.mkdir(parents=True, exist_ok=True)
    for stem in stems:
        if "/" in stem:
            bgr = cv2.imread(stem); f = pl.Frame.from_image(bgr); gts = []; stem = Path(stem).stem
        else:
            f = judge.load_frame(stem); gts = judge.load_truth([stem]).gts[stem]
        c = crop_of(gts, np.asarray(f.bgr).shape, full)
        z = max(1, min(5, int(round(420 / max(1, c[2] - c[0])))))
        print(stem, "crop", c, "zoom", z)
        rows = [panel(n, V.spec(n), f, gts, c, z) for n in names]
        cv2.imwrite(str(out / f"{stem}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    main()
