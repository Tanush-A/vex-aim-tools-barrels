#!/usr/bin/env python3
"""L-d2 step 1 (2026-12-12): for every class D miss of the census whose own box fails on the bottom edge, which step
set the box's bottom? MEASURING ONLY: no detector change, train frames only, labels read and never written.

    python diagnose.py [--versions today,C1s,N10S1]

Reads results/2026-12-12_ld_census/misses.json. Per miss it runs the census's tracer (``steptrace.run``) with a spy on
``detector.read_edges`` (the seen top and bottom of the body, the predicted ones, the tolerance, the rows drawn) and
finds the stripe whose box is the loose box. Writes results/2026-12-12_ld2_bottom/diagnose.json and prints one block
per miss.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "2026-12-12_ld_census"))
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import steptrace as T  # noqa: E402
import versions as V  # noqa: E402

from barrels import detector as det, judge as jg  # noqa: E402

CENSUS = ROOT / "results" / "2026-12-12_ld_census" / "misses.json"
OUT = ROOT / "results" / "2026-12-12_ld2_bottom"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def traced(spec: dict, frame):
    """(the trace, every call of read_edges: stripe box, body, seen and predicted rows, what was drawn)."""
    calls: list = []
    real = det.read_edges

    def spy(s, at, mask, cfg):
        e = real(s, at, mask, cfg)
        x0, y0, x1, y1 = s.bbox
        ts, bs = det._body_extent(mask, s.body, x0, x1, y0, y1, share=cfg.x_robust)
        calls.append({"stripe": [int(v) for v in s.bbox], "body": int(s.body), "thin": bool(s.thin), "center_row": round(float(s.center_row), 1),
                      "pred_top": round(float(at.top), 1), "pred_bottom": round(float(at.bottom), 1), "H": round(float(at.H), 1), "W": round(float(at.W), 1),
                      "tol": round(float(at.tol(cfg)), 1), "seen_top": int(ts), "seen_bottom": int(bs),
                      "drawn_top": None if e is None else int(e.top), "drawn_bottom": None if e is None else int(e.bottom),
                      "inferred": [] if e is None else sorted(e.inferred), "edge_mix": cfg.edge_mix, "frame_h": int(mask.shape[0]), "frame_w": int(mask.shape[1])})
        return e
    det.read_edges = spy
    try:
        tr = T.run(spec, frame)
    finally:
        det.read_edges = real
    return tr, calls


def how(c: dict) -> str:
    """Which reading set the drawn bottom of a stage-3 box."""
    if "bottom_inferred" in c["inferred"]:
        d = abs(c["seen_bottom"] - c["pred_bottom"])
        return "predicted (seen is %.0f px %s it, tolerance %.1f)" % (d, "above" if c["seen_bottom"] < c["pred_bottom"] else "below", c["tol"]) \
            if d > c["tol"] else "predicted (the seen bottom ends against the other barrel color)"
    if c["drawn_bottom"] == c["seen_bottom"]:
        return "seen"
    return "blend of seen %d and predicted %.1f (edge_mix %.2f)" % (c["seen_bottom"], c["pred_bottom"], c["edge_mix"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="today,C1s,N10S1")
    a = ap.parse_args()
    misses = json.loads(CENSUS.read_text())
    rows = []
    cache: dict = {}
    for m in misses:
        if m["version"] not in a.versions.split(",") or m["class"] != "D" or m.get("kind") != "loose box":
            continue
        lb = m["loose_box"]
        if "bottom edge" not in lb["fails"]:
            continue
        k = (m["version"], m["stem"])
        if k not in cache:
            cache[k] = traced(V.spec(m["version"]), jg.load_frame(m["stem"]))     # refuses anything that is not a train frame
        tr, calls = cache[k]
        box = tuple(lb["box"])
        h, w = tr.rgb.shape[:2]
        x0, y0, x1, y1 = m["bbox"]
        cut = [s for s, yes in (("left", x0 <= 0), ("right", x1 >= w), ("bottom", y1 >= h), ("top", y0 <= 0)) if yes]
        kept = []
        for p in tr.passes:
            for e in p.log:
                if e.get("why") == "kept" and "box" in e and tuple(int(v) for v in e["box"]) == box:
                    kept.append({"pass": p.name, "stage": e["stage"], "rule": e.get("rule", e.get("hidden", "")),
                                 "stripe": [int(v) for v in e["bbox"]],
                                 **{k2: (round(float(e[k2]), 1) if isinstance(e[k2], (int, float)) else e[k2]) for k2 in
                                    ("seam", "predicted_bottom", "predicted_top", "tol", "seen_far_edge", "expected_h") if k2 in e}})
        reads, seen = [], set()
        for c in calls:
            sig = json.dumps(c, sort_keys=True)
            if sig in seen or c["drawn_bottom"] is None or min(c["frame_h"], c["drawn_bottom"]) != box[3]:
                continue
            if any(c["stripe"] == kk["stripe"] for kk in kept):
                seen.add(sig)
                reads.append(c)
        flags = sorted(next((b.flags for b in tr.boxes if tuple(b.bbox) == box), ()))
        row = {"version": m["version"], "stem": m["stem"], "gi": m["gi"], "color": m["color"], "condition": m["condition"],
               "in_scope": m["condition"] not in DIM1, "label": m["bbox"], "label_flags": m["label_flags"], "label_cut_by_frame": cut,
               "box": list(box), "source": lb["source"], "box_flags": flags, "bottom_error_px": lb["bottom_error_px"], "bottom_tol_px": lb["bottom_tol_px"],
               "iou": lb["iou"], "fails": lb["fails"], "kept": kept, "read_edges": reads,
               "bottom_set_by": [how(c) for c in reads] or [f"{kk['stage']}: {kk['rule']}" for kk in kept] or ["?"],
               "placement": m["placement"]}
        rows.append(row)
        print(f"{row['version']:6s} {row['stem']} gi {row['gi']} {row['color']} label {row['label']} {row['label_flags']} cut {cut}")
        print(f"       box {row['box']} {row['source']} {flags} bottom error {row['bottom_error_px']} (tol {row['bottom_tol_px']}) fails {row['fails']}")
        for kk in kept:
            print("       kept:", kk)
        for c in reads:
            print("       read_edges:", {kk: c[kk] for kk in ("stripe", "thin", "pred_top", "pred_bottom", "H", "tol", "seen_top", "seen_bottom", "drawn_top", "drawn_bottom", "inferred")})
        print("       bottom set by:", row["bottom_set_by"])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "diagnose.json").write_text(json.dumps(rows, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
