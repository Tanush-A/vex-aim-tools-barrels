#!/usr/bin/env python3
"""L-d (2026-12-12): for every labelled barrel a version does not find on the clean train photos, was it painted?
MEASURING ONLY. The plan, the definition of "painted" and the classes: PREREG.md (committed before the first run).

    python run.py [--versions today,C1,C1s,N10S1] [--jobs 3] [--limit N]

Per version and train frame: the clean judge's boxes (``gallery.clean_boxes``), ``counting.classify_frame``, the traced
run (``steptrace.run``; its boxes must equal the judge's), and for every barrel that is not ``found`` one record: its class
A / B / C / D, the shares painted by step and by pass, the refusal reason or the rule that dropped its box.

Writes results/2026-12-12_ld_census/misses.json (every miss), states.json (the state of every barrel per version) and
check.json (found per version against the stored numbers; frames whose traced boxes differ). ``tables.py`` makes the
tables from them. Train frames only: ``judge.load_frame`` refuses anything else.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import steptrace as T  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, eval_det as ed, judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE, parse_name  # noqa: E402

OUT = ROOT / "results" / "2026-12-12_ld_census"
VERSIONS = ("today", "C1", "C1s", "N10S1")
EXPECT = {"today": 168.08, "C1": 184.81, "C1s": 184.81, "N10S1": 189.17}
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
TH = {"main": 0.25, "loose": 0.10, "strict": 0.50}       # PREREG: body share and stripe share, both at least this
MIN_STRIPE_PX = 20                                       # PREREG: under this many stripe pixels in view the stripe test is waived
ORDER = ("barrel", "stripe", "half", "piece", "cap")     # PREREG: the order of the main path
NAMES = {ORANGE: "orange", BLUE: "blue"}
_D: dict = {}


# ---------------------------------------------------------------- "painted"

def stripe_rows(g, cam, h: int) -> tuple[int, int, str]:
    """(first stripe row, one past the last, how): PREREG, "Stripe rows"."""
    x0, y0, x1, y1 = g.bbox
    H = y1 - y0
    try:
        if y1 >= h or "truncated" in g.flags:               # cut by the frame: a barrel with this label's top row
            d = det.axis_from_top_row(cam, y0)
            if np.isfinite(d) and d > 0:
                r = cam.barrel_rows(d)
                if r.bottom > r.top:
                    a, b = y0 + (r.stripe_top - r.top), y0 + (r.stripe_bottom - r.top)
                    a = int(round(a))
                    return a, max(a + 1, int(round(b))), "top row"
        else:                                               # a barrel with this label's bottom row, scaled to the label
            d = cam.d_axis_from_bottom_row(float(y1))
            if np.isfinite(d) and d > 0:
                r = cam.barrel_rows(d)
                if r.bottom > r.top:
                    a = int(round(y0 + H * (r.stripe_top - r.top) / (r.bottom - r.top)))
                    b = int(round(y0 + H * (r.stripe_bottom - r.top) / (r.bottom - r.top)))
                    return a, max(a + 1, b), "bottom row"
    except (ValueError, ZeroDivisionError):
        pass
    a = int(round(y0 + 0.375 * H))
    return a, max(a + 1, int(round(y0 + 0.625 * H))), "mid-height"


class Region:
    """The label box of one barrel: its body pixels and its stripe pixels in view (PREREG, "Painted")."""

    def __init__(self, g, gts, cam, shape):
        h, w = shape
        x0, y0, x1, y1 = g.bbox
        self.x0, self.y0, self.x1, self.y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
        self.g = g
        self.other = BLUE if g.color == ORANGE else ORANGE
        vis = np.ones((self.y1 - self.y0, self.x1 - self.x0), bool)
        for o in gts:                                        # a nearer barrel (bottom edge lower) hides what its label covers
            if o is not g and o.bbox[3] > g.bbox[3]:
                a0, b0 = max(self.x0, o.bbox[0]), max(self.y0, o.bbox[1])
                a1, b1 = min(self.x1, o.bbox[2]), min(self.y1, o.bbox[3])
                if a1 > a0 and b1 > b0:
                    vis[b0 - self.y0:b1 - self.y0, a0 - self.x0:a1 - self.x0] = False
        s0, s1, self.how = stripe_rows(g, cam, h)
        rows = np.arange(self.y0, self.y1)
        srow = ((rows >= s0) & (rows < s1))[:, None]
        self.stripe = vis & srow
        self.body = vis & ~srow
        self.n_stripe, self.n_body = int(self.stripe.sum()), int(self.body.sum())
        self.hidden = round(1.0 - float(vis.mean()), 3) if vis.size else 1.0
        self.waived = self.n_stripe < MIN_STRIPE_PX or "no_stripe" in g.flags
        self.stripe_rows = (int(s0), int(s1))

    def shares(self, mask) -> tuple[float, float]:
        m = mask[self.y0:self.y1, self.x0:self.x1]
        body = float(((m == self.g.color) & self.body).sum()) / self.n_body if self.n_body else 0.0
        stripe = float(((m == self.other) & self.stripe).sum()) / self.n_stripe if self.n_stripe else 0.0
        return body, stripe

    def painted(self, sh: tuple[float, float], th: float) -> bool:
        return sh[0] >= th and (self.waived or sh[1] >= th)

    def score(self, sh: tuple[float, float]) -> float:
        return sh[0] if self.waived else min(sh)


# ---------------------------------------------------------------- the reasons

def on_label(bbox, g) -> bool:
    return ct.on_share(tuple(int(v) for v in bbox), g.bbox) >= ct.ON_SHARE


def telling(log: list, g) -> tuple[str, list[str]]:
    """PREREG class B: the log entry on the barrel, by the order of the main path. (the entry, every entry there)."""
    hits = [(i, e) for i, e in enumerate(log) if "bbox" in e and on_label(e["bbox"], g)]
    if not hits:
        return "no entry", []
    rank = {k: i for i, k in enumerate(ORDER)}

    def words(e) -> str:
        s = f"{e['stage']}/{e['why']}"
        if e["why"] == "kept":
            if e.get("body", g.color) != g.color:
                return s + ", a box of the other color"
            if "box" in e and not on_label(e["box"], g):
                return s + ", its box is off the barrel"
            return s
        return s + ("" if e.get("body", g.color) == g.color else " (read as the other color)")
    _, e = min(hits, key=lambda t: (rank.get(t[1]["stage"], len(ORDER)), t[1].get("body", g.color) != g.color, t[0]))
    return words(e), sorted({words(x) for _, x in hits})


def stage11_says(tr: T.Trace, g) -> tuple[str, str]:
    """What stage 11 did at this barrel (as experiments/2026-12-02_miss_causes): (what, a note with the numbers)."""
    cfg = tr.ccfg
    mine = [c for c in tr.cands if cn._inside(g.bbox, c.x, c.row)]
    if mine:
        c = max(mine, key=lambda c: (c.color == g.color, c.strength))
        col = "" if c.color == g.color else " (as the other color)"
        if c.info.get("painted"):
            return "painted" + col, f"strength {c.strength:.2f}, {int(c.info['painted'])} px"
        return f"refused: {'+'.join(c.info.get('reasons', [])) or 'nothing painted'}{col}", f"strength {c.strength:.2f}"
    resp = tr.resp()
    x0, y0, x1, y1 = g.bbox
    hgt = y1 - y0
    ra, rb = int(max(0, y0 + 0.3 * hgt)), int(min(tr.rgb.shape[0], y0 + 0.7 * hgt))
    ca, cb = int(max(0, x0)), int(min(tr.rgb.shape[1], x1))
    sh, st = resp.share[g.color][ra:rb, ca:cb], resp.strength[g.color][ra:rb, ca:cb]
    if sh.size == 0:
        return "no candidate", "outside the frame"
    ok = sh >= cfg.width_share
    best_st = float(st[ok].max()) if ok.any() else 0.0
    note = f"best strength {best_st:.2f} (share passing), best share {float(sh.max()):.2f}"
    if ok.any() and best_st >= cfg.strength_min:
        return "suppressed", note
    if ok.any() and best_st >= 0.5 * cfg.strength_min:
        return "too weak", note
    return "no candidate", note


def others_say(tr: T.Trace, g) -> dict:
    """The frame-edge rule, stage 12 and the body proposer at this barrel (only what the version has)."""
    out: dict = {}
    e = [c for c in tr.edge if cn._inside(g.bbox, c.x, c.row)]
    if e:
        out["edge"] = [f"{NAMES[c.color]}: " + ("painted" if c.info.get("painted") else "refused: " + ("+".join(c.info.get("reasons", [])) or "nothing painted")) for c in e]
    b = [r for r in tr.body if cn._inside(g.bbox, r["x"], r["row"])]
    if b:
        out["body"] = [f"{NAMES[r['color']]}: {r['why']} (strength {r['strength']}, body {r['body']})" for r in b]
    if tr.s12.get("ran"):
        s = tr.s12
        out["stage12"] = ("no found box to learn colors from" if "refs" not in s else
                          "no color reference" if not s["refs"] else
                          f"references {[NAMES[c] for c in s['refs']]}, painted {s.get('painted', 0)} px, flood {s.get('flood')}")
    return out


# ---------------------------------------------------------------- one miss -> its class (PREREG, in this order)

def strict(b, g) -> bool:
    return b.color == g.color and ed.box_iou(b.bbox, g.bbox) >= ed.IOU_THR and ed.bottom_within_tol(b, g)


def classify(g, state: str, gts: list, boxes: list, fc, tr: T.Trace, shape) -> dict:
    reg = Region(g, gts, tr.cam, shape)
    by_step = [[k, *(round(v, 3) for v in reg.shares(m))] for k, m in tr.steps]
    by_pass = [[p.name, *(round(v, 3) for v in reg.shares(p.mask))] for p in tr.passes]
    painted = {t: any(reg.painted((b, s), th) for _, b, s in by_pass) for t, th in TH.items()}
    first = next((k for k, b, s in by_step if reg.painted((b, s), TH["main"])), None)
    bi = max(range(len(tr.passes)), key=lambda i: (reg.score(tuple(by_pass[i][1:])), i))
    best = tr.passes[bi]
    final = {T.key(b): st for b, st in zip(boxes, fc.boxes)}
    rec: dict = {"color": NAMES[g.color], "bbox": [int(v) for v in g.bbox], "label_flags": sorted(g.flags), "state": state,
                 "stripe_rows": list(reg.stripe_rows), "stripe_rows_from": reg.how, "stripe_px_in_view": reg.n_stripe, "stripe_waived": bool(reg.waived),
                 "hidden_share": reg.hidden, "by_step": by_step, "by_pass": by_pass, "painted": painted, "first_painted_by": first,
                 "best_pass": best.name, "best_shares": by_pass[bi][1:]}

    # every answer, then the first yes in the PREREG order decides
    loose = None
    if state == ct.OFF:
        own = [b for b, st in zip(boxes, fc.boxes) if st == ct.OFF and b.color == g.color and ct.is_on(b, g)]
        b = max(own, key=lambda b: ed.box_iou(b.bbox, g.bbox)) if own else None
        if b is not None:
            iou, err, tol = ed.box_iou(b.bbox, g.bbox), b.bottom_row - g.bottom_row, ed.bottom_tol_px(g)
            fails = [w for w, bad in (("overlap", iou < ed.IOU_THR), ("bottom edge", abs(err) > tol)) if bad]
            loose = {"box": list(b.bbox), "source": b.source, "iou": round(iou, 3), "bottom_error_px": int(err), "bottom_tol_px": round(float(tol), 1),
                     "fails": fails}
    dropped = []
    for p in tr.passes:
        for f in p.fates:
            b = f.box
            if f.what != "dropped" or b.color != g.color or not ct.is_on(b, g):
                continue
            if any(o.color == b.color and det.box_iou(o.bbox, b.bbox) > 0.5 for o in boxes):
                continue                                    # the final answer holds this same barrel's box: nothing was lost
            on = [{"color": NAMES[o.color], "box": list(o.bbox), "source": o.source, "state": final.get(T.key(o), "?")} for o in f.on]
            dropped.append({"pass": p.name, "box": list(b.bbox), "rule": f.rule, "on": on, "strict": bool(strict(b, g)),
                            "iou": round(ed.box_iou(b.bbox, g.bbox), 3)})
    dropped.sort(key=lambda r: (-r["strict"], -r["iou"]))
    sits, under = [], False
    for b, st in zip(boxes, fc.boxes):
        if not ct.is_on(b, g) or (state == ct.OFF and st == ct.OFF and b.color == g.color):
            continue
        if st == ct.FOUND:
            under = True                                    # the strict hit of an overlapping neighbour: where it should be
            continue
        kind = "wrong color" if b.color != g.color else "second box" if st == ct.SECOND else "two barrels in one box"
        sits.append({"kind": kind, "box": list(b.bbox), "source": b.source, "box_state": st})
    reason, entries = telling(best.log, g)
    s11 = stage11_says(tr, g)
    rec |= {"loose_box": loose, "dropped_own": dropped, "other_box": sits, "under_neighbour": under, "log_reason": reason, "log_entries": entries,
            "stage11": list(s11), "others": others_say(tr, g)}

    if loose is not None:
        rec |= {"class": "D", "kind": "loose box", "reason": "its own box fails the strict rule on " + " and ".join(loose["fails"] or ["?"])}
    elif dropped:
        r = dropped[0]
        rule = r["rule"]
        if rule == T.ALREADY and r["on"]:
            o = r["on"][0]
            rule += f", on a box of {'its own' if o['color'] == rec['color'] else 'the other'} color"
        rec |= {"class": "C", "kind": "would count" if r["strict"] else "would be loose", "reason": rule, "dropped_in": r["pass"]}
    elif sits:
        rec |= {"class": "D", "kind": sits[0]["kind"], "reason": f"a box drawn by {T.STEP_WORDS.get(sits[0]['source'], sits[0]['source'])} sits on it"}
    elif painted["main"]:
        rec |= {"class": "B", "kind": best.name, "reason": reason}
    else:
        b, s = by_pass[bi][1:]
        lost = [w for w, v, skip in (("body", b, False), ("stripe", s, reg.waived)) if not skip and v < TH["main"]]
        rec |= {"class": "A", "kind": " and ".join(lost) + " not painted", "reason": s11[0]}
    for t in ("loose", "strict"):                           # the sensitivity columns: only A and B can move
        rec[f"class_{t}"] = rec["class"] if rec["class"] in "CD" else ("B" if painted[t] else "A")
    second = []                                             # a miss with two causes: every other yes
    if rec["class"] == "D" and rec["kind"] == "loose box" and dropped:
        second.append("C")
    if rec["class"] in "C" and (sits or loose):
        second.append("D")
    if rec["class"] in "CD" and not painted["main"]:
        second.append("not painted")
    if rec["class"] in "AB" and under:
        second.append("under a neighbour's box")
    rec["second"] = second
    return rec


# ---------------------------------------------------------------- the workers

def _init():
    import cv2
    cv2.setNumThreads(1)


def _detector(name: str):
    if name not in _D:
        _D[name] = V.make(name)
    return _D[name]


def clean_boxes(detect, frame) -> list:
    """The clean judge's boxes on one photo (``gallery.clean_boxes``, ``check.py`` seed 0)."""
    if getattr(detect, "still", None):
        return list(detect.still([frame]))
    if hasattr(detect, "reset"):
        detect.reset()
    return list(detect(frame))


