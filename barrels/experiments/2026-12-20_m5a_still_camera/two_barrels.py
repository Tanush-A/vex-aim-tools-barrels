"""M5a, measuring only: what the still camera drops on one barrel of one noise copy.

    two_barrels.py STEM BARREL_INDEX [SEED] [NOISE]      (defaults: seed 4, noise cal)

Replays check.py's own noise copy (the same three re-shot photos the still camera reads, the newest of them the copy a
version without the still camera reads). Prints, inside the barrel's label box (padded 8 px), for the barrel's color:
how many pixels the newest copy paints, how many the still camera paints (median of 3 + sticky pixels, exactly
No-correction's color step), the pixels the still camera loses, in how many of the three copies each was painted, how
thin they are; two character maps; and what stages 1-10 say about the cap on each mask (the reason log).
EXPERIMENT ONLY. Train frames only (judge.load_frame refuses any other)."""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-09_r2_mask"))
cv2.setNumThreads(1)
import maskx  # noqa: E402
import tavg  # noqa: E402
import versions as V  # noqa: E402

from barrels import detector as det, flicker as fk, geometry as geo, judge as jg, pipeline as pl  # noqa: E402
from barrels.io import OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
STICKY = {"kind": "sticky", "z0": 2.0}


def copies(stem: str, seed: int, noise: str, k: int = 3):
    """(the photo, its k noise copies oldest first): check.py's ``_one`` for a version with the still camera."""
    f0 = jg.load_frame(stem)
    return f0, [fk.reshot(f0, 1000 * j + seed, stem, noise) for j in range(k - 1, 0, -1)] + [fk.reshot(f0, seed, stem, noise)]


def still_masks(frames, model, xm=STICKY):
    """The still camera as No-correction runs it: (the pictures read, the color masks), one per frame in order."""
    st, mem, pics, masks = tavg.Still(3, "median"), {}, [], []
    for f in frames:
        p = st.push(f)
        pics.append(p)
        masks.append(maskx.segment(p, model, xm, mem))
    return pics, masks


def thin(sel: np.ndarray, k: int = 3) -> np.ndarray:
    """The pixels of ``sel`` that a k x k opening removes: structure narrower than k px in some direction."""
    op = cv2.morphologyEx(sel.astype(np.uint8), cv2.MORPH_OPEN, np.ones((k, k), np.uint8)) > 0
    return sel & ~op


