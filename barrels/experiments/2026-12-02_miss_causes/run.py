"""Why the barrels at the hard-light places are missed (navigator request, 2026-12-02). Measuring only.

Train frames only, at the black table, the wood desk under the lamp, the ottoman and the bathroom (all four lights;
the dim and warm ones are what was asked). For every true barrel that today's ``detect_frame`` does not find
(counting's ``missed``; ``off`` = a box on it that fails the strict rule is listed apart), three questions in the
order the frame flows:

1. **Color step.** How much of the barrel's own two colors the fixed mask painted inside its true box: the body
   color share of the box and the stripe color share of the stripe rows.
2. **Who drops it.** ``color step`` when the fixed mask lost one of the barrel's two colors: under a tenth of the
   box in the body color, or under a tenth of the stripe rows in the stripe color (stages 1-10 need both, by
   design). Else ``stages 1-10``, with the most telling entry of the reason log of ``detector.detect`` on the fixed
   mask that sits on this barrel (``counting.is_on`` against the true box), by the stage order of the main path:
   stripe-to-box (``barrel``) first, then ``stripe``, ``half``, ``piece``, ``cap``. (Stage 6's cap check tries every
   leftover blob, so its entry is on almost every miss and says little; it is named only when nothing else is.)
3. **Stage 11.** The contrast candidates whose stripe point is inside the true box:
   - none, and no point of the barrel's color in the stripe rows passes both ``share >= width_share`` and
     ``strength >= strength_min``: ``no candidate`` when the best strength there (share passing) is under half of
     ``strength_min`` or the share never passes, ``too weak`` otherwise (the best strength and share are printed);
   - none, though such a point exists: ``suppressed`` (a stronger candidate's box held it, or the limit of 20);
   - a candidate refused by ``measure``: ``refused: <reasons>`` (``found_already`` = its stripe point lies in a box
     stages 1-10 already drew, which is not on this barrel);
   - painted, and the re-run of stages 1-10 on the painted mask still has no box on it: ``painted, re-run drops it:
     <stage>/<why>``; a re-run box on it that was not added because it is on an existing box: ``painted, box on an
     existing box``.

Output: ``results/2026-12-02_miss_causes/summary.md`` (one table per place, then the misses grouped by cause) and
``misses.csv``.
"""
from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from barrels import contrast as cn, counting as ct, detector as det, geometry as geo, judge, pipeline as pl
from barrels.detect_types import Barrel

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-02_miss_causes"
PLACES = {"home_black": "black table", "home_wooddesk": "wood desk (lamp)", "home_ottoman": "ottoman", "home_bathtile": "bathroom"}
NAMES = {cn.ORANGE: "orange", cn.BLUE: "blue"}


def on_true(bbox, g) -> bool:
    return ct.on_share(tuple(bbox), g.bbox) >= ct.ON_SHARE


def color_step(mask, g) -> tuple[float, float]:
    x0, y0, x1, y1 = (int(v) for v in g.bbox)
    x0, y0 = max(0, x0), max(0, y0)
    box = mask[y0:y1, x0:x1]
    if box.size == 0:
        return 0.0, 0.0
    h = box.shape[0]
    stripe = box[int(0.38 * h):int(0.62 * h)]            # the stripe sits at mid-height (6 of 24 mm)
    other = cn.BLUE if g.color == cn.ORANGE else cn.ORANGE
    return float((box == g.color).mean()), float((stripe == other).mean()) if stripe.size else 0.0


COLOR_MIN = 0.1            # a barrel color under this share = the color step lost it
ORDER = ("barrel", "stripe", "half", "piece", "cap")


def telling(log, g) -> str:
    hits = [e for e in log if "bbox" in e and on_true(e["bbox"], g)]
    if not hits:
        return "no entry"
    rank = {k: i for i, k in enumerate(ORDER)}
    e = min(hits, key=lambda e: rank.get(e["stage"], len(ORDER)))
    return f"{e['stage']}/{e['why']}"


def stages_1_10(log, g, body: float, stripe: float) -> str:
    if body < COLOR_MIN or stripe < COLOR_MIN:
        lost = " and ".join(k for k, v in (("body", body), ("stripe", stripe)) if v < COLOR_MIN)
        return f"color step: {lost} color lost"
    return f"stages 1-10: {telling(log, g)}"


