"""What separates a box on a barrel from a box on nothing (the jar, the tins)? For the saved boxes of some arms
(quick.py): per box, read from the picture and the arm's color mask
- v_body: the median brightness of the pixels painted the body color inside the box;
- v_rel: v_body / the 99th percentile of the frame's brightness below row 50;
- s_body: their median HSV saturation;
- fill: the share of the box painted either barrel color;
- dark: the share of the box's pixels darker than 40 (of 255).
Prints the spread for boxes on a barrel and lists every box on nothing. Measuring only.

    python feat.py NEW S3FC_P"""
import json, sys
from multiprocessing import Pool
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A
from barrels import counting as ct, judge as jg
from barrels.detect_types import Barrel
R = Path(__file__).resolve().parents[2] / "results" / "2026-12-04_color"
ARMS = sys.argv[1:]
BX = {a: json.loads((R / f"boxes_{a}.json").read_text()) for a in ARMS}


def work(stem):
    f = jg.load_frame(stem); t = jg.load_truth([stem])
    bgr = np.asarray(f.bgr); hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    p99 = max(1.0, float(np.percentile(hsv[50:, :, 2], 99)))
    out = []
    for a in ARMS:
        bs = [Barrel(color=c, bbox=tuple(b), confidence=1.0, source=s) for c, b, s in BX[a][stem]]
        if not bs:
            continue
        m = A.color_mask(a, f)
        fc = ct.classify_frame(stem, bs, t.gts[stem], t.clean[stem])
        for b, st in zip(bs, fc.boxes):
            x0, y0, x1, y1 = b.bbox
            mm, hh = m[y0:y1, x0:x1], hsv[y0:y1, x0:x1]
            body = mm == b.color
            vb = float(np.median(hh[body][:, 2])) if body.any() else 0.0
            sb = float(np.median(hh[body][:, 1])) if body.any() else 0.0
            out.append({"arm": a, "stem": stem, "state": st, "color": b.color, "bbox": b.bbox, "src": b.source, "v_body": vb, "v_rel": vb / p99,
                        "s_body": sb, "fill": float(np.isin(mm, (1, 2)).mean()), "dark": float((hh[..., 2] < 40).mean()), "w": x1 - x0})
    return out


if __name__ == "__main__":
    stems = sorted(BX[ARMS[0]])
    with Pool(9) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    (R / "feat.json").write_text(json.dumps(rows))
    for a in ARMS:
        good = [r for r in rows if r["arm"] == a and r["state"] in ("found", "off")]
        bad = [r for r in rows if r["arm"] == a and r["state"] not in ("found", "off")]
        print(f"== {a}: {len(good)} boxes on a barrel, {len(bad)} not")
        for k in ("v_body", "v_rel", "s_body", "fill", "dark"):
            g = np.array([r[k] for r in good])
            print(f"   {k:7s} on a barrel: p2 {np.percentile(g, 2):.2f}  p10 {np.percentile(g, 10):.2f}  p50 {np.percentile(g, 50):.2f}  p90 {np.percentile(g, 90):.2f}")
        for r in sorted(bad, key=lambda r: r["stem"]):
            print(f"   {r['stem'][5:]:34s} {r['state']:8s} c{r['color']} {r['src']:9s} w{r['w']:3d} v_body {r['v_body']:5.0f} v_rel {r['v_rel']:.2f} s {r['s_body']:4.0f} fill {r['fill']:.2f} dark {r['dark']:.2f}")
