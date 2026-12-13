#!/usr/bin/env python3
"""Step 1 of L-b (measuring only, no detector changed): every connected clump of stage 12's paint, with what it ends as.

Replays exactly what ``check.py``'s flicker step replays (the census of 2026-12-10_c1s_strays: the photo, then 10
re-shots in order; a version that keeps frames is reset at every photo) on the gated train frames. The version runs
with ``"s12_solid": {}`` in its spec: the hook that measures, with an empty rule (every clump kept), so the boxes are
the version's own (checked: the stray counts must equal the stored flicker run's).

    python clumps.py C1s N10S1 [--noise cal] [--jobs 3] [--cache DIR]

Per frame and run it keeps: the final boxes with their state (``counting.classify_frame``); the boxes stage 12 added
and the ones its guard refused, each with the new paint inside it; and one row per clump (``solid.clump_table``) with
its fate:

- ``A``  in a stage 12 box that is on a labelled barrel (found or box off): a barrel only stage 12 finds;
- ``B``  in a stage 12 box on no barrel: a stray box;
- ``C``  in a stage 12 box that is a second box or the wrong color on a barrel;
- ``R``  in a box stage 12's guard refused;
- ``G``  in no stage 12 box, on a labelled barrel that has a box anyway;
- ``M``  in no stage 12 box, on a labelled barrel that is missed;
- ``X``  in no box and on no barrel (rows kept for 4 pixels and more; smaller ones only counted).

"In" = at least half of the clump's pixels inside the box. Writes results/2026-12-12_lb_specks/clumps_<noise>/<name>.json.
``--cache DIR`` also keeps, per frame and run, what stage 12 started from (the masks and boxes), so ``whatif.py`` can
re-run stage 12 alone with a rule.
"""
from __future__ import annotations

import argparse
import json
import pickle
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, flicker as fk, judge as jg  # noqa: E402
from barrels.io import OTHER  # noqa: E402

OUT = ROOT / "results" / "2026-12-12_lb_specks"
CODE = {ct.FOUND: "F", ct.OFF: "O", ct.MISSED: "M", ct.WRONG: "W", ct.SECOND: "S", ct.NOTHING: "N"}
FATE = {"F": "A", "O": "A", "N": "B", "S": "C", "W": "C"}
COLS = ("area", "x0", "y0", "x1", "y1", "n_orange", "core", "hull", "area_u", "core_u", "W", "H", "S")
SMALL = 4                       # a clump on nothing with fewer pixels is only counted
_W: dict = {}


def measuring_spec(name: str) -> dict:
    return {**V.spec(name), "s12_solid": {}}


def _init(name, noise, cache):
    import cv2
    cv2.setNumThreads(1)
    _W.update(d=V.make(measuring_spec(name)), noise=noise, name=name, cache=cache, solid=V._arms()._solid())


def pack(a: np.ndarray) -> tuple:
    return a.shape, a.dtype.str, zlib.compress(np.ascontiguousarray(a).tobytes(), 1)


def unpack(p: tuple) -> np.ndarray:
    return np.frombuffer(zlib.decompress(p[2]), dtype=p[1]).reshape(p[0]).copy()


def crc(frame) -> int:
    return zlib.crc32(np.ascontiguousarray(frame.bgr).tobytes())


def _inside(lab: np.ndarray, bbox, n: int) -> np.ndarray:
    """Per clump, its pixels inside the box."""
    h, w = lab.shape
    x0, y0, x1, y1 = (int(v) for v in bbox)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
    if x1 <= x0 or y1 <= y0:
        return np.zeros(n, np.int64)
    return np.bincount(lab[y0:y1, x0:x1].ravel(), minlength=n)


