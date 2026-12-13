#!/usr/bin/env python3
"""L-c, measuring step 1: every labelled close-up barrel on the train frames, and which version finds it.

Reads labels and STORED boxes only (``results/versions/<name>/boxes.json``, or ``--boxes DIR`` for another results
folder): no detector runs here. The definition of a close-up barrel is in PREREG.md, part 2 (``is_closeup`` below).

    python closeups.py [--versions today,C1s,N10S1] [--boxes results/versions] [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg  # noqa: E402
from barrels.detect_types import COLOR_NAMES, Barrel  # noqa: E402

H, W = 480, 640
EDGE = 2                # "cut by the frame": the label's edge is within this many pixels of the frame's edge
TALL = 0.4              # ... or the label is at least this share of the frame's height


def is_closeup(bbox) -> str:
    """Why a labelled box is a close-up ("" = it is not): cut by the bottom edge, by the top edge, or tall."""
    x0, y0, x1, y1 = bbox
    why = []
    if y1 >= H - EDGE:
        why.append("bottom")
    if y0 <= EDGE:
        why.append("top")
    if y1 - y0 >= TALL * H:
        why.append("tall")
    return "+".join(why)


def stored(name: str, folder: Path) -> dict:
    p = folder / name / "boxes.json"
    return {s: [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in v] for s, v in json.loads(p.read_text()).items()}


def census(versions: list[str], folder: Path) -> list[dict]:
    stems = jg.train_frames()[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    boxes = {v: stored(v, folder) for v in versions}
    rows = []
    for s in sorted(stems):
        states = {v: ct.classify_frame(s, boxes[v][s], truth.gts[s], truth.clean[s]).gt for v in versions}
        for i, g in enumerate(truth.gts[s]):
            why = is_closeup(g.bbox)
            if not why:
                continue
            rows.append({"stem": s, "i": i, "place": ct.place_of(s), "color": COLOR_NAMES[g.color], "bbox": list(g.bbox),
                         "flags": sorted(g.flags), "why": why, "in_scope": fk.is_gated(s), "placement": list(truth.placements.key[(s, i)]),
                         **{v: states[v][i] for v in versions}})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="today,C1s,N10S1")
    ap.add_argument("--boxes", default=str(ROOT / "results" / "versions"))
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    vs = a.versions.split(",")
    rows = census(vs, Path(a.boxes))
    print(f"labelled close-up barrels on the train frames (bottom or top edge within {EDGE} px of the frame's, or at least {TALL:.0%} of its height)")
    print("| frame | place | color | box | flags | why | " + " | ".join(vs) + " |")
    print("|---|---|---|---|---|---|" + "---|" * len(vs))
    for r in rows:
        tag = "" if r["in_scope"] else " (brightness 1, out)"
        print(f"| {r['stem'][5:]}{tag} | {r['place']} | {r['color']} | {r['bbox']} | {','.join(r['flags'])} | {r['why']} | " + " | ".join(r[v] for v in vs) + " |")
    sel = [r for r in rows if r["in_scope"]]
    print(f"\nin scope: {len(sel)} close-up barrels on {len({r['stem'] for r in sel})} frames, {len({tuple(r['placement']) for r in sel})} placements"
          f" (brightness 1 left out: {len(rows) - len(sel)})")
    for v in vs:
        n = {k: sum(r[v] == k for r in sel) for k in ("found", "off", "missed")}
        print(f"  {v:10s} found {n['found']}, box on it but off {n['off']}, missed {n['missed']}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(rows, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
