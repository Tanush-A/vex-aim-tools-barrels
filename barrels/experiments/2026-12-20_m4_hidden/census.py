#!/usr/bin/env python3
"""M4 (2026-12-20), step 2: a census of the rules that stop the hidden barrels of step 1. MEASURING ONLY: no detector
change, train frames only (``judge.load_frame`` refuses the rest), no label touched.

    python census.py [--versions Current,No-correction,With-correction] [--jobs 3]      # the run -> census.json
    python census.py --tables                                                             # census.json -> census.md

For every pass of stages 1 to 10 a version makes on a clean train photo, every time one of these checks says no:

- stage 3, a partly seen stripe with no reason for a hidden side: ``barrel/side_unexplained`` and, for a thin slice,
  ``barrel/outline_unknown``. What relaxing would let in: the box one barrel wide from the left end of what is seen
  (the left end is the barrel's own side), and the one from the right end. Both are judged; "best side" is the better.
- stage 6, a cap: ``cap/height`` on the short side (under width_min x an upper body), ``cap/both_sides`` (a wedge
  between two nearer barrels), ``cap/narrow``, ``cap/not_hidden``. What relaxing would let in: for a short cap the box
  ``_cap_box`` makes with the lower limit taken away; for a wedge a box one barrel wide centred on it, the bottom from
  its top row. The other two have no box to offer and are only counted.
- stages 5 and 9, ``verify/front``: the box that was dropped, with its own pixels (the check asks for 20).

Each offered box is judged against the labels and the version's own final answer on that frame:

  gain                        a strict hit on a barrel the version does not find
  on a missed barrel, loose   on a barrel the version does not find, same color, fails the strict rule
  strict on a found barrel    the barrel has its box already (the detector's duplicate test would take one away)
  on a found barrel           same color, loose: a second box
  on a barrel of the other color
  on nothing                  a box off every barrel

A refusal repeated in a later pass of the same frame (the same stripe or piece, overlap over 0.5) counts once.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from dataclasses import replace
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import find as F  # noqa: E402

from barrels import conditions as cnd, counting as ct, detector as det, eval_det as ed, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

OUT = F.OUT
RANK = ("gain", "strict on a found barrel", "on a missed barrel, loose", "on a found barrel", "on a barrel of the other color", "on nothing", "no box")
CAP_WHY = ("height", "both_sides", "narrow", "not_hidden")


def judge_box(color: int, box, gts: list, states: tuple) -> dict:
    box = tuple(int(v) for v in box)
    if box[2] - box[0] < 2 or box[3] - box[1] < 2:
        return {"kind": "no box"}
    b = Barrel(color=color, bbox=box, source="offered")
    best = None
    for gi, g in enumerate(gts):
        if not ct.is_on(b, g):
            continue
        iou = ed.box_iou(b.bbox, g.bbox)
        cand = (bool(g.color == color and iou >= ed.IOU_THR and ed.bottom_within_tol(b, g)), g.color == color, iou, gi)
        best = cand if best is None or cand > best else best
    if best is None:
        return {"kind": "on nothing", "box": list(box)}
    strict, same, iou, gi = best
    found = states[gi] == ct.FOUND
    kind = ("gain" if strict and not found else "strict on a found barrel" if strict else
            "on a missed barrel, loose" if same and not found else "on a found barrel" if same else "on a barrel of the other color")
    return {"kind": kind, "gi": gi, "iou": round(iou, 3), "bottom_error_px": int(box[3] - gts[gi].bbox[3]), "box": list(box),
            "label_flags": sorted(gts[gi].flags)}


class Census(F.Spy):
    """``find.Spy`` plus: every refusal of the checks above, with what the check saw."""

    def __enter__(self):
        super().__enter__()
        self.side, self.caps = [], []
        self._b, self._cb = det.box_from_stripe, det._cap_box
        me = self

        def box_from_stripe(s, mask, cam, cfg=det.DetConfig(), others=(), found=(), log=None, use_outline=True):
            f, why = me._b(s, mask, cam, cfg, others, found, log, use_outline)
            if f is None and why in ("side_unexplained", "outline_unknown"):
                me.side.append(me.side_rec(s, mask, cam, cfg, others, why))
            return f, why

        def _cap_box(piece, c, mask, boxes, caps, cam, cfg, log):
            mine: list = []
            out = me._cb(piece, c, mask, boxes, caps, cam, cfg, mine)
            if log is not None:
                log.extend(mine)
            if out is None and mine and mine[-1]["why"] in CAP_WHY:
                me.caps.append(me.cap_rec(piece, c, mask, boxes, caps, cam, cfg, mine[-1]["why"]))
            return out
        det.box_from_stripe, det._cap_box = box_from_stripe, _cap_box
        return self

    def __exit__(self, *exc):
        det.box_from_stripe, det._cap_box = self._b, self._cb
        return super().__exit__(*exc)

    def side_rec(self, s, mask, cam, cfg, others, why) -> dict:
        h, w = mask.shape
        at = det._nearer_reading(s, det._at(s, cam), cam, cfg)
        W = at.W
        edges = det.read_edges(s, at, mask, cfg)
        top, bottom = max(0, edges.top), min(h, edges.bottom)
        seen = det.seen_span(s, mask, W, top, bottom, cfg, others)
        costs = det._end_costs(s, mask, cam, cfg, seen.x0, seen.x1)
        Wi = int(round(W))
        return {"pass": len(self.passes), "check": why, "color": int(s.body), "ev": [int(v) for v in s.bbox], "thin": bool(s.thin),
                "W": round(W, 1), "H": round(at.H, 1), "stripe_w": int(s.bbox[2] - s.bbox[0]), "seen": [int(seen.x0), int(seen.x1)],
                "trusted": bool(seen.trusted), "left_cut": bool(seen.left_cut), "right_cut": bool(seen.right_cut),
                "inferred": sorted(edges.inferred), "at_frame": [bool(seen.x0 <= 0), bool(seen.x1 >= w)],
                "costs": None if costs is None else [None if c == float("inf") else round(c, 4) for c in costs],
                "offer": {"left end is its own": [max(0, seen.x0), top, min(w, seen.x0 + Wi), bottom],
                          "right end is its own": [max(0, seen.x1 - Wi), top, min(w, seen.x1), bottom]}}

    def cap_rec(self, piece, c, mask, boxes, caps, cam, cfg, why) -> dict:
        h, w = mask.shape
        x, y, bw, bh, area = piece
        at = det.BarrelAt.from_top_row(cam, y)
        rec = {"pass": len(self.passes), "check": f"cap/{why}", "color": int(c), "ev": [int(x), int(y), int(x + bw), int(y + bh)],
               "W": round(at.W, 1), "H": round(at.H, 1), "upper": round(at.upper, 1), "w_share": round(bw / at.W, 3),
               "h_share": round(bh / at.upper, 3), "area": int(area), "offer": {}}
        if why == "both_sides":
            cx = x + bw / 2
            rec["offer"]["centred on the wedge"] = [max(0, int(round(cx - at.W / 2))), int(y), min(w, int(round(cx + at.W / 2))), min(h, int(round(at.bottom)))]
        elif why == "height":
            rec["short"] = bool(bh < cfg.width_min * at.upper)
            if rec["short"] and bw >= cfg.width_min * at.W:
                mine: list = []
                out = self._cb(piece, c, mask, boxes, caps, cam, replace(cfg, width_min=min(cfg.width_min, 0.999 * bh / at.upper)), mine)
                if out is not None:
                    rec["offer"]["the lower limit taken away"] = [int(v) for v in out.barrel.bbox]
                else:
                    rec["then"] = mine[-1]["why"] if mine else "no note"
        return rec


def dedupe(recs: list) -> list:
    out: list = []
    for r in recs:
        if not any(o["check"] == r["check"] and o["color"] == r["color"] and det.box_iou(tuple(o["ev"]), tuple(r["ev"])) > 0.5 for o in out):
            out.append(r)
    return out


def one(task: tuple) -> dict:
    names, stem = task
    frame = jg.load_frame(stem)                             # refuses anything that is not a train frame
    gts, clean = ct.load_gts([stem])
    gts = gts[stem]
    out = {"stem": stem, "v": {}}
    for name in names:
        d = F._detector(name)
        boxes = F.clean_boxes(d, frame)
        fc = ct.classify_frame(stem, boxes, gts, clean[stem])
        with Census() as spy:
            again = F.clean_boxes(d, frame)
        same = sorted(F.key(b) for b in again) == sorted(F.key(b) for b in boxes)
        recs = list(spy.side) + list(spy.caps)
        for i, p in enumerate(spy.passes):
            for e in p["log"]:
                if e["stage"] == "verify":
                    recs.append({"pass": i, "check": f"verify/{e['why']}", "color": int(e["body"]), "ev": [int(v) for v in e["bbox"]],
                                 "own_px": e.get("own_px"), "explained": e.get("explained"), "seen_w": e.get("seen_w"),
                                 "offer": {"the dropped box": [int(v) for v in e["bbox"]]}})
        recs = dedupe(recs)
        for r in recs:
            r["judged"] = {k: judge_box(r["color"], bx, gts, fc.gt) for k, bx in r["offer"].items()}
        out["v"][name] = {"same": same, "recs": recs, "n_gt": len(gts), "clean": bool(clean[stem]), "gt": list(fc.gt)}
    return out


def run(a) -> int:
    names = [n for n in a.versions.split(",") if n]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    t0 = time.time()
    res = {}
    with Pool(a.jobs, initializer=F._init) as pool:
        for r in pool.imap_unordered(one, [(names, s) for s in stems], chunksize=2):
            res[r["stem"]] = r
    diff = {n: [s for s in stems if not res[s]["v"][n]["same"]] for n in names}
    print({n: len(v) for n, v in diff.items()}, f"{time.time() - t0:.0f} s", flush=True)
    if a.limit:
        print(Counter((n, r["check"]) for s in stems for n in names for r in res[s]["v"][n]["recs"]))
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "census.json").write_text(json.dumps({"versions": names, "stems": stems, "spy_differs": diff, "frames": res}, indent=0))
    return 0


def best(r: dict) -> tuple[str, dict]:
    if not r["judged"]:
        return "", {"kind": "no box"}
    return min(r["judged"].items(), key=lambda kv: RANK.index(kv[1]["kind"]))


def light(stem: str) -> str:
    c = ct.condition_of(stem)
    return "normal" if c in F.NORMAL else "dim1" if c in F.DIM1 else "harsh"


def tables() -> int:
    d = json.loads((OUT / "census.json").read_text())
    L = ["# M4 census: what the checks behind the misses refuse today (clean train photos, brightness 1 out)", "",
         "Made by `experiments/2026-12-20_m4_hidden/census.py --tables` from `census.json`. Counts are refusals per frame (a",
         "refusal repeated in a later pass of the same frame counts once), on the 231 in-scope train frames. \"best side\": a",
         "stripe with no reason for a hidden side is offered two boxes (left end its own, right end its own); the better one is",
         "counted here, so this is the ceiling of a rule that always picks the right side.", ""]
    for v in d["versions"]:
        rows: dict = defaultdict(Counter)
        gains: dict = defaultdict(list)
        n = Counter()
        for s in d["stems"]:
            lt = light(s)
            if lt == "dim1":
                continue
            for r in d["frames"][s]["v"][v]["recs"]:
                chk = r["check"] + (" (short)" if r.get("short") else " (tall)" if r["check"] == "cap/height" else "")
                how, j = best(r)
                rows[chk][j["kind"]] += 1
                n[chk] += 1
                if j["kind"] in ("gain", "on a missed barrel, loose"):
                    gains[chk].append(f"`{s[5:]}` #{j['gi']} {lt}, {j['kind']} ({how}; bottom {j['bottom_error_px']:+d} px, overlap {j['iou']})")
        L += [f"## {v}", "", "| check | refusals | " + " | ".join(RANK) + " |", "|---|---:|" + "---:|" * len(RANK)]
        for chk in sorted(rows):
            L.append(f"| `{chk}` | {n[chk]} | " + " | ".join(str(rows[chk][k]) for k in RANK) + " |")
        L.append("")
        for chk in sorted(gains):
            L.append(f"- `{chk}`: " + "; ".join(gains[chk]))
        L.append("")
        # the side rule: does the side matter, and what do the ends look like
        side = [(s, r) for s in d["stems"] if light(s) != "dim1" for r in d["frames"][s]["v"][v]["recs"] if r["check"] in ("side_unexplained", "outline_unknown")]
        L += ["Stripes with no reason for a hidden side, one row each (cost = the outline's cost of \"this end is the barrel's own\", in barrel heights; the rule asks 0.05 or less on exactly one end):", "",
              "| frame | check | stripe / W | seen / W | cost left | cost right | left end its own | right end its own |", "|---|---|---:|---:|---:|---:|---|---|"]
        for s, r in side:
            c = r["costs"] or [None, None]
            j = r["judged"]
            L.append(f"| `{s[5:]}` | {r['check']}{' thin' if r['thin'] else ''} | {r['stripe_w'] / r['W']:.2f} | {(r['seen'][1] - r['seen'][0]) / r['W']:.2f} | "
                     f"{'-' if c[0] is None else c[0]} | {'-' if c[1] is None else c[1]} | {j['left end is its own']['kind']} | {j['right end is its own']['kind']} |")
        L.append("")
        vf = [(s, r) for s in d["stems"] if light(s) != "dim1" for r in d["frames"][s]["v"][v]["recs"] if r["check"] == "verify/front"]
        L += ["`verify/front`, one row each (the check asks for 20 own pixels):", "", "| frame | own pixels | explained | the dropped box |", "|---|---:|---:|---|"]
        for s, r in vf:
            L.append(f"| `{s[5:]}` | {r['own_px']} | {r['explained']} | {r['judged']['the dropped box']['kind']} |")
        L.append("")
    (OUT / "census.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="Current,No-correction,With-correction")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY")
    ap.add_argument("--tables", action="store_true")
    a = ap.parse_args()
    return tables() if a.tables else run(a)


if __name__ == "__main__":
    sys.exit(main())