def stage_11(frame, mask, boxes, g, cfg=cn.ContrastConfig(), cam=geo.AIM_4A8B6118_BOXFIT) -> tuple[str, str]:
    painted, cands = cn.contrast_mask(frame.rgb, mask, cam, cfg, skip_boxes=tuple(b.bbox for b in boxes))
    mine = [c for c in cands if cn._inside(g.bbox, c.x, c.row)]
    x0, y0, x1, y1 = g.bbox
    hgt = y1 - y0
    if not mine:
        resp = cn.respond(frame.rgb, cam, cfg)
        ra, rb_ = int(max(0, y0 + 0.3 * hgt)), int(min(frame.rgb.shape[0], y0 + 0.7 * hgt))
        ca, cb = int(max(0, x0)), int(min(frame.rgb.shape[1], x1))
        sh = resp.share[g.color][ra:rb_, ca:cb]
        st = resp.strength[g.color][ra:rb_, ca:cb]
        if sh.size == 0:
            return "no candidate", "outside the frame"
        ok = sh >= cfg.width_share
        best_st = float(st[ok].max()) if ok.any() else 0.0
        best_sh = float(sh.max())
        note = f"best strength {best_st:.2f} (share passing), best share {best_sh:.2f}"
        if ok.any() and best_st >= cfg.strength_min:
            return "suppressed", note
        if ok.any() and best_st >= 0.5 * cfg.strength_min:
            return "too weak", note
        return "no candidate", note
    c = max(mine, key=lambda c: c.strength)
    why = c.info.get("reasons", [])
    if not c.info.get("painted"):
        tag = f"{NAMES[c.color]} candidate" if c.color != g.color else "candidate"
        return f"refused: {'+'.join(why) or 'nothing painted'}" + (" (wrong color)" if c.color != g.color else ""), f"strength {c.strength:.2f}; {tag}"
    log2: list = []
    new = det.detect(painted, det.DetConfig(), cam, log2)
    on = [b for b in new if b.color == g.color and on_true(b.bbox, g)]
    if on:
        if any(ct.is_on(b, o) for b in on for o in boxes):
            return "painted, box on an existing box", f"strength {c.strength:.2f}"
        return "painted, box found but placed off", f"strength {c.strength:.2f}"
    return "painted, re-run drops it: " + telling(log2, g), f"strength {c.strength:.2f}"


def main() -> int:
    stems = [s for s in judge.train_frames()["ordinary"] if ct.place_of(s) in PLACES]
    truth = judge.load_truth(stems)
    rows = []
    per_place = defaultdict(Counter)
    totals = defaultdict(Counter)
    for stem in sorted(stems):
        frame = judge.load_frame(stem)
        mask = pl.segment(frame, pl.default_model())[0]
        log: list = []
        boxes = det.detect(mask, det.DetConfig(), geo.AIM_4A8B6118_BOXFIT, log)
        final = cn.add_boxes(frame.rgb, mask, boxes, geo.AIM_4A8B6118_BOXFIT)
        gts = truth.gts[stem]
        fc = ct.classify_frame(stem, final, gts, truth.clean[stem])
        place = ct.place_of(stem)
        cond = ct.condition_of(stem)
        for g, state in zip(gts, fc.gt):
            totals[place][state] += 1
            if state == ct.FOUND:
                continue
            body, stripe = color_step(mask, g)
            s110 = stages_1_10(log, g, body, stripe)
            if state == ct.OFF:
                s11, note = "box off (found, fails strict)", ""
            else:
                s11, note = stage_11(frame, mask, boxes, g)
            rows.append({"place": place, "condition": cond, "stem": stem, "color": NAMES[g.color], "bbox": list(g.bbox),
                         "height": g.bbox[3] - g.bbox[1], "state": state, "body_share": round(body, 2),
                         "stripe_share": round(stripe, 2), "stages_1_10": s110, "stage_11": s11, "note": note})
            per_place[place][(s110.split(":")[0], s11.split(":")[0])] += 1
        print(f"{stem}: {fc.to_dict()['gt']}", file=sys.stderr)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "misses.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    md = ["# Why the barrels at the hard-light places are missed (2026-12-02)", "",
          "Train frames only; today's `detect_frame`. Per frame (not placements). Script: `experiments/2026-12-02_miss_causes/run.py`.", ""]
    md += ["| place | true barrels (per frame) | found | box off | missed |", "|---|---|---|---|---|"]
    for p in PLACES:
        t = totals[p]
        md.append(f"| {PLACES[p]} | {sum(t.values())} | {t[ct.FOUND]} | {t[ct.OFF]} | {t[ct.MISSED]} |")
    for p in PLACES:
        md += ["", f"## {PLACES[p]}", "", "| frame | color | height px | body share | stripe share | stages 1-10 | stage 11 | note |",
               "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["place"] == p:
                md.append(f"| {r['stem'].removeprefix('4A8B_')} | {r['color']} | {r['height']} | {r['body_share']} | {r['stripe_share']} | "
                          f"{r['stages_1_10']} | {r['stage_11']} | {r['note']} |")
    md += ["", "## Grouped by cause (all four places)", "", "| stages 1-10 | stage 11 | misses | black | wood | ottoman | bath |",
           "|---|---|---|---|---|---|---|"]
    allc = Counter()
    for p in PLACES:
        allc.update(per_place[p])
    for k, n in allc.most_common():
        md.append(f"| {k[0]} | {k[1]} | {n} | " + " | ".join(str(per_place[p][k]) for p in PLACES) + " |")
    md += ["", "## Detailed reasons", "", "| stages 1-10 reason | n |", "|---|---|"]
    for k, n in Counter(r["stages_1_10"] for r in rows).most_common():
        md.append(f"| {k} | {n} |")
    md += ["", "| stage 11 reason | n |", "|---|---|"]
    for k, n in Counter(r["stage_11"] for r in rows).most_common():
        md.append(f"| {k} | {n} |")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