def describe(boxes, c, G, rec) -> tuple[dict, dict | None]:
    """(the run's record, what the cache keeps or None)."""
    out = {"boxes": [[b.color, list(b.bbox), b.source, CODE[s]] for b, s in zip(boxes, c.boxes)],
           "gt": [[g.color, list(g.bbox), CODE[s]] for g, s in zip(G, c.gt)], "calls": len(rec)}
    if len(rec) != 1 or rec[0]["seen"] is None:
        return out, None                    # stage 12 did not run, or had nothing to paint with (no box, no reference)
    seen, res, base = rec[0]["seen"], rec[0]["res"], rec[0]["base"]
    lab, t = seen["lab"], seen["table"]
    n = len(t["area"])
    mask = res.mask if res.mask is not None else base.painted
    state = {(tuple(b.bbox), b.color): CODE[s] for b, s in zip(boxes, c.boxes) if b.source == "stage12"}
    rects = []                              # (kind, fate, bbox, extra)
    for a in res.added:
        st = state.get((tuple(a.bbox), a.color), "?")
        rects.append(("added", FATE.get(st, "?"), a.bbox, {"color": a.color, "state": st}))
    for bb, why in res.info.get("refused", []):
        rects.append(("refused", "R", bb, {"why": why}))
    for g, s in zip(G, c.gt):
        rects.append(("gt", "M" if s == ct.MISSED else "G", g.bbox, {}))
    fate = np.full(n, "X", dtype="<U1")
    ref = np.full(n, -1, np.int64)
    best = np.zeros(n, np.int64)
    order = {"added": 0, "refused": 1, "gt": 2}
    done = np.zeros(n, bool)
    s12_boxes = []
    for kind in ("added", "refused", "gt"):
        hit_any = np.zeros(n, bool)
        for i, (k, f, bb, extra) in enumerate(rects):
            if k != kind:
                continue
            ins = _inside(lab, bb, n)
            if kind != "gt":
                x0, y0, x1, y1 = bb
                area = max(1, (x1 - x0) * (y1 - y0))
                hh, ww = mask.shape
                sub = mask[max(0, y0):min(hh, y1), max(0, x0):min(ww, x1)]
                ids = np.flatnonzero(ins[1:]) + 1
                s12_boxes.append({"kind": kind, "fate": f, "bbox": [int(v) for v in bb], **extra, "n_new": int(ins[1:].sum()),
                                  "fill_new": round(float(ins[1:].sum()) / area, 4), "fill_all": round(float((sub != OTHER).sum()) / area, 4),
                                  "clumps": [[int(j), int(ins[j])] for j in ids]})
            hit = (~done) & (2 * ins >= t["area"]) & (t["area"] > 0) & (ins > best)
            fate[hit], ref[hit], best[hit] = f, i, ins[hit]
            hit_any |= hit
        done |= hit_any
        best[:] = 0
    rows = []
    small = {}
    for j in range(1, n):
        if fate[j] == "X" and t["area"][j] < SMALL:
            small[int(t["area"][j])] = small.get(int(t["area"][j]), 0) + 1
            continue
        rows.append([j, str(fate[j]), int(ref[j])] + [round(float(t[k][j]), 2) for k in COLS])
    out.update(painted=int(t["area"].sum()), n_clumps=n - 1, s12=s12_boxes, clumps=rows, small=small,
               rects=[[k, f, [int(v) for v in bb]] for k, f, bb, _ in rects])
    keep = {"crc": crc(rec[0]["frame"]), "mask0": pack(base.mask0), "painted": pack(base.painted), "boxes": list(base.boxes),
            "boxes10": list(base.boxes10), "cfg": rec[0]["cfg"], "det_cfg": rec[0]["det_cfg"], "final": list(boxes)}
    return out, keep


def one(stem: str) -> dict:
    d, S = _W["d"], _W["solid"]
    if getattr(d, "reset", None):
        d.reset()
    f0 = jg.load_frame(stem)
    frames = [f0] + [fk.reshot(f0, s, stem, _W["noise"]) for s in fk.SEEDS]
    gts, clean = ct.load_gts([stem])
    G = gts[stem]
    runs, per_run, cache = [], [], {}
    for r, f in enumerate(frames):
        S.RECORD = rec = []
        boxes = list(d(f))
        S.RECORD = None
        c = ct.classify_frame(stem, boxes, G, clean[stem])
        per_run.append([b for b, s in zip(boxes, c.boxes) if s == ct.NOTHING])
        out, keep = describe(boxes, c, G, rec)
        runs.append(out)
        if keep is not None:
            cache[r] = keep
    if getattr(d, "reset", None):
        d.reset()
    if _W["cache"]:
        p = Path(_W["cache"]) / f"{_W['name']}_{_W['noise']}"
        p.mkdir(parents=True, exist_ok=True)
        (p / f"{stem}.pkl").write_bytes(pickle.dumps(cache))
    return {"stem": stem, "n": len(frames), "runs": runs, "check": fk.stray_runs(per_run)}


def stored_path(name: str, noise: str) -> Path:
    if noise == "cal":
        return ROOT / "results" / "2026-12-09_noise_calib" / "versions_cal" / name / "flicker.json"
    p = ROOT / "results" / "2026-12-09_noise_calib" / "versions_old" / name / "flicker.json"     # the old-noise runs of 2026-12-09
    return p if p.exists() else ROOT / "results" / "versions" / name / "flicker.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--cache", default=None)
    ap.add_argument("--limit", type=int, default=0, help="smoke test: about this many frames")
    ap.add_argument("--stems", nargs="*", default=None)
    a = ap.parse_args()
    stems = [s for s in fk.gate_stems() if fk.is_gated(s)]
    if a.stems:
        stems = [s for s in stems if s in set(a.stems)]
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    out = OUT / (f"clumps_{a.noise}" + ("_smoke" if a.limit or a.stems else ""))
    out.mkdir(parents=True, exist_ok=True)
    for name in a.names:
        with Pool(a.jobs, initializer=_init, initargs=(name, a.noise, a.cache)) as pool:
            recs = {r["stem"]: r for r in pool.imap_unordered(one, stems, chunksize=2)}
        recs = {s: recs[s] for s in stems}
        sp = stored_path(name, a.noise)
        same = None
        js = json.loads(sp.read_text()) if sp.exists() else {}
        fr = js["snapshot"]["frames"] if "snapshot" in js else js.get("frames")     # a run stored before the flicker gate has neither: no check
        if fr is not None:
            st = {r["stem"]: sorted(r["strays"]) for r in fr}
            diff = [s for s in stems if sorted(recs[s]["check"]) != st.get(s)]
            same = not diff
            print(f"{name}: stray counts equal the stored run on {len(stems) - len(diff)} of {len(stems)} frames; differ: {diff[:10]}")
        calls = sorted({r["calls"] for rec in recs.values() for r in rec["runs"]})
        print(f"{name} ({a.noise}): stage 12 calls per frame {calls}; frames {len(stems)}")
        (out / f"{name}.json").write_text(json.dumps({"name": name, "noise": a.noise, "same_as_stored": same, "cols": list(COLS), "frames": recs}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
