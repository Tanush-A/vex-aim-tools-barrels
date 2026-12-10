#!/usr/bin/env python3
"""The tracer that names the switch (R2 "switches", part 1; plan: PREREG.md). Measuring only.

Every train frame is played 11 times (clean + photo-noise seeds 1..10, exactly ``check.py``'s runs) through a version
(``experiments/versions``). For every barrel that flickers (F: found in some runs and not in others; J: a box on it has
an edge that moves over 10 % of the barrel's height) two runs with different outcomes are compared, and the decision
that made the difference is named with the words of docs/DETECTOR-MAP.md:

1. which stage drew the box on the barrel in each run (stages 1-10 on the color mask "10", stage 11 "11", the
   frame-edge rule "E", stage 12 "12") and by which kind of rule (a stripe, a close-up, a cap, a pair, a half stripe);
2. different stage or kind: the earlier one in the chain is taken, and the other run's reason log says why it drew no
   box there (the first refusal on that path);
3. the same stage and kind: the edge that moved most. Top / bottom: did "seen" flip to "predicted", did the seen end
   move, did the predicted row move. Left / right: did the side rule change, or did one rule measure another extent.

How it sees inside a version without changing it: ``detector.detect``, ``contrast.contrast_mask``, ``contrast.find``,
``contrast.respond``, ``Stage12.run`` and the frame-edge rule's ``edge_response`` are wrapped for the run (the wrappers
only record: the masks, the reason logs, the candidates). The boxes are the version's own.

    python switch_trace.py today R1 N10S1 [--jobs 4] [--limit 12]
Writes results/2026-12-09_r2_switch/trace_<version>.json and trace_<version>.md (the ranked table).
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import versions as V  # noqa: E402
import metric as M  # noqa: E402

M.A = V

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, geometry as geo, judge as jg, stage12 as s12  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_switch"
CAM = geo.AIM_4A8B6118_BOXFIT
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
PHASES = ("10", "11", "E", "12")
PHASE_WORDS = {"10": "stages 1-10 on the color mask", "11": "stage 11", "E": "the frame-edge rule", "12": "stage 12"}
SRC_PHASE = {"det1": "10", "det2": "10", "det3": "10", "contrast": "11", "contrast_edge": "E", "stage12": "12"}
KIND_ORDER = {"stripe": 0, "closeup": 1, "cap": 2, "pair": 3, "half": 4}
RULE_ORDER = ["whole_stripe", "body_span", "hidden_side", "outline", "centred", "thin_span", "thin_frame", "thin_outline"]
EDGES = ("left", "top", "right", "bottom")


# ---------------------------------------------------------------- recording one run

@dataclass
class Call:
    """One call of ``detector.detect`` inside a version: which part of the chain made it, its mask, its reason log, its boxes."""
    phase: str
    mask: np.ndarray
    cfg: object
    cam: object
    log: list
    boxes: list
    _info: dict | None = None


class Cap:
    """Everything recorded of one run of a version on one frame."""

    def __init__(self):
        self.calls: list[Call] = []
        self.phase = "10"
        self.c11: list = []         # stage 11's candidates
        self.cE: list = []          # the frame-edge rule's candidates
        self.s12 = None             # stage 12's Result
        self.resp = None            # stage 11's response: per color (strength, share)
        self.final: list = []

    def call(self, phase: str) -> Call | None:
        return next((c for c in reversed(self.calls) if c.phase == phase), None)


CUR: Cap | None = None
_INSTALLED = False
_D: dict = {}


def install() -> None:
    """Wrap the functions a version calls, once per process. A wrapper records into ``CUR`` and returns what the real
    function returned."""
    global _INSTALLED
    if _INSTALLED:
        return
    _INSTALLED = True
    V._arms()                                   # loads the experiment modules (stack, gaps) so that they can be wrapped
    gaps = sys.modules.get("gaps")
    r_detect, r_cmask, r_find, r_respond, r_run = det.detect, cn.contrast_mask, cn.find, cn.respond, s12.Stage12.run

    def detect(mask, cfg=det.DetConfig(), cam=CAM, log=None):
        lg = [] if log is None else log
        n0 = len(lg)
        out = r_detect(mask, cfg, cam, lg)
        if CUR is not None:
            CUR.calls.append(Call(CUR.phase, mask, cfg, cam, list(lg[n0:]), list(out)))
        return out

    def contrast_mask(*a, **k):
        out = r_cmask(*a, **k)
        if CUR is not None:
            CUR.c11, CUR.phase = list(out[1]), "11"
        return out

    def respond(*a, **k):
        r = r_respond(*a, **k)
        if CUR is not None and CUR.resp is None:
            CUR.resp = {c: (r.strength[c].astype(np.float32), r.share[c].astype(np.float32)) for c in (ORANGE, BLUE)}
        return r

    def find(*a, **k):
        out = r_find(*a, **k)
        if CUR is not None and CUR.phase == "E":
            CUR.cE = list(out)
        return out

    def run12(self, frame, b=None):
        if CUR is not None:
            CUR.phase = "12"
        res = r_run(self, frame, b)
        if CUR is not None:
            CUR.s12 = res
        return res

    det.detect, cn.contrast_mask, cn.find, cn.respond, s12.Stage12.run = detect, contrast_mask, find, respond, run12
    if gaps is not None:
        r_edge = gaps.edge_response

        def edge_response(*a, **k):
            if CUR is not None:
                CUR.phase = "E"
            return r_edge(*a, **k)
        gaps.edge_response = edge_response


def run_one(detect, frame) -> Cap:
    global CUR
    CUR = cap = Cap()
    try:
        cap.final = list(detect(frame))
    finally:
        CUR = None
    return cap


# ---------------------------------------------------------------- reading one recorded call

def info(call: Call) -> dict:
    """The stripes and pieces of a recorded ``detect`` call, made again with the detector's own functions (same mask,
    same numbers), and how many connected pieces each stripe region was joined from."""
    if call._info is None:
        mask, cfg, cam = call.mask, call.cfg, call.cam
        if cfg.x_horizon_clip:
            mask = mask.copy()
            mask[:det._horizon_rows(cam)] = 0
        layers = det.sandwiches(mask, cam, cfg)
        cuts = det._blob_cuts(mask, cam, cfg) if cfg.x_join_cut else ()
        stripes, _ = det.find_stripes(mask, cam, cfg, None, layers, cuts=cuts)
        joined = {}
        for body, sw in layers.items():
            sand = sw.above & sw.below
            n, lab, st, _ = cv2.connectedComponentsWithStats((sw.stripe & sand).astype(np.uint8), connectivity=8)
            for ids in det._join_pieces(st, cam, cfg, lab, sand, cuts):
                x0 = int(min(st[i][0] for i in ids))
                x1 = int(max(st[i][0] + st[i][2] for i in ids))
                joined[(body, x0, x1)] = len(ids)
        call._info = {"mask": mask, "stripes": stripes, "joined": joined}
    return call._info


def near(bbox, g, grow: float = 0.15) -> bool:
    """Is the middle of ``bbox`` inside the barrel's label box, grown a little?"""
    x0, y0, x1, y1 = g.bbox
    gx, gy = grow * (x1 - x0), grow * (y1 - y0)
    cx, cy = (bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2
    return x0 - gx <= cx < x1 + gx and y0 - gy <= cy < y1 + gy


def on_box(cap: Cap, g):
    """The box of the barrel's color that is on it (``check.py``'s rule), or None."""
    on = [b for b in cap.final if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
    return max(on, key=lambda b: ct.on_share(b.bbox, g.bbox)) if on else None


@dataclass
class Path_:
    """How a box was drawn: the part of the chain, the kind of rule, the rule, the ``detect`` call, what it was read from."""
    box: object
    phase: str
    kind: str
    rule: str
    call: Call | None
    ev: tuple


def path_of(cap: Cap, b) -> Path_:
    phase = SRC_PHASE.get(b.source, "10")
    call = cap.call(phase)
    e = None
    if call is not None:
        e = next((e for e in reversed(call.log) if e.get("why") == "kept" and tuple(e.get("box", ())) == tuple(b.bbox)), None)
    if e is None:                              # stage 4 writes no "kept" entry: a close-up
        h = call.mask.shape[0] if call is not None else 480
        return Path_(b, phase, "closeup", "closeup" if b.bbox[3] >= h else "closeup_stripe", call, tuple(b.bbox))
    kind = {"barrel": "stripe", "cap": "cap", "pair": "pair", "half": "half"}[e["stage"]]
    return Path_(b, phase, kind, e.get("rule", kind), call, tuple(e["bbox"]))


def stripe_of(p: Path_):
    if p.call is None:
        return None
    return next((s for s in info(p.call)["stripes"] if tuple(s.bbox) == tuple(p.ev) and s.body == p.box.color), None)


def numbers(call: Call, s) -> dict:
    """Where a stripe sits against the switches of stage 3: its width in barrel widths (the switch is at 0.8), the seen
    top and bottom against the predicted ones in edge tolerances (the switch is at 1), the seen span (0.8)."""
    I = info(call)
    mask, cfg, cam = I["mask"], call.cfg, call.cam
    at = det._at(s, cam)
    x0, y0, x1, y1 = s.bbox
    ts, bs = det._body_extent(mask, s.body, x0, x1, y0, y1)
    tol = at.tol(cfg)
    out = {"w_over_W": round((x1 - x0) / at.W, 3), "top_off": round((ts - at.top) / tol, 2), "bottom_off": round((bs - at.bottom) / tol, 2),
           "top_seen": int(ts), "bottom_seen": int(bs), "top_pred": round(at.top, 1), "bottom_pred": round(at.bottom, 1),
           "thin": bool(s.thin), "cut": s.cut_from is not None, "W": round(at.W, 1), "H": round(at.H, 1), "x": [int(x0), int(x1)],
           "n_joined": I["joined"].get((s.body, (s.cut_from or s.bbox)[0], (s.cut_from or s.bbox)[2]), 1), "px": int(s.n_other)}
    ed = det.read_edges(s, at, mask, cfg)
    if ed is not None:
        top, bottom = max(0, ed.top), min(mask.shape[0], ed.bottom)
        others = tuple((o.bbox[0], o.bbox[2]) for o in I["stripes"] if o is not s and not o.thin)
        sp = det.seen_span(s, mask, at.W, top, bottom, cfg, others)
        out |= {"span_over_W": round((sp.x1 - sp.x0) / at.W, 3), "left_cut": bool(sp.left_cut), "right_cut": bool(sp.right_cut), "trusted": bool(sp.trusted)}
    return out


# ---------------------------------------------------------------- the names of the causes (DETECTOR-MAP.md)

STAGE2 = {"area": "2.1 stripe: area (min_area_px 20)", "too_far": "2.2 stripe: too_far (min_width_px 16)",
          "height": "2.3 stripe: height (0.45 to 1.6 stripe heights, 10th-90th percentile rows)",
          "width": "2.4 stripe: width (under 0.45 stripe heights wide)", "sparse": "2 stripe: sparse (x_stripe_fill)"}
STAGE3 = {"stripe_piece": "3.1 stripe_piece (a second piece of a found barrel's stripe)", "no_geometry": "3 no_geometry",
          "top_against_barrel": "3.2.1a top_against_barrel (both edges predicted, body ends against the other color)",
          "slice_not_full": "3.2.1 slice_not_full (a thin stripe with a predicted edge)",
          "side_unexplained": "3.2.2 side_unexplained (no reason for a hidden side, no outline, stripe under 0.4 W)",
          "outline_unknown": "3.2.2 outline_unknown (thin stripe, no side placed)", "empty_box": "3.2.3 empty_box",
          "body_min": "3.2.3 body_min (holds_body)", "duplicate": "3.4 duplicate (a surer box of the same barrel stays)"}
PIECE = {"too_far": "1.1 piece: too_far", "above_horizon": "1.2 piece: above_horizon", "width": "1.3 piece: width (0.4 to 1.6 W)",
         "height": "1.4 piece: height (under 0.5 H)", "covered": "4.1 close-up: covered (a box shares over 0.3 of its width and rows)",
         "stripeless": "4.2 close-up: stripeless (the close-up row: box to the frame bottom, or top at row 241 or lower)",
         "closeup_side": "4.3 close-up: closeup_side (cut by the frame side, body not seen down to the stripe)"}
CAP = {"width": "6.2 cap: width", "height": "6.3 cap: height (0.4 of an upper body to one upper body + tolerance)", "narrow": "6.5 cap: narrow (no hidden side)",
       "both_sides": "6.5 cap: both_sides", "not_hidden": "6.8 cap: not_hidden (under half of the box below inside nearer boxes)", "duplicate": "6.9 cap: duplicate"}
C11 = {"found_already": "11.4 found_already (the stripe point is inside a box of stages 1-10)", "unreadable": "11.5 unreadable",
       "orange_min": "11.6 orange_min (0.8)", "extent_top": "11.7 extent_top (0.15 d)", "extent_bottom": "11.7 extent_bottom (0.15 d)"}
L_CUT = "2.5 a wide stripe cut into two barrels or not (stripe_merge 1.4 W, body_width 1.2 W2)"
L_THIN = "2.6 thin or not (narrower than a stripe height, or taller than wide)"
L_JOIN = "2 join of stripe pieces (_join_pieces)"


def _vals(e: dict) -> dict:
    return {k: (round(float(v), 3) if isinstance(v, (float, np.floating)) else int(v) if isinstance(v, (int, np.integer)) else str(v))
            for k, v in e.items() if k not in ("stage", "why")}


def det_why(call: Call, g, kind: str) -> tuple[str, dict]:
    """Why a recorded ``detect`` call drew no box of ``kind`` on barrel ``g``: the first refusal on that path, from its
    reason log. ("KEPT", {"box": ...}) when it did draw one."""
    c, L = g.color, call.log
    if kind in ("stripe", "pair"):
        S = [s for s in info(call)["stripes"] if s.body == c and near(s.bbox, g)]
        if S:
            s = max(S, key=lambda s: s.n_other)
            ents = [e for e in L if e["stage"] == "barrel" and tuple(e["bbox"]) == tuple(s.bbox) and e.get("body") == c]
            d = {"stripe": numbers(call, s)}
            kept = [i for i, e in enumerate(ents) if e["why"] == "kept"]
            if kept:
                box = tuple(ents[kept[-1]]["box"])
                if any(e["why"] == "duplicate" for e in ents[kept[-1] + 1:]):
                    return STAGE3["duplicate"], d
                ver = [e for e in L if e["stage"] == "verify" and tuple(e["bbox"]) == box]
                if ver:
                    w = ver[-1]["why"]
                    return ("5/9 verify: front (under 20 evidence pixels of its own)" if w == "front" else "10 verify: readings (a guessed side, both edges predicted, seen span under 0.8 W)"), d | _vals(ver[-1])
                if any(tuple(b.bbox) == box for b in call.boxes):
                    return "KEPT", {"box": box}
                return "8 replaced by a half stripe", d
            if ents:
                return STAGE3.get(ents[-1]["why"], "3 " + ents[-1]["why"]), d | _vals(ents[-1])
            return "3.3 the outline's box sat on a found box; made again without the outline: no box", d
        R = [e for e in L if e["stage"] == "stripe" and e.get("body") == c and near(e["bbox"], g)]
        if R:
            e = max(R, key=lambda e: (e["bbox"][2] - e["bbox"][0]) * (e["bbox"][3] - e["bbox"][1]))
            return STAGE2.get(e["why"], "2 " + e["why"]), _vals(e)
        return "2 no stripe in the sandwich (no stripe pixel with body above and below: the paint)", {}
    if kind == "closeup":
        P = [e for e in L if e["stage"] == "piece" and near(e["bbox"], g) and e.get("body", c) == c]
        if P:
            e = max(P, key=lambda e: (e["bbox"][2] - e["bbox"][0]) * (e["bbox"][3] - e["bbox"][1]))
            return PIECE.get(e["why"], "1 piece: " + e["why"]), _vals(e)
        k = [b for b in call.boxes if b.source == "det1" and b.color == c and near(b.bbox, g)]
        if k:
            return "KEPT", {"box": tuple(k[0].bbox)}
        return "1 no piece there (the blob is under 20 px, or one blob with a neighbour and cut elsewhere, or of the other color)", {}
    if kind == "cap":
        C = [e for e in L if e["stage"] == "cap" and near(e["bbox"], g) and e.get("body") == c]
        k = [e for e in C if e["why"] == "kept"]
        if k:
            return "KEPT", {"box": tuple(k[-1]["box"])}
        if C:
            return CAP.get(C[-1]["why"], "6 cap: " + C[-1]["why"]), _vals(C[-1])
        return "6 no cap piece (under 20 px, or inside the front barrel's box, or the front barrel's box changed)", {}
    H = [e for e in L if e["stage"] == "half" and near(e["bbox"], g) and e.get("body") == c]
    k = [e for e in H if e["why"] == "kept"]
    if k:
        return "KEPT", {"box": tuple(k[-1]["box"])}
    if H:
        return "8 half stripe: " + H[-1]["why"], _vals(H[-1])
    return "8 not a half stripe (body on both sides, or on neither)", {}


def _cand(cands, g):
    C = [c for c in cands if c.color == g.color and near((c.x, c.row, c.x, c.row), g, 0.1)]
    return max(C, key=lambda c: c.strength) if C else None


def why_no_box(lack: Cap, g, has: Path_, has_cap: Cap) -> tuple[str, dict]:
    """Why the run ``lack`` drew no box on ``g`` the way the other run did (``has``)."""
    ph = has.phase
    if ph == "11":
        c = _cand(lack.c11, g)
        if c is None:
            d = {}
            ca = _cand(has_cap.c11, g)
            if ca is not None and lack.resp is not None:
                st, sh = lack.resp[g.color]
                d = {"strength_there": round(float(st[ca.row, ca.x]), 3), "share_there": round(float(sh[ca.row, ca.x]), 3),
                     "strength_other_run": round(ca.strength, 3), "share_other_run": round(ca.share, 3)}
            return "11.3 no candidate (strength_min 1.15, width_share 0.5)", d
        rs = c.info.get("reasons", [])
        d = {"strength": round(c.strength, 3), "orange_part": round(float(c.info.get("orange_part", np.nan)), 3) if "orange_part" in c.info else None}
        if rs:
            return C11.get(rs[0], "11 " + rs[0]), d
        call = lack.call("11")
        if not c.info.get("painted") or call is None:
            return "11.8 nothing painted", d
        if any(b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE for b in call.boxes):
            return "11.9 its box is on a box of stages 1-10: not added (counting.is_on)", d
    elif ph == "E":
        c = _cand(lack.cE, g)
        if c is None:
            return "E no candidate at the frame side", {}
        if not c.info:
            return "E candidate not kept (window not cut by the frame, or inside a found box or a stage-11 candidate)", {}
        rs = c.info.get("reasons", [])
        if rs:
            return "E " + rs[0], {}
        call = lack.call("E")
        if not c.info.get("painted") or call is None:
            return "E nothing painted", {}
        if any(b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE for b in call.boxes):
            return "E its box is on an existing box: not added", {}
    elif ph == "12":
        r = lack.s12
        if r is None or not r.base.boxes:
            return "12.1 no found barrel in the frame (no reference colors)", {}
        i = r.info
        if "refs" in i and len(i["refs"]) == 0:
            return "12.2 no reference (min_ref_px 40)", {}
        call = lack.call("12")
        if not i.get("painted") or call is None:
            fl = i.get("flood", {})
            if any(v > 0.03 for v in fl.values()):
                return "12.4 flood (a color painting over 3 % of the frame is dropped)", {"flood": {str(k): v for k, v in fl.items()}}
            return "12.4 nothing painted (match 0.5 d)", {"refs": list(i.get("refs", []))}
        on = [b for b in call.boxes if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
        if on:
            ref = [w for bb, w in i.get("refused", []) if any(tuple(bb) == tuple(b.bbox) for b in on)]
            if ref:
                return f"12.5 guard: {ref[0]}", {}
            if any(ct.is_on(b, o) for b in on for o in r.base.boxes):
                return "12.5 its box is on an existing box: not added", {}
            return "12.5 min_new_px (under 20 newly painted pixels in the box)", {}
    call = lack.call(ph)
    if call is None:
        return f"{ph} this part of the chain did not run", {}
    label, d = det_why(call, g, has.kind)
    if label == "KEPT":
        return label, d
    return label, d


def moved(pa: Path_, pb: Path_) -> tuple[str, dict]:
    """Both runs drew the box the same way (same part of the chain, same kind of rule): which edge moved most, and why."""
    d = np.array(pb.box.bbox) - np.array(pa.box.bbox)
    edge = EDGES[int(np.argmax(np.abs(d)))]
    detail = {"edge": edge, "delta": [int(v) for v in d], "rules": [pa.rule, pb.rule]}
    fa, fb = pa.box.flags, pb.box.flags
    if pa.kind == "stripe":
        sa, sb = stripe_of(pa), stripe_of(pb)
        if sa is None or sb is None:
            return "3 a stripe's box (stripe not recovered)", detail
        na, nb = numbers(pa.call, sa), numbers(pb.call, sb)
        detail["a"], detail["b"] = na, nb
        if na["cut"] != nb["cut"]:
            return L_CUT, detail
        if na["thin"] != nb["thin"]:
            return L_THIN, detail
        if edge in ("top", "bottom"):
            fl = edge + "_inferred"
            if (fl in fa) != (fl in fb):
                return f"3.2.1 {edge}: seen <-> predicted (read_edges, edge tolerance 15 % H)", detail
            if fl in fa:
                return f"3.2.1 predicted {edge} moved (the stripe's row)", detail
            ds, dp = abs(nb[edge + "_seen"] - na[edge + "_seen"]), abs(nb[edge + "_pred"] - na[edge + "_pred"])
            return (f"3.2.1 seen {edge} moved (_body_extent: the body walked from the stripe)" if ds >= dp else f"3.2.1 predicted {edge} moved (the stripe's row)"), detail
        wide = abs((nb["x"][1] - nb["x"][0]) - (na["x"][1] - na["x"][0])) > 0.1 * na["W"]
        if na["n_joined"] != nb["n_joined"] and wide:
            return L_JOIN, detail
        if pa.rule != pb.rule:
            a, b = sorted((pa.rule, pb.rule), key=lambda r: RULE_ORDER.index(r) if r in RULE_ORDER else 99)
            return f"3.2.2 side rule: {a} <-> {b}", detail
        return f"3.2.2 side measure, one rule ({pa.rule})", detail
    if pa.kind == "closeup":
        if edge == "bottom" and (("bottom_inferred" in fa) != ("bottom_inferred" in fb)):
            return "1 piece bottom: seen <-> predicted (resolve_bottom, edge tolerance)", detail
        return f"1 piece {edge} (the blob's min/max; the waist cut)", detail
    if pa.kind == "cap":
        return f"6 cap box {edge} (the cap piece's extent, steps 4 to 7)", detail
    if pa.kind == "half":
        return f"8 half stripe box {edge}", detail
    return f"7 pair box {edge}", detail


def analyse(A: Cap, B: Cap, g) -> dict:
    """Two runs of one frame with different outcomes for barrel ``g``: the cause, by its DETECTOR-MAP name."""
    ba, bb = on_box(A, g), on_box(B, g)
    pa, pb = (path_of(A, ba) if ba is not None else None), (path_of(B, bb) if bb is not None else None)
    row = {"outcome": "moved" if (pa and pb) else "gone", "paths": [None if p is None else [p.phase, p.kind, p.rule] for p in (pa, pb)]}
    if pa and pb and (pa.phase, pa.kind) == (pb.phase, pb.kind):
        label, detail = moved(pa, pb)
        phase = pa.phase
    else:
        opts = [(PHASES.index(p.phase), KIND_ORDER[p.kind], i, p) for i, p in enumerate((pa, pb)) if p is not None]
        _, _, i, has = min(opts)
        has_cap, lack = (A, B) if i == 0 else (B, A)
        label, detail = why_no_box(lack, g, has, has_cap)
        phase = has.phase
        if label == "KEPT":
            kb = next((b for b in lack.final if tuple(b.bbox) == tuple(detail["box"]) and SRC_PHASE.get(b.source, "10") == has.phase), None)
            if kb is not None:
                p2 = path_of(lack, kb)
                label, detail = moved(has, p2) if p2.kind == has.kind else ("the box of that rule is off the barrel", {})
                detail["off_barrel"] = True
            elif has.phase == "10":
                label, detail = "11 yield: the close-up box gave way to a stripe of the other color painted by stage 11", {}
            else:
                label, detail = f"{has.phase} its box is on an existing box: not added", {}
        other = pb if i == 0 else pa
        if other is not None:
            detail = dict(detail)
            detail["then_drawn_by"] = [other.phase, other.kind, other.rule]
    x0, y0, x1, y1 = g.bbox
    gx, gy = int(0.15 * (x1 - x0)), int(0.15 * (y1 - y0))
    sl = (slice(max(0, y0 - gy), y1 + gy), slice(max(0, x0 - gx), x1 + gx))
    row["mask_px"] = int((A.calls[0].mask[sl] != B.calls[0].mask[sl]).sum())
    row["mask_area"] = int(A.calls[0].mask[sl].size)
    ca, cb = A.call(phase), B.call(phase)
    row["phase_mask_px"] = int((ca.mask[sl] != cb.mask[sl]).sum()) if (phase != "10" and ca is not None and cb is not None) else None
    if ba is not None and bb is not None:
        mv = int(np.abs(np.array(ba.bbox) - np.array(bb.bbox)).max())
        row["move_px"], row["move_h"] = mv, round(mv / (y1 - y0), 3)
    row["label"], row["phase"], row["detail"] = label, phase, detail
    return row


# ---------------------------------------------------------------- one frame, 11 runs

def work(args):
    name, stem = args
    install()
    if name not in _D:
        _D[name] = V.make(name)
    f0 = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts, clean = truth.gts[stem], truth.clean[stem]
    caps = [run_one(_D[name], f0 if s == 0 else M.noisy(f0, s, stem)) for s in range(11)]
    counts = [ct.classify_frame(stem, c.final, gts, clean) for c in caps]
    out = {"stem": stem, "ever": 0, "F": 0, "J": 0, "rows": []}
    for gi, g in enumerate(gts):
        st = [c.gt[gi] == ct.FOUND for c in counts]
        nf = sum(st)
        have = [(r, b) for r, b in ((r, on_box(c, g)) for r, c in enumerate(caps)) if b is not None]
        H = g.bbox[3] - g.bbox[1]
        arr = np.array([b.bbox for _, b in have]) if have else np.zeros((0, 4))
        jit = float(np.ptp(arr, axis=0).max()) / H if len(have) > 1 else 0.0
        is_f, is_j = 0 < nf < 11, nf > 1 and jit > 0.1
        out["ever"] += nf > 0
        out["F"] += is_f
        out["J"] += is_j
        meta = {"stem": stem, "gi": gi, "gt": [int(v) for v in g.bbox], "color": int(g.color), "n_found": nf, "n_box": len(have), "jitter": round(jit, 3),
                "states": "".join("F" if s else ("o" if any(r == k for k, _ in have) else "-") for r, s in enumerate(st))}
        if is_f:
            maj = nf >= 6
            ref = st.index(maj)
            for m in [r for r in range(11) if st[r] != maj]:
                out["rows"].append(meta | {"set": "F", "runs": [ref, m]} | analyse(caps[ref], caps[m], g))
        if is_j:
            k = int(np.argmax(np.ptp(arr, axis=0)))
            ra, rb = have[int(np.argmin(arr[:, k]))][0], have[int(np.argmax(arr[:, k]))][0]
            out["rows"].append(meta | {"set": "J", "runs": [ra, rb]} | analyse(caps[ra], caps[rb], g))
    return name, out


# ---------------------------------------------------------------- the ranked table

def family(label: str) -> str:
    if "<->" in label or label in (L_CUT, L_THIN, L_JOIN) or label.startswith("11 yield"):
        return "a switch between two answers"
    if " moved" in label or "side measure" in label or label.startswith(("1 piece ", "6 cap box", "8 half stripe box", "7 pair box")):
        return "a measured extent moved"
    if label.startswith(("11", "12", "E")) or label.startswith("2 no stripe in the sandwich"):
        return "the paint (color step, stage 11, stage 12)"
    return "a pass/fail check"


def barrels_of(rows: list, which: str) -> list[dict]:
    """One line per barrel of set ``which``: its most common cause over its pairs."""
    by = defaultdict(list)
    for r in rows:
        if r["set"] == which:
            by[(r["stem"], r["gi"])].append(r)
    out = []
    for (stem, gi), rs in by.items():
        lab = Counter(r["label"] for r in rs).most_common(1)[0][0]
        pick = [r for r in rs if r["label"] == lab]
        mv = [r["move_px"] for r in rs if "move_px" in r]
        out.append({"stem": stem, "gi": gi, "label": lab, "gone": any(r["outcome"] == "gone" for r in rs), "pairs": len(rs),
                    "mask_px": float(np.median([r["mask_px"] for r in pick])), "mask_share": float(np.median([r["mask_px"] / max(1, r["mask_area"]) for r in pick])),
                    "move_px": float(np.median(mv)) if mv else None, "move_h": float(np.median([r["move_h"] for r in rs if "move_h" in r])) if mv else None,
                    "phase": pick[0]["phase"], "scope": not any(d in stem for d in DIM1), "states": rs[0]["states"]})
    return out


def table(name: str, res: list) -> str:
    rows = [r for o in res for r in o["rows"]]
    F, J = barrels_of(rows, "F"), barrels_of(rows, "J")
    ever = sum(o["ever"] for o in res)
    ever_s = sum(o["ever"] for o in res if not any(d in o["stem"] for d in DIM1))
    L = [f"# {name}: why a barrel flickers over the 11 runs of a still photo", "",
         f"Barrels ever found {ever} ({ever_s} in scope). Flickering (found in some runs, not in others): {len(F)} ({sum(b['scope'] for b in F)} in scope); "
         f"of them {sum(b['gone'] for b in F)} have no box on them in some run, {sum(not b['gone'] for b in F)} always have a box that moves across the scoring rule. "
         f"Boxes with an edge moving over 10 % of the height: {len(J)} ({sum(b['scope'] for b in J)} in scope).", "",
         "One line per cause (the name in DETECTOR-MAP.md). A barrel's cause is the most common one over its pairs of runs. "
         "\"mask px\" = the median number of color-mask pixels that differ between the two runs in the barrel's label box grown 15 % "
         "(and as a share of that area). \"move\" = the median of the largest edge move when both runs have a box.", "",
         "| cause | family | flickering barrels | of them: box gone / box moved | in scope | edge over 10 % | drawn in | mask px (share) | move px (of H) | example |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    labs = Counter(b["label"] for b in F) + Counter()
    jl = Counter(b["label"] for b in J)
    for lab in sorted(set(labs) | set(jl), key=lambda k: (-labs.get(k, 0), -jl.get(k, 0), k)):
        fb = [b for b in F if b["label"] == lab]
        jb = [b for b in J if b["label"] == lab]
        both = fb + jb
        mv = [b["move_px"] for b in both if b["move_px"] is not None]
        mh = [b["move_h"] for b in both if b["move_h"] is not None]
        ph = Counter(b["phase"] for b in both)
        ex = (fb or jb)[0]
        L.append(f"| {lab} | {family(lab)} | {len(fb)} | {sum(b['gone'] for b in fb)} / {sum(not b['gone'] for b in fb)} | {sum(b['scope'] for b in fb)} | {len(jb)} | "
                 f"{', '.join(f'{PHASE_WORDS[p]}: {n}' for p, n in ph.most_common())} | {np.median([b['mask_px'] for b in both]):.0f} ({100 * np.median([b['mask_share'] for b in both]):.1f} %) | "
                 f"{(f'{np.median(mv):.0f} ({100 * np.median(mh):.0f} %)' if mv else 'gone')} | {ex['stem'][5:]} {ex['states']} |")
    L += ["", "## By family", "", "| family | flickering barrels | in scope | edge over 10 % |", "|---|---|---|---|"]
    for fam in ("a switch between two answers", "a measured extent moved", "a pass/fail check", "the paint (color step, stage 11, stage 12)"):
        fb = [b for b in F if family(b["label"]) == fam]
        L.append(f"| {fam} | {len(fb)} | {sum(b['scope'] for b in fb)} | {sum(family(b['label']) == fam for b in J)} |")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="about this many frames (a smoke test)")
    ap.add_argument("--stems", default="", help="comma list of frame names (for looking at one frame)")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.stems:
        stems = [s for s in stems if any(k in s for k in a.stems.split(","))]
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    OUT.mkdir(parents=True, exist_ok=True)
    res: dict = {n: [] for n in a.names}
    with Pool(a.jobs) as pool:
        for name, out in pool.imap_unordered(work, [(n, s) for n in a.names for s in stems], chunksize=2):
            res[name].append(out)
    for n in a.names:
        res[n].sort(key=lambda o: o["stem"])
        text = table(n, res[n])
        if not a.limit and not a.stems:
            (OUT / f"trace_{n}.json").write_text(json.dumps(res[n], default=str))
            (OUT / f"trace_{n}.md").write_text(text)
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
