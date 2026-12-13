#!/usr/bin/env python3
"""L-c, measuring step 2: for every in-scope close-up barrel that C1s or N10S1 misses, what stops it.

Per barrel and version, from the reason logs (measuring only; the frames are the missed close-ups, under 40):

- the version's color mask inside the label box: the share painted orange and blue;
- stages 1 to 10 on that mask: every line of the reason log whose box is on the label box;
- stage 11: can it search the stripe's row (the row the label's top predicts), its candidates inside the label box
  and why each is refused;
- the one-sided reading on the rows the frame cuts (``oneside_measure``): candidates of the barrel's color inside
  the label box, with stage 11's two checks.

    python why.py [--versions C1s,N10S1] [--out results/2026-12-12_lce_closeup/why.md]
"""
from __future__ import annotations

import argparse
import dataclasses
import sys
from collections import Counter
from pathlib import Path

import cv2

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
import closeups as cu  # noqa: E402
import oneside_measure as om  # noqa: E402
import versions as V  # noqa: E402

from barrels import contrast as cn, counting as ct, detector as det, judge as jg  # noqa: E402
from barrels.detect_types import COLOR_BY_NAME, COLOR_NAMES  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402


def inside(box, x, y) -> bool:
    return box[0] <= x < box[2] and box[1] <= y < box[3]


def one(stem: str, bbox, color: int, name: str) -> list[str]:
    A = V._arms()
    sp = V.spec(name)
    frame = jg.load_frame(stem)
    dcfg = dataclasses.replace(det.DetConfig(), **sp.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **sp.get("contrast", {}))
    mask = A.color_mask(sp, frame)
    x0, y0, x1, y1 = bbox
    sub = mask[y0:y1, x0:x1]
    L = [f"**{name}**: color mask in the label box: orange {float((sub == ORANGE).mean()):.0%}, blue {float((sub == BLUE).mean()):.0%}."]
    log: list = []
    det.detect(mask, dcfg, A.CAM, log)
    mine = [e for e in log if ct.on_share(e["bbox"], tuple(bbox)) >= 0.5]
    grp = Counter((e["stage"], e["why"]) for e in mine)            # specks (too narrow, too small) are counted, the rest is listed
    big = [e for e in mine if e["why"] not in ("width", "area", "height")]
    L.append("Stages 1 to 10, reasons on the label box: " + ("; ".join(f"{st} `{why}` x {n}" for (st, why), n in grp.items()) or "none (no piece, no stripe)") + "."
             + (" Not specks: " + "; ".join(f"{e['stage']} `{e['why']}` {list(e['bbox'])}" for e in big) + "." if big else ""))
    rgb = frame.rgb
    rb = cn.row_bands(A.CAM, rgb.shape[0], ccfg)
    st, sb = det._closeup_stripe_rows(A.CAM, y0)
    mid = int(round((st + sb) / 2)) if st < 1e6 else -1
    can = bool(0 <= mid < rgb.shape[0] and rb.ok[mid])
    resp = cn.respond(rgb, A.CAM, ccfg)
    cands = [c for c in cn.find(rgb, A.CAM, ccfg, resp=resp) if inside(bbox, c.x, c.row)]
    feat = cn.features(rgb, ccfg.feat_offset, ccfg.bright)
    for c in cands:
        cn.measure(c, resp, feat, ccfg)
    L.append(f"Stage 11: the label's top row {y0} puts the stripe at rows {st:.0f} to {sb:.0f}; stage 11 {'can' if can else 'cannot'} read row {mid}"
             f" (it reads stripe rows up to {int(max(i for i in range(len(rb.ok)) if rb.ok[i]))}). Candidates in the label box: "
             + ("; ".join(f"{COLOR_NAMES[c.color]} row {c.row} strength {c.strength:.2f} {'passes' if not c.info['reasons'] else 'refused: ' + ','.join(c.info['reasons'])}" for c in cands) or "none") + ".")
    oc, oresp = om.read(rgb, A.CAM, ccfg, "cut")
    mine1 = [c for c in oc if inside(bbox, c.x, c.row)]
    best = float(oresp.strength[color][:, x0:x1].max())
    L.append("One-sided reading on the cut rows: "
             + ("; ".join(f"{COLOR_NAMES[c.color]} row {c.row} x {c.x} strength {c.strength:.2f} share {c.share:.2f} "
                          f"{'passes the two checks' if not c.info['reasons'] else 'refused: ' + ','.join(c.info['reasons'])}" for c in mine1)
                or f"no candidate (the best {COLOR_NAMES[color]} strength in the label's columns is {best:.2f}, the floor is {ccfg.strength_min})") + ".")
    reads = any(c.color == color and not c.info["reasons"] for c in mine1)
    L.append(f"One-sided reads it: **{'yes' if reads else 'no'}**.")
    return L, reads


def main() -> int:
    cv2.setNumThreads(1)
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="C1s,N10S1")
    ap.add_argument("--out", default=str(ROOT / "results" / "2026-12-12_lce_closeup" / "why.md"))
    a = ap.parse_args()
    vs = a.versions.split(",")
    rows = [r for r in cu.census(vs, ROOT / "results" / "versions") if r["in_scope"] and any(r[v] == "missed" for v in vs)]
    out = ["# What stops each missed close-up barrel (in scope; C1s and N10S1; measuring only)", ""]
    tally = {v: [0, 0] for v in vs}
    for r in rows:
        out += [f"## {r['stem'][5:]}: {r['color']} {r['bbox']} ({','.join(r['flags']) or 'no flags'}; {r['why']})", ""]
        for v in vs:
            if r[v] != "missed":
                out += [f"**{v}**: found.", ""]
                continue
            L, reads = one(r["stem"], r["bbox"], COLOR_BY_NAME[r["color"]], v)
            tally[v][0] += 1
            tally[v][1] += int(reads)
            out += L + [""]
    out += ["## Count", ""] + [f"- {v}: misses {n} in-scope close-up barrels; the one-sided reading reads {k} of them." for v, (n, k) in tally.items()]
    text = "\n".join(out) + "\n"
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