def main() -> None:
    stem, gi = sys.argv[1], int(sys.argv[2])
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    noise = sys.argv[4] if len(sys.argv) > 4 else "cal"
    if not stem.startswith("4A8B_"):
        stem = "4A8B_" + stem
    truth = jg.load_truth([stem])
    g = truth.gts[stem][gi]
    c = int(g.color)
    x0, y0, x1, y1 = (int(v) for v in g.bbox)
    m = pl.default_model()
    f0, fr = copies(stem, seed, noise)
    per = [pl.segment(f, m)[0] == c for f in fr]            # the barrel's color, each copy on its own
    n = per[0].astype(int) + per[1] + per[2]
    pics, masks = still_masks(fr, m)
    still = masks[-1] == c
    med = pl.segment(pics[-1], m)[0] == c                   # the median picture without the sticky pixels
    new = per[-1]
    clean = pl.segment(f0, m)[0] == c
    P = 8
    ys, xs = slice(max(0, y0 - P), y1 + P), slice(max(0, x0 - P), x1 + P)
    lost, back = new & ~still, still & ~new
    print(f"{stem} barrel #{gi} (color {c}, label box {x0, y0, x1, y1}), seed {seed}, noise {noise}; counts inside the box padded {P} px")
    print(f"  painted: clean photo {clean[ys, xs].sum()}, newest copy {new[ys, xs].sum()}, median picture {med[ys, xs].sum()}, still camera (median + sticky) {still[ys, xs].sum()}")
    print(f"  per copy (oldest first): {[int(p[ys, xs].sum()) for p in per]}; painted in 3 / 2 / 1 copies: {[int((n[ys, xs] == k).sum()) for k in (3, 2, 1)]}")
    L = lost[ys, xs]
    th = thin(new)[ys, xs]
    nn = n[ys, xs]
    print(f"  the still camera loses {L.sum()} px the newest copy paints: painted in 1 copy {(L & (nn == 1)).sum()}, 2 copies {(L & (nn == 2)).sum()}, 3 copies {(L & (nn == 3)).sum()}; "
          f"thin (under 3 px) {(L & th).sum()}, solid {(L & ~th).sum()}; in the clean photo's paint {(L & clean[ys, xs]).sum()}")
    print(f"  the still camera paints {back[ys, xs].sum()} px the newest copy does not")
    B = back[ys, xs]
    memonly = (still & ~med)[ys, xs]
    above = np.arange(ys.start, ys.start + B.shape[0])[:, None] < y0
    print(f"    of these: kept only by the memory (the median picture does not paint them) {(B & memonly).sum()}, painted by the median picture {(B & ~memonly).sum()}; "
          f"painted in 0 / 1 / 2 of the three copies {[int((B & (nn == k)).sum()) for k in (0, 1, 2)]}; above the label's top row {(B & above).sum()} (memory only {(B & above & memonly).sum()})")
    k3 = np.ones((3, 3), np.uint8)
    near2 = cv2.dilate((n >= 2).astype(np.uint8), k3) > 0
    nears = cv2.dilate(still.astype(np.uint8), k3) > 0
    print(f"  of the lost: touching a pixel painted in 2 or 3 copies {(L & near2[ys, xs]).sum()}; touching the still camera's paint {(L & nears[ys, xs]).sum()}")
    print("\n  map 1, copies that paint the pixel (. 0, 1 2 3), rows", ys.start, "to", ys.stop - 1, "columns", xs.start, "to", xs.stop - 1)
    for r in range(ys.start, min(ys.stop, n.shape[0])):
        print(f"  {r:3d} " + "".join(".123"[v] for v in n[r, xs]))
    print("\n  map 2: # both, L lost by the still camera (newest copy paints it), + only the still camera, . neither; o = the other barrel color in the still camera's mask")
    oth = (masks[-1] != OTHER) & ~still
    for r in range(ys.start, min(ys.stop, n.shape[0])):
        print(f"  {r:3d} " + "".join("#" if (still[r, x] and new[r, x]) else "L" if new[r, x] else "+" if still[r, x] else "o" if oth[r, x] else "." for x in range(xs.start, xs.stop)))
    sp = V.spec("No-correction")
    dcfg = dataclasses.replace(det.DetConfig(), **sp.get("det", {}))
    for name, mk in (("newest copy alone", pl.segment(fr[-1], m)[0]), ("still camera", masks[-1])):
        log: list = []
        boxes = det.detect(mk, dcfg, CAM, log=log)
        print(f"\n  stages 1-10 on the mask of the {name}: boxes {[(int(b.color), tuple(int(v) for v in b.bbox), b.source) for b in boxes]}")
        for e in log:
            bx = e["bbox"]
            if e["stage"] == "cap" and bx[0] < x1 + P and bx[2] > x0 - P and bx[1] < y1 and bx[3] > y0 - P:
                print("     ", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in e.items()})
    out = HERE.parents[1] / "results" / "2026-12-20_m5a_still_camera"
    out.mkdir(parents=True, exist_ok=True)
    Z = 8

    def up(img):
        return cv2.resize(img, None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST)

    def crop(f):
        return np.ascontiguousarray(np.asarray(f.bgr)[ys, xs])
    st_img = np.zeros((*L.shape, 3), np.uint8)
    st_img[(still & new)[ys, xs]] = (200, 200, 200)
    st_img[L] = (0, 0, 255)
    st_img[back[ys, xs]] = (0, 200, 0)
    st_img[oth[ys, xs]] = (90, 60, 30)
    path = out / f"two_{stem}_{gi}_s{seed}_{noise}.png"
    cv2.imwrite(str(path), np.hstack([up(crop(fr[-1])), up(crop(pics[-1])), up(st_img)]))
    print(f"\n  picture (newest copy | median picture | gray both, red lost, green only still camera): {path}")


if __name__ == "__main__":
    main()
