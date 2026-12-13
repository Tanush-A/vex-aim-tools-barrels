#!/usr/bin/env python3
"""L-a step 2 (2026-12-12): the census of the add-only "already there" tests. MEASURING ONLY: no box is changed.

    python census.py [--versions today,R1,C1s,N10S1] [--jobs 3] [--out DIR] [--stems a,b] [--limit N]

Over the clean train photos with lamp brightness 1 left out (231 frames), for each version:

- every new box a later step did not add because it lies on an earlier box (``overlap.blocked``; the record is
  ``overlap.RECORD``), by call site: stage11 (``contrast.add_boxes`` / ``stack.run``), edge (the frame-edge rule),
  stage12, body (``bodytable.propose``), half, gray;
- every stage 11 candidate left alone because its stripe point lies inside an earlier box (``found_already`` in
  ``contrast.contrast_mask``; read here by wrapping that function, its code is not changed).

Each is then set against the labels and the version's final boxes (``counting.classify_frame``, the judge's rule):

- ``loss``: it is on a labelled barrel of its color that ends up MISSED. Letting it in would find that barrel;
- ``duplicate``: it is on a labelled barrel of its color that has its box anyway (a correct drop; let in, it would be a
  second box);
- ``wrong_color``: it is on a labelled barrel of the other color only (a correct drop);
- ``nothing``: it is on no labelled barrel (a correct drop).

and split by the color of the earlier box(es) (other / same / mixed) and by which is nearer (the box whose bottom edge
is lower in the picture stands nearer on the table). Four candidate rules, written down before the census ran, are
counted on the records: A, an other-color box never blocks; B, an other-color box does not block when the two boxes'
barrels stand at least one barrel width (25.5 mm) apart on the table (``geometry.barrel_axis_xy`` of each box's
bottom-middle point); C, an other-color box does not block when the boxes are staggered (the one with the higher
bottom also has the higher top); D, B and C together. A same-color box always blocks, as today. The counts say what
each rule would let in at the FIRST step only; what later steps then do is for the judged run.

Writes census.json (every record) and census.md. Also checks that each version's boxes equal the stored
``results/versions/<name>/boxes.json`` (the plumbing changed no box).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, eval_det as ed, flicker as fk, geometry as geo, judge as jg, overlap as ov  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
NAMES = ("today", "R1", "C1s", "N10S1")
OUT = ROOT / "results" / "2026-12-12_la_overlap"
CN = {1: "orange", 2: "blue"}
KINDS = ("loss", "duplicate", "wrong_color", "nothing")
RULES = ("A", "B", "C", "D")
_D: dict = {}
_SEEN: dict = {}        # bbox -> the colors of every box stages 1-10 returned with it on this frame so far
_SKIPS: list = []


def _init(names):
    import cv2
    cv2.setNumThreads(1)
    for n in names:
        _D[n] = V.make(n)
    orig_detect, orig_cm = det.detect, cn.contrast_mask

    def detect_w(*a, **k):
        out = orig_detect(*a, **k)
        for b in out:
            _SEEN.setdefault(tuple(int(v) for v in b.bbox), set()).add(b.color)
        return out

    def cm_w(*a, **k):
        painted, cands = orig_cm(*a, **k)
        skip = k.get("skip_boxes", a[4] if len(a) > 4 else ())
        caller = sys._getframe(1).f_code.co_name
        for c in cands:
            if "found_already" in c.info.get("reasons", ()):
                inside = [tuple(int(v) for v in b) for b in skip if cn._inside(b, c.x, c.row)]
                _SKIPS.append({"site": "found_already", "caller": caller,
                               "new": (c.color, tuple(int(round(v)) for v in c.box), "candidate", [int(c.x), int(c.row), round(float(c.strength), 3)]),
                               "on": [(sorted(_SEEN.get(b, ())), b) for b in inside]})
        return painted, cands
    det.detect, cn.contrast_mask = detect_w, cm_w


def _run(d, f0):
    if getattr(d, "still", None):
        return list(d.still([f0]))
    if hasattr(d, "reset"):
        d.reset()
    return list(d(f0))


def _one(stem):
    f0 = jg.load_frame(stem)
    out = {}
    for n, d in _D.items():
        _SEEN.clear()
        _SKIPS.clear()
        ov.RECORD = []
        boxes = _run(d, f0)
        drops, ov.RECORD = ov.RECORD, None
        out[n] = {"final": boxes, "drops": drops, "skips": list(_SKIPS)}
    return stem, out


# ---------------------------------------------------------------- the records against the labels

def _clip_box(bbox):
    x0, y0, x1, y1 = bbox
    return (x0, y0, max(x1, x0 + 1), max(y1, y0 + 1))


def target(color, bbox, gts, fc, point=None):
    """(kind, label index, would it be a strict hit, the label's state in the version's final answer)."""
    p = Barrel(color, _clip_box(bbox))

    def on(g):
        return cn._inside(g.bbox, *point) if point is not None else ct.is_on(p, g)
    same = [(ed.box_iou(p.bbox, g.bbox), gi) for gi, g in enumerate(gts) if g.color == color and on(g)]
    if same:
        iou, gi = max(same)
        strict = iou >= ed.IOU_THR and ed.bottom_within_tol(p, gts[gi])
        return ("loss" if fc.gt[gi] == ct.MISSED else "duplicate"), gi, bool(strict), fc.gt[gi]
    other = [(ed.box_iou(p.bbox, g.bbox), gi) for gi, g in enumerate(gts) if g.color != color and on(g)]
    if other:
        gi = max(other)[1]
        return "wrong_color", gi, False, fc.gt[gi]
    return "nothing", None, False, None


def axis(bbox):
    x0, y0, x1, y1 = bbox
    return CAM.barrel_axis_xy((x0 + x1) / 2, float(y1))


def apart_mm(a, b) -> float:
    (ax, ay), (bx, by) = axis(a), axis(b)
    if any(math.isinf(v) for v in (ax, ay, bx, by)):
        return math.inf
    return math.hypot(ax - bx, ay - by)


def staggered(a, b) -> bool:
    return (a[3] - b[3]) * (a[1] - b[1]) > 0


def exempt(rule, nb, ob) -> bool:
    """Would an OTHER-color earlier box ``ob`` no longer block the new box ``nb`` under this candidate rule?"""
    if rule == "A":
        return True
    far = apart_mm(nb, ob) >= geo.BARREL_BULGE_DIAMETER_MM
    if rule == "B":
        return far
    if rule == "C":
        return staggered(nb, ob)
    return far and staggered(nb, ob)


def describe(rec, gts, fc):
    """One record with its class: what it is on, the earlier boxes' colors, who is nearer, what each rule would do."""
    color, bbox = rec["new"][0], rec["new"][1]
    skip = rec["site"] == "found_already"
    point = tuple(rec["new"][3][:2]) if skip else None
    kind, gi, strict, state = target(color, bbox, gts, fc, point)
    blk = []
    for o in rec["on"]:
        oc = (o[0][0] if o[0] else None) if skip else o[0]
        ob = tuple(o[1])
        ok, ogi, _, _ = target(oc, ob, gts, fc) if oc else ("unknown", None, False, None)
        what = "unknown" if not oc else "nothing" if ogi is None else ("a wrong-color box" if ok == "wrong_color" else "the box") + (" of the SAME barrel" if ogi == gi else " of another barrel")
        blk.append({"color": oc, "bbox": ob, "same_color": oc == color, "nearer": "old" if ob[3] > bbox[3] else "new" if ob[3] < bbox[3] else "level",
                    "share": round(ct.on_share(_clip_box(bbox), ob), 2), "apart_mm": round(min(apart_mm(bbox, ob), 9999.0), 1), "staggered": staggered(bbox, ob),
                    "is": what, "source": o[2] if not skip else ""})
    cols = {b["same_color"] for b in blk}
    group = "other" if cols == {False} else "same" if cols == {True} else "mixed"
    near = {b["nearer"] for b in blk if not b["same_color"]} or {b["nearer"] for b in blk}
    return {"site": rec["site"], "caller": rec.get("caller", ""), "color": color, "bbox": tuple(bbox), "source": rec["new"][2], "extra": rec["new"][3],
            "kind": kind, "label": gi, "label_state": state, "strict": strict, "group": group, "nearer": near.pop() if len(near) == 1 else "mixed",
            "blockers": blk, "let_in": {r: group != "mixed" and group == "other" and all(exempt(r, bbox, b["bbox"]) for b in blk) for r in RULES}}


