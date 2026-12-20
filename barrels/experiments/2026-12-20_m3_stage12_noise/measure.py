#!/usr/bin/env python3
"""Step 1 of M3 (measuring only, no detector changed): every pixel stage 12 paints, with its distance to the barrel's
color in stage 12's own units and in noise units, and what the pixel ends as.

The version runs with ``"s12_noise": {}`` in its spec: the hook that measures, with an empty rule (every pixel kept),
so the boxes are the version's own (checked in ``--mode flicker``: the stray counts must equal the stored flicker run's).

    python measure.py No-correction With-correction --noise cal --mode flicker --cache DIR [--jobs 3]

``--mode flicker`` replays what ``check.py``'s flicker step replays (the census of 2026-12-10_c1s_strays): the photo,
then 10 re-shots in order, the version's still camera remembering the frames before; the gated train frames (brightness
1 left out). ``--mode judge`` replays the judge's noise copies: the photo, then seeds 1 to 6, each a fresh still scene
of three re-shots (``check.py``'s ``_one``), on every ordinary train frame or on ``--places``.

Per frame and run it keeps, under DIR/<name>_<noise>_<mode>/:

- ``<stem>.npz``: one row per pixel of stage 12's paint before any rule (``noise12.measure``): run, color, row, column,
  brightness, distance / limit, noise sd / limit, the distance from the reference in noise units, whether the pixel
  is still painted after the version's own rules, and its fate:
    ``A`` on a barrel that only a stage 12 box finds (inside that barrel's label or that box);
    ``G`` on a labelled barrel found anyway (by a box of another step);
    ``M`` on a labelled barrel that is missed;
    ``B`` in a stage 12 box on no barrel (a stray box);
    ``C`` in a stage 12 box that is a second box or the wrong color on a barrel;
    ``R`` in a box stage 12's guard refused;
    ``X`` nothing: in no stage 12 box and on no barrel.
- ``<stem>.pkl``: what stage 12 started from in each run (the masks and boxes), so ``whatif.py`` can run stage 12 alone
  again with a rule;
- ``_runs.json``: per frame and run, the boxes with their state, the scene kind read from the picture, d and the limit.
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

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg  # noqa: E402

CODE = {ct.FOUND: "F", ct.OFF: "O", ct.MISSED: "M", ct.WRONG: "W", ct.SECOND: "S", ct.NOTHING: "N"}
FATES = "XABCRGM"
JUDGE_SEEDS = (1, 2, 3, 4, 5, 6)
STORED = ROOT / "results" / "2026-12-13_c2"       # the bases' stored full checks (versions_old/, versions_cal/)
_W: dict = {}


def real_name(name: str) -> str:
    return V.load()[name].get("alias", name)


def measuring_spec(name: str) -> dict:
    sp = dict(V.spec(name))
    assert sp.get("stack") and sp["stack"][2], f"{name} has no stage 12"
    sp["s12_noise"] = sp.get("s12_noise") or {}     # a version that has the rule keeps it: the rows are then its paint before the rule
    return sp


def _init(name, noise, mode, out):
    import cv2
    cv2.setNumThreads(1)
    _W.update(d=V.make(measuring_spec(name)), noise=noise, mode=mode, out=Path(out), N=V._arms()._noise12())


def pack(a: np.ndarray) -> tuple:
    return a.shape, a.dtype.str, zlib.compress(np.ascontiguousarray(a).tobytes(), 1)


def unpack(p: tuple) -> np.ndarray:
    return np.frombuffer(zlib.decompress(p[2]), dtype=p[1]).reshape(p[0]).copy()


def crc(frame) -> int:
    return zlib.crc32(np.ascontiguousarray(frame.bgr).tobytes())


def feeds(f0, stem: str, mode: str, noise: str, k: int) -> list[list]:
    """Per run, the frames the camera gives, oldest first. flicker: one frame a run, the version remembers the runs
    before. judge: every run is a fresh still scene (``check.py``'s ``_one``)."""
    if mode == "flicker":
        return [[f0]] + [[fk.reshot(f0, s, stem, noise)] for s in fk.SEEDS]
    return [[f0]] + [[fk.reshot(f0, 1000 * j + s, stem, noise) for j in range(k - 1, 0, -1)] + [fk.reshot(f0, s, stem, noise)] for s in JUDGE_SEEDS]


def _in(ys, xs, bbox) -> np.ndarray:
    x0, y0, x1, y1 = bbox
    return (xs >= x0) & (xs < x1) & (ys >= y0) & (ys < y1)


def describe(boxes, c, G, rec) -> tuple[dict, dict | None, dict | None]:
    """(the run's record, the pixel rows or None, what the cache keeps or None)."""
    gi_of = {}                                  # index of a stage 12 box in ``boxes`` -> the labelled barrel it is the box of
    for j, (b, s) in enumerate(zip(boxes, c.boxes)):
        if b.source == "stage12" and s in (ct.FOUND, ct.OFF):
            on = [(ct.on_share(b.bbox, g.bbox), i) for i, g in enumerate(G) if g.color == b.color and c.gt[i] == s and ct.is_on(b, g)]
            if on:
                gi_of[j] = max(on)[1]
    by12 = set(gi_of.values())
    out = {"boxes": [[int(b.color), [int(v) for v in b.bbox], b.source, CODE[s]] for b, s in zip(boxes, c.boxes)],
           "gt": [[int(g.color), [int(v) for v in g.bbox], CODE[s], i in by12] for i, (g, s) in enumerate(zip(G, c.gt))],
           "found": c.n_gt(ct.FOUND), "calls": len(rec)}
    if not rec or rec[-1]["seen"] is None:
        return out, None, None                  # stage 12 did not run, or had nothing to paint with (no box, no reference)
    seen, res, base = rec[-1]["seen"], rec[-1]["res"], rec[-1]["base"]
    m = seen["m"]
    ys, xs = m["ys"], m["xs"]
    n = len(ys)
    fate = np.zeros(n, np.uint8)
    obj = np.full(n, -1, np.int16)
    for i, (g, s) in enumerate(zip(G, c.gt)):   # missed first, then found anyway, then stage 12's own: the later wins
        if s == ct.MISSED:
            h = _in(ys, xs, g.bbox)
            fate[h], obj[h] = FATES.index("M"), i
    for i, (g, s) in enumerate(zip(G, c.gt)):
        if s != ct.MISSED and i not in by12:
            h = _in(ys, xs, g.bbox)
            fate[h], obj[h] = FATES.index("G"), i
    for i, (g, s) in enumerate(zip(G, c.gt)):
        if i in by12:
            h = _in(ys, xs, g.bbox)
            fate[h], obj[h] = FATES.index("A"), i
    free = lambda: (fate == 0) | (fate == FATES.index("R"))     # noqa: E731
    for i, (bb, why) in enumerate(res.info.get("refused", [])):
        h = _in(ys, xs, bb) & (fate == 0)
        fate[h], obj[h] = FATES.index("R"), i
    added = []
    for j, (b, s) in enumerate(zip(boxes, c.boxes)):
        if b.source != "stage12":
            continue
        inside = _in(ys, xs, b.bbox)
        code = "A" if j in gi_of else "B" if s == ct.NOTHING else "C"
        h = inside & free()
        fate[h], obj[h] = FATES.index(code), (gi_of[j] if j in gi_of else j)
        added.append({"box": j, "bbox": [int(v) for v in b.bbox], "color": int(b.color), "state": CODE[s], "gi": gi_of.get(j), "n_raw": int(inside.sum())})
    final = res.new_paint[ys, xs] if res.new_paint is not None else np.zeros(n, bool)
    lim = m["limit"]
    out.update(kind=m["kind"], d=round(float(res.info.get("_d", 0.0)), 4), limit=round(lim, 4), refs=res.info.get("refs"), n_raw=n, n_final=int(final.sum()),
               s12=added, refused=[[[int(v) for v in bb], why] for bb, why in res.info.get("refused", [])], flood=res.info.get("flood"))
    pix = {"color": m["color"].astype(np.uint8), "y": ys.astype(np.int16), "x": xs.astype(np.int16), "v": m["v"].astype(np.uint8),
           "ratio": (m["dist"] / lim).astype(np.float32), "sdr": (m["sd"] / lim).astype(np.float32), "z_ref": m["z_ref"].astype(np.float32),
           "levels": m["levels"].astype(np.float32), "zbg": np.minimum(m["z_bg"], 1e6).astype(np.float32), "final": final.astype(bool),
           "fate": fate, "obj": obj}
    keep = {"crc": crc(rec[-1]["frame"]), "mask0": pack(base.mask0), "painted": pack(base.painted), "boxes": list(base.boxes),
            "boxes10": list(base.boxes10), "cfg": rec[-1]["cfg"], "det_cfg": rec[-1]["det_cfg"], "final": list(boxes)}
    return out, pix, keep


def one(stem: str) -> dict:
    d, N, mode = _W["d"], _W["N"], _W["mode"]
    f0 = jg.load_frame(stem)
    gts, clean = ct.load_gts([stem])
    G = gts[stem]
    if getattr(d, "reset", None):
        d.reset()
    runs, per_run, cache, rows = [], [], {}, []
    for r, feed in enumerate(feeds(f0, stem, mode, _W["noise"], getattr(d, "k", 1))):
        N.RECORD = rec = []
        if mode == "judge":
            boxes = list(d.still(feed)) if getattr(d, "still", None) else list(d(feed[-1]))
        else:
            boxes = list(d(feed[0]))
        N.RECORD = None
        c = ct.classify_frame(stem, boxes, G, clean[stem])
        per_run.append([b for b, s in zip(boxes, c.boxes) if s == ct.NOTHING])
        out, pix, keep = describe(boxes, c, G, rec)
        runs.append(out)
        if pix is not None:
            pix["run"] = np.full(len(pix["fate"]), r, np.uint8)
            rows.append(pix)
            cache[r] = keep
    if getattr(d, "reset", None):
        d.reset()
    if rows:
        np.savez_compressed(_W["out"] / f"{stem}.npz", **{k: np.concatenate([p[k] for p in rows]) for k in rows[0]})
    (_W["out"] / f"{stem}.pkl").write_bytes(pickle.dumps(cache))
    return {"stem": stem, "n": len(runs), "clean": bool(clean[stem]), "runs": runs, "check": fk.stray_runs(per_run)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--mode", choices=("flicker", "judge"), default="flicker")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--cache", required=True)
    ap.add_argument("--places", nargs="*", default=None, help="only these places (data/conditions.json names)")
    ap.add_argument("--empty", action="store_true", help="with --places: also every empty train frame")
    ap.add_argument("--stems", nargs="*", default=None)
    ap.add_argument("--limit", type=int, default=0, help="smoke test: about this many frames")
    ap.add_argument("--stored", default=str(STORED), help="folder with versions_<noise>/<name>/flicker.json to check the stray counts against")
    a = ap.parse_args()
    if a.mode == "flicker":
        stems = [s for s in fk.gate_stems() if fk.is_gated(s)]
    else:
        stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.places is not None:
        gts, _ = ct.load_gts(stems)
        stems = [s for s in stems if ct.place_of(s) in set(a.places) or (a.empty and not gts[s])]
    if a.stems:
        stems = [s for s in stems if s in set(a.stems) or s.replace("4A8B_", "") in set(a.stems)]
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    for name in a.names:
        out = Path(a.cache) / f"{name}_{a.noise}_{a.mode}"
        out.mkdir(parents=True, exist_ok=True)
        with Pool(a.jobs, initializer=_init, initargs=(name, a.noise, a.mode, str(out))) as pool:
            recs = {r["stem"]: r for r in pool.imap_unordered(one, stems, chunksize=2)}
        recs = {s: recs[s] for s in stems}
        same = None
        sp = Path(a.stored) / f"versions_{a.noise}" / real_name(name) / "flicker.json"
        sp = sp if sp.exists() else Path(a.stored) / f"versions_{a.noise}" / name / "flicker.json"
        if a.mode == "flicker" and sp.exists():
            js = json.loads(sp.read_text())
            fr = js["snapshot"]["frames"] if "snapshot" in js else js["frames"]
            st = {r["stem"]: sorted(r["strays"]) for r in fr}
            diff = [s for s in stems if sorted(recs[s]["check"]) != st.get(s)]
            same = not diff
            print(f"{name} ({a.noise}): stray counts equal the stored run on {len(stems) - len(diff)} of {len(stems)} frames; differ: {diff[:10]}")
        blink = sum(1 for r in recs.values() for n in r["check"] if n < r["n"])
        px = sum(run.get("n_raw", 0) for r in recs.values() for run in r["runs"])
        print(f"{name} ({a.noise}, {a.mode}): {len(stems)} frames; stray boxes that come and go {blink}; pixels stage 12 paints, all runs {px}")
        (out / "_runs.json").write_text(json.dumps({"name": name, "noise": a.noise, "mode": a.mode, "same_as_stored": same, "frames": recs}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
