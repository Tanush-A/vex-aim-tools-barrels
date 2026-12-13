#!/usr/bin/env python3
"""L-d, the looking-only part: Dave's two frames (``~/Downloads/robot_snap0.png``, ``robot_snap2.png``) through the
traced run of each version. NO labels, NO score, and no number is chosen from these frames.

    python dave.py [--versions today,C1s,N10S1]

The barrels are pointed at by eye: ``ROUGH`` below holds boxes typed after looking at the two photos. They are not
labels. They are used only to read off, per barrel, what each step painted there and what the reason logs say there.

Writes results/2026-12-12_ld_census/dave/: per frame and version the photo with the version's boxes (``*_boxes.jpg``),
the step view (``*_steps.jpg``, the colors of ``experiments/versions/gallery.py``), and ``dave.md`` / ``dave.json``
with the read-out. The pictures are not committed.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import gallery as G  # noqa: E402
import run as R  # noqa: E402
import steptrace as T  # noqa: E402
import versions as V  # noqa: E402

from barrels import contrast as cn, counting as ct, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

OUT = ROOT / "results" / "2026-12-12_ld_census" / "dave"
DAVE = (Path.home() / "Downloads" / "robot_snap0.png", Path.home() / "Downloads" / "robot_snap2.png")
# Typed by eye after looking at the photos (2026-12-12). NOT labels: never scored, never used to set a number.
ROUGH = {
    "robot_snap0": [("the orange barrel, a close-up cut by the frame bottom", ORANGE, (212, 226, 438, 480), ("truncated",))],
    "robot_snap2": [("the blue barrel, left", BLUE, (18, 198, 205, 395), ()),
                    ("the orange barrel, right", ORANGE, (228, 200, 410, 415), ())],
}


def display_steps(steps: list) -> list:
    """The steps as cumulative masks for the step view (the body proposer paints on the color mask, not on stage 12's)."""
    out = []
    for k, m in steps:
        m = np.asarray(m)
        if k == "body" and out:
            base = out[-1][1].copy()
            sel = (base == OTHER) & (m != OTHER)
            base[sel] = m[sel]
            m = base
        out.append((k, m))
    return out


def readout(name: str, tr: T.Trace, boxes: list, what: str, color: int, bbox: tuple, flags: tuple, shape) -> dict:
    g = Barrel(color=color, bbox=bbox, flags=frozenset(flags), source="by eye")
    reg = R.Region(g, [g], tr.cam, shape)
    rec = {"version": name, "barrel": what, "rough_box": list(bbox), "stripe_rows": list(reg.stripe_rows), "stripe_px_in_view": reg.n_stripe,
           "stripe_waived": bool(reg.waived),
           "by_step": [[k, *(round(v, 2) for v in reg.shares(m))] for k, m in tr.steps],
           "final_boxes_on_it": [[R.NAMES[b.color], list(b.bbox), b.source] for b in boxes if ct.is_on(b, g)],
           "passes": [], "stage11": list(R.stage11_says(tr, g)), "others": R.others_say(tr, g),
           "stage11_candidates": [{"color": R.NAMES[c.color], "x": c.x, "row": c.row, "strength": round(c.strength, 2),
                                   "reasons": list(c.info.get("reasons", [])), "painted": int(c.info.get("painted", 0)),
                                   "orange_part": None if c.info.get("orange_part") is None else round(float(c.info["orange_part"]), 2),
                                   "off": {k: (None if v is None else round(v, 2)) for k, v in (c.info.get("off") or {}).items()}}
                                  for c in tr.cands if cn._inside(bbox, c.x, c.row)]}
    for p in tr.passes:
        b, s = reg.shares(p.mask)
        reason, entries = R.telling(p.log, g)
        made = [[f.what, f.rule, R.NAMES[f.box.color], list(f.box.bbox)] for f in p.fates if ct.is_on(f.box, g)]
        rec["passes"].append({"pass": p.name, "body": round(b, 2), "stripe": round(s, 2), "log_reason": reason, "log_entries": entries, "boxes_made_on_it": made})
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="today,C1s,N10S1")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    recs, md = [], ["# Dave's two frames, read-out (looking only: no labels, no score, nothing set from them)", ""]
    for path in DAVE:
        if not path.exists():
            md.append(f"{path} is not there.")
            continue
        frame = pl.Frame.from_image(cv2.imread(str(path)))
        bgr = np.asarray(frame.bgr)
        md += [f"## {path.stem}", ""]
        for name in a.versions.split(","):
            boxes = R.clean_boxes(V.make(name), frame)
            tr = T.run(V.spec(name), frame)
            same = R.sig(tr.boxes) == R.sig(boxes)
            cv2.imwrite(str(OUT / f"{path.stem}_{name}_boxes.jpg"), G.box_panel(bgr, boxes, None, None), G.JPEG)
            seg, px, n_lost, _ = G.seg_panel(bgr, display_steps(tr.steps), boxes, [])
            for what, color, bbox, flags in ROUGH[path.stem]:                 # the by-eye boxes, thin white dashes
                G.dashed(seg, bbox, (255, 255, 255), t=1)
            cv2.imwrite(str(OUT / f"{path.stem}_{name}_steps.jpg"), seg, G.JPEG_SEG)
            md += [f"### {name}", "", f"Boxes: {[[R.NAMES[b.color], list(b.bbox), b.source] for b in boxes] or 'none'}. "
                   f"Traced run equal to the version's boxes: {same}. Pixels by step (orange, blue): {px}. Stage 12: {tr.s12}.", ""]
            for what, color, bbox, flags in ROUGH[path.stem]:
                r = readout(name, tr, boxes, what, color, bbox, flags, frame.shape)
                recs.append({"frame": path.stem} | r)
                md += [f"**{what}** (by eye {list(bbox)}; stripe rows {r['stripe_rows']}"
                       + (", stripe test waived" if r["stripe_waived"] else "") + ")", "",
                       "| mask after | body share | stripe share |", "|---|---|---|"]
                md += [f"| {k} | {b} | {s} |" for k, b, s in r["by_step"]]
                md += ["", "| pass on the mask of | body | stripe | the log's reason on it | every entry on it | boxes made on it |", "|---|---|---|---|---|---|"]
                md += [f"| {p['pass']} | {p['body']} | {p['stripe']} | {p['log_reason']} | {'; '.join(p['log_entries']) or '-'} | "
                       f"{'; '.join(f'{m[0]} {m[2]} {m[3]} {m[1]}'.strip() for m in p['boxes_made_on_it']) or '-'} |" for p in r["passes"]]
                md += ["", f"Stage 11 at this barrel: {r['stage11'][0]} ({r['stage11'][1]}). Its candidates inside: {r['stage11_candidates'] or 'none'}. "
                       f"Other steps: {r['others'] or 'nothing'}. Final boxes on it: {r['final_boxes_on_it'] or 'none'}.", ""]
    (OUT / "dave.md").write_text("\n".join(md) + "\n")
    (OUT / "dave.json").write_text(json.dumps(recs, indent=1))
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