def key_of(stem, d):
    """What makes two records one thing: the barrel it is on, else its place (a box re-proposed by a later step)."""
    return (stem, d["color"], d["label"]) if d["label"] is not None else (stem, d["color"], tuple(v // 8 for v in d["bbox"]))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default=",".join(NAMES))
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--stems", default="")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    names = a.versions.split(",")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    ng = fk.load_margins().not_gated
    stems = sorted(s for s in jg.train_frames()[cnd.ORDINARY] if fk.is_gated(s, ng))
    if a.stems:
        stems = [s for s in stems if s in set(a.stems.split(","))]
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    truth = jg.load_truth(stems)
    runs: dict = {}
    with Pool(a.jobs, initializer=_init, initargs=(names,)) as pool:
        for stem, res in pool.imap_unordered(_one, stems, chunksize=2):
            runs[stem] = res
    rows: dict = {n: [] for n in names}
    same_as_stored = {}
    for n in names:
        sp = ROOT / "results" / "versions" / n / "boxes.json"
        stored = json.loads(sp.read_text()) if sp.exists() else None
        diff = []
        for s in stems:
            r = runs[s][n]
            fc = ct.classify_frame(s, r["final"], truth.gts[s], truth.clean[s])
            if stored is not None and s in stored and [(c, list(b)) for c, b, _ in stored[s]] != [(b.color, [int(v) for v in b.bbox]) for b in r["final"]]:
                diff.append(s)
            for rec in r["drops"] + r["skips"]:
                rows[n].append({"stem": s, "place": ct.place_of(s)} | describe(rec, truth.gts[s], fc))
        same_as_stored[n] = None if stored is None else {"frames": len([s for s in stems if s in stored]), "different": diff}
    (out / "census.json").write_text(json.dumps({"versions": names, "frames": len(stems), "same_as_stored": same_as_stored, "records": rows}, indent=0))

    L = [f"# L-a census: what the add-only \"already there\" tests drop ({len(stems)} clean train photos, brightness 1 out)", "",
         "Measuring only. `census.py`; every record in `census.json`. Kinds: **loss** = on a labelled barrel of its color that ends up missed; "
         "**duplicate** = on a barrel of its color that has its box anyway; **wrong_color** = on a barrel of the other color only; **nothing** = on no barrel. "
         "Earlier box: other / same color as the new box (mixed = it lies on boxes of both colors). Nearer = whose bottom edge is lower in the picture.", ""]
    for n in names:
        st = same_as_stored[n]
        L.append(f"- `{n}`: boxes equal to the stored `results/versions/{n}/boxes.json` on " + ("(no stored file)" if st is None else f"{st['frames'] - len(st['different'])} of {st['frames']} frames" + (f"; DIFFERENT: {st['different']}" if st["different"] else "")))
    L.append("")
    for n in names:
        R = rows[n]
        drops = [d for d in R if d["site"] != "found_already"]
        skips = [d for d in R if d["site"] == "found_already"]
        L += [f"## {n}", "", f"Boxes not added: {len(drops)} records. Stage 11 candidates left alone (`found_already`): {len(skips)} records.", "",
              "### By call site and color of the earlier box (records)", "", "| site | earlier box | " + " | ".join(KINDS) + " |", "|---|---|" + "---:|" * len(KINDS)]
        c = Counter((d["site"], d["group"], d["kind"]) for d in R)
        for site, grp in sorted({(d["site"], d["group"]) for d in R}):
            L.append(f"| {site} | {grp} | " + " | ".join(str(c[(site, grp, k)]) for k in KINDS) + " |")
        L += ["", "### Earlier box of the OTHER color, by who is nearer (records)", "", "| site | nearer | " + " | ".join(KINDS) + " |", "|---|---|" + "---:|" * len(KINDS)]
        c = Counter((d["site"], d["nearer"], d["kind"]) for d in R if d["group"] == "other")
        for site, nr in sorted({(d["site"], d["nearer"]) for d in R if d["group"] == "other"}):
            L.append(f"| {site} | {nr} | " + " | ".join(str(c[(site, nr, k)]) for k in KINDS) + " |")
        L += ["", "### What each candidate rule would let in (each barrel or place once)", "", "| part | rule | " + " | ".join(KINDS) + " |", "|---|---|" + "---:|" * len(KINDS)]
        for part, recs in (("boxes not added", drops), ("stage 11 candidates", skips)):
            for r in RULES:
                seen = {}
                for d in recs:
                    if d["let_in"][r]:
                        seen.setdefault(key_of(d["stem"], d), d["kind"])
                cc = Counter(seen.values())
                L.append(f"| {part} | {r} | " + " | ".join(str(cc[k]) for k in KINDS) + " |")
        losses = {}
        for d in R:
            if d["kind"] == "loss":
                losses.setdefault(key_of(d["stem"], d), []).append(d)
        L += ["", f"### Every loss ({len(losses)} barrels)", "", "| frame | barrel | site(s) | earlier box | nearer | a strict hit? | let in by | the earlier box is |", "|---|---|---|---|---|---|---|---|"]
        for (s, col, gi), ds in sorted(losses.items(), key=lambda kv: (kv[0][0], str(kv[0][2]))):
            d = ds[0]
            L.append(f"| {s} | {CN[col]} #{gi} | {', '.join(dict.fromkeys(x['site'] for x in ds))} | {'; '.join(dict.fromkeys(x['group'] for x in ds))} | {d['nearer']} | "
                     f"{'yes' if any(x['strict'] for x in ds) else 'no'} | {''.join(r for r in RULES if any(x['let_in'][r] for x in ds)) or '-'} | "
                     f"{'; '.join(dict.fromkeys(str(CN.get(b['color'], '?')) + ' ' + b['is'] + ' (' + str(b['share']) + ', ' + str(b['apart_mm']) + ' mm)' for x in ds for b in x['blockers']))} |")
        risk = {}
        for d in R:
            if d["kind"] != "loss" and d["group"] == "other":
                risk.setdefault(key_of(d["stem"], d), []).append(d)
        L += ["", f"### Every correct drop with an earlier box of the other color only ({len(risk)}): what a color rule could let in wrongly", "",
              "| frame | new | kind | site(s) | nearer | let in by | the earlier box is |", "|---|---|---|---|---|---|---|"]
        for (s, col, _), ds in sorted(risk.items(), key=lambda kv: (kv[0][0], str(kv[0][2]))):
            d = ds[0]
            L.append(f"| {s} | {CN[col]} {d['bbox']} | {d['kind']} | {', '.join(dict.fromkeys(x['site'] for x in ds))} | {d['nearer']} | "
                     f"{''.join(r for r in RULES if any(x['let_in'][r] for x in ds)) or '-'} | "
                     f"{'; '.join(dict.fromkeys(str(CN.get(b['color'], '?')) + ' ' + b['is'] + ' (' + str(b['share']) + ', ' + str(b['apart_mm']) + ' mm)' for x in ds for b in x['blockers']))} |")
        L.append("")
    (out / "census.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