def sig(boxes) -> list:
    return sorted(T.key(b) for b in boxes)


def one(task: tuple) -> dict:
    name, stem = task
    frame = jg.load_frame(stem)                             # refuses anything that is not a train frame
    boxes = clean_boxes(_detector(name), frame)
    gts, clean = ct.load_gts([stem])
    gts = gts[stem]
    fc = ct.classify_frame(stem, boxes, gts, clean[stem])
    tr = T.run(V.spec(name), frame)
    same = sig(tr.boxes) == sig(boxes)
    misses = []
    for gi, (g, state) in enumerate(zip(gts, fc.gt)):
        if state == ct.FOUND:
            continue
        cond = ct.condition_of(stem)
        rec = {"version": name, "stem": stem, "gi": gi, "condition": cond, "place": ct.place_of(stem), "scene": parse_name(stem)["scene"]}
        rec |= classify(g, state, gts, boxes, fc, tr, frame.shape) if same else {"class": "not traced", "state": state}
        misses.append(rec)
    return {"name": name, "stem": stem, "same": same, "fc": fc.to_dict(), "misses": misses,
            "boxes": [[int(b.color), *(int(v) for v in b.bbox), b.source] for b in boxes],
            "s12_consistent": tr.s12.get("consistent", True)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default=",".join(VERSIONS))
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames; nothing is written")
    a = ap.parse_args()
    names = [n for n in a.versions.split(",") if n]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    truth = jg.load_truth(stems)
    t0 = time.time()
    res: dict = {n: {} for n in names}
    with Pool(a.jobs, initializer=_init) as pool:
        for r in pool.imap_unordered(one, [(n, s) for n in names for s in stems], chunksize=2):
            res[r["name"]][r["stem"]] = r
    misses, states, check = [], {}, {}
    for n in names:
        counts = {s: ct.FrameCount.from_dict(res[n][s]["fc"]) for s in stems}
        t = ct.tally(counts, stems, truth.placements)
        diff = [s for s in stems if not res[n][s]["same"]]
        check[n] = {"found": round(t.found_w, 2), "expected": EXPECT.get(n), "placements": t.placements, "frames": len(stems),
                    "trace_differs": diff, "stage12_inconsistent": [s for s in stems if not res[n][s]["s12_consistent"]],
                    "misses": sum(len(res[n][s]["misses"]) for s in stems)}
        states[n] = {s: res[n][s]["fc"]["gt"] for s in stems}
        for s in stems:
            for m in res[n][s]["misses"]:
                m["placement"] = list(truth.placements.key[(s, m["gi"])])
                misses.append(m)
        print(f"{n}: found {t.found_w:.2f} of {t.placements} (stored {EXPECT.get(n)}); traced boxes differ on {len(diff)} of {len(stems)} frames; "
              f"misses {check[n]['misses']}", flush=True)
    print(f"{time.time() - t0:.0f} s")
    if a.limit:
        from collections import Counter
        print(Counter((m["version"], m["class"]) for m in misses))
        for m in misses[:6]:
            print(json.dumps(m)[:900])
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "misses.json").write_text(json.dumps(misses, indent=0))
    (OUT / "states.json").write_text(json.dumps({"stems": stems, "placements": {s: [list(truth.placements.key[(s, i)]) for i in range(len(truth.gts[s]))] for s in stems},
                                                 "states": states, "boxes": {n: {s: res[n][s]["boxes"] for s in stems} for n in names}}))
    (OUT / "check.json").write_text(json.dumps(check, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
