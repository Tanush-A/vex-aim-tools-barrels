#!/usr/bin/env python3
"""M4 (2026-12-20), step 1: which hidden barrels does a version miss in normal light, and what stops each one?
MEASURING ONLY: no detector change, no label read for anything but the comparison, train frames only
(``judge.load_frame`` refuses the rest).

    python find.py [--versions Current,No-correction,With-correction] [--jobs 3] [--out find.json] [--limit N]

Per version and train frame: the clean judge's boxes (``check.py`` seed 0), ``counting.classify_frame``, and the same run
once more with a spy on ``detector.detect`` and ``contrast.contrast_mask``: every pass of stages 1 to 10 the version
makes, with the mask it read, its reason log and its boxes, and stage 11's candidates. The spy changes no box (checked
on every frame: ``spy_differs``). Unlike ``2026-12-12_ld_census/steptrace.py`` it follows no spec key by hand, so it
works for any version; it does not know which step painted a mask, only the order of the passes.

For every labelled barrel: its state per version. For every barrel that is not ``found``: per pass the share of its body
and of its stripe painted (``2026-12-12_ld_census/run.py``'s ``Region``), the log entries on it, the boxes a pass made
on it, the final boxes on it, stage 11's candidates in it.

Writes results/2026-12-20_m4_hidden/<out>. ``groups.py`` makes the tables.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, eval_det as ed, judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE, parse_name  # noqa: E402

OUT = ROOT / "results" / "2026-12-20_m4_hidden"
NORMAL = ("window_light", "campus_light", "window_abpwhite", "both_abpgray", "window_glass")
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
NAMES = {ORANGE: "orange", BLUE: "blue"}
_D: dict = {}


def _ld():
    if "ld_run" not in sys.modules:
        sp = importlib.util.spec_from_file_location("ld_run", ROOT / "experiments" / "2026-12-12_ld_census" / "run.py")
        sys.modules["ld_run"] = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(sys.modules["ld_run"])
    return sys.modules["ld_run"]


class Spy:
    """While open: every call of ``detector.detect`` and ``contrast.contrast_mask`` is kept. No answer changes."""

    def __enter__(self):
        self.passes, self.cands = [], []
        self._d, self._c = det.detect, cn.contrast_mask
        spy = self

        def detect(mask, cfg=det.DetConfig(), cam=det.geo.AIM_4A8B6118_BOXFIT, log=None):
            mine: list = []
            out = spy._d(mask, cfg, cam, mine)
            if log is not None:
                log.extend(mine)
            m = np.asarray(mask).copy()
            if cfg.x_horizon_clip:
                m[:det._horizon_rows(cam)] = 0
            spy.passes.append({"mask": m, "log": mine, "boxes": list(out), "cfg": cfg})
            return out

        def contrast_mask(*a, **k):
            m, c = spy._c(*a, **k)
            spy.cands.append(list(c))
            return m, c
        det.detect, cn.contrast_mask = detect, contrast_mask
        return self

    def __exit__(self, *exc):
        det.detect, cn.contrast_mask = self._d, self._c
        return False


def _init():
    import cv2
    cv2.setNumThreads(1)


def _detector(name: str):
    if name not in _D:
        _D[name] = V.make(name)
    return _D[name]


def clean_boxes(detect, frame) -> list:
    if getattr(detect, "still", None):
        return list(detect.still([frame]))
    if hasattr(detect, "reset"):
        detect.reset()
    return list(detect(frame))


def key(b) -> tuple:
    return (int(b.color), tuple(int(v) for v in b.bbox))


def box_rec(b, g) -> dict:
    iou = ed.box_iou(b.bbox, g.bbox)
    return {"color": NAMES[b.color], "box": [int(v) for v in b.bbox], "source": b.source, "flags": sorted(b.flags), "iou": round(iou, 3),
            "on": round(ct.on_share(b.bbox, g.bbox), 3), "bottom_error_px": int(b.bbox[3] - g.bbox[3]), "bottom_tol_px": round(float(ed.bottom_tol_px(g)), 1),
            "strict": bool(b.color == g.color and iou >= ed.IOU_THR and ed.bottom_within_tol(b, g))}


def _plain(v):
    if isinstance(v, (bool, str)) or v is None:
        return v
    if isinstance(v, (int, np.integer)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return round(float(v), 3)
    if isinstance(v, (tuple, list)):
        return [_plain(x) for x in v]
    return str(v)


def detail(g, gts, boxes, fc, spy: Spy, cam, shape) -> dict:
    LD = _ld()
    reg = LD.Region(g, gts, cam, shape)
    passes = []
    for i, p in enumerate(spy.passes):
        body, stripe = reg.shares(p["mask"])
        ents = [{k: _plain(v) for k, v in e.items()} for e in p["log"]
                if ("bbox" in e and LD.on_label(e["bbox"], g)) or ("box" in e and LD.on_label(e["box"], g))]
        passes.append({"i": i, "body": round(body, 3), "stripe": round(stripe, 3), "log": ents,
                       "boxes": [box_rec(b, g) for b in p["boxes"] if ct.is_on(b, g)]})
    cands = []
    for ci, cs in enumerate(spy.cands):
        for c in cs:
            if cn._inside(g.bbox, c.x, c.row):
                cands.append({"call": ci, "color": NAMES[c.color], "x": int(c.x), "row": int(c.row), "strength": round(float(c.strength), 2),
                              "share": round(float(c.share), 2), "painted": int(c.info.get("painted", 0) or 0), "reasons": list(c.info.get("reasons", [])),
                              "box": [round(float(v), 1) for v in c.box]})
    return {"hidden_by_labels": reg.hidden, "stripe_rows": list(reg.stripe_rows), "stripe_px_in_view": reg.n_stripe, "body_px_in_view": reg.n_body,
            "passes": passes, "cands": cands,
            "final": [box_rec(b, g) | {"state": st} for b, st in zip(boxes, fc.boxes) if ct.is_on(b, g)]}


def one(task: tuple) -> dict:
    names, stem = task
    frame = jg.load_frame(stem)                             # refuses anything that is not a train frame
    gts, clean = ct.load_gts([stem])
    gts = gts[stem]
    cam = V._arms().CAM
    out = {"stem": stem, "v": {}}
    for name in names:
        d = _detector(name)
        boxes = clean_boxes(d, frame)
        fc = ct.classify_frame(stem, boxes, gts, clean[stem])
        with Spy() as spy:
            again = clean_boxes(d, frame)
        same = sorted(key(b) for b in again) == sorted(key(b) for b in boxes)
        det_ = {}
        for gi, (g, state) in enumerate(zip(gts, fc.gt)):
            if state != ct.FOUND:
                det_[gi] = detail(g, gts, boxes, fc, spy, cam, frame.shape)
        out["v"][name] = {"fc": fc.to_dict(), "same": same, "n_passes": len(spy.passes), "detail": det_,
                          "boxes": [[int(b.color), *(int(v) for v in b.bbox), b.source] for b in boxes]}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="Current,No-correction,With-correction")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--out", default="find.json")
    ap.add_argument("--only", default="", help="normal: the five normal-light conditions only")
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames; nothing is written")
    a = ap.parse_args()
    names = [n for n in a.versions.split(",") if n]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.only == "normal":
        stems = [s for s in stems if ct.condition_of(s) in NORMAL]
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    truth = jg.load_truth(stems)
    t0 = time.time()
    res = {}
    with Pool(a.jobs, initializer=_init) as pool:
        for r in pool.imap_unordered(one, [(names, s) for s in stems], chunksize=2):
            res[r["stem"]] = r
    barrels = []
    for s in stems:
        cond = ct.condition_of(s)
        for gi, g in enumerate(truth.gts[s]):
            rec = {"stem": s, "gi": gi, "condition": cond, "place": ct.place_of(s), "scene": parse_name(s)["scene"],
                   "light": "normal" if cond in NORMAL else "dim1" if cond in DIM1 else "harsh",
                   "color": NAMES[g.color], "bbox": [int(v) for v in g.bbox], "flags": sorted(g.flags),
                   "placement": list(truth.placements.key[(s, gi)]), "state": {}, "detail": {}}
            for n in names:
                fc = ct.FrameCount.from_dict(res[s]["v"][n]["fc"])
                rec["state"][n] = fc.gt[gi]
                if gi in res[s]["v"][n]["detail"]:
                    rec["detail"][n] = res[s]["v"][n]["detail"][gi]
            barrels.append(rec)
    check = {}
    for n in names:
        counts = {s: ct.FrameCount.from_dict(res[s]["v"][n]["fc"]) for s in stems}
        t = ct.tally(counts, stems, truth.placements)
        scope = [s for s in stems if ct.condition_of(s) not in DIM1]
        ts = ct.tally(counts, scope, truth.placements) if scope else t
        check[n] = {"found": round(t.found_w, 2), "placements": t.placements, "found_in_scope": round(ts.found_w, 2), "frames": len(stems),
                    "frames_in_scope": len(scope), "spy_differs": [s for s in stems if not res[s]["v"][n]["same"]]}
        print(f"{n}: found {t.found_w:.2f} of {t.placements}; in scope {ts.found_w:.2f} on {len(scope)} frames; the spied run differs on "
              f"{len(check[n]['spy_differs'])} of {len(stems)} frames", flush=True)
    print(f"{time.time() - t0:.0f} s")
    if a.limit:
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / a.out).write_text(json.dumps({"versions": names, "check": check, "barrels": barrels,
                                         "boxes": {n: {s: res[s]["v"][n]["boxes"] for s in stems} for n in names}}, indent=0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
