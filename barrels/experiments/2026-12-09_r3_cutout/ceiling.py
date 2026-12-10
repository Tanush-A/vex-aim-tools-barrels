"""Before designing (R3, 2026-12-09): what could a stripe-first cut reach at most, and where could it go wrong?

A stage-11 candidate (``contrast.find``: a band bluer or redder than the body above and below it, at the size its row
predicts) that passes ``contrast.measure`` is a stripe seen in the PHOTO; its predicted box is the outline of the barrel
that stripe belongs to. Per train frame (brightness 1 left out) and version:

- every true barrel: found / box off / missed by the version, and whether a candidate of its color has its stripe point
  inside the true box (passing ``measure``, or refused and why);
- every passing candidate that is on no true barrel of its color (an outline on nothing: where a cut could add a stray box).

    python ceiling.py today,R1,N10S1 [--jobs 4]
Writes results/2026-12-09_r3_cutout/ceiling.json and prints the tables. Measuring only: nothing is chosen here."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

A = V._arms()
from barrels import contrast as cn, counting as ct, judge as jg  # noqa: E402

OUT = HERE.parents[1] / "results" / "2026-12-09_r3_cutout"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
CFG = cn.ContrastConfig()
_D: dict = {}


def _init(names):
    global _D
    _D = {n: V.make(n) for n in names}


def outlines(frame):
    """Every stage-11 candidate of the frame, measured (no found box is skipped)."""
    resp = cn.respond(frame.rgb, A.CAM, CFG)
    cands = cn.find(frame.rgb, A.CAM, CFG, resp=resp)
    feat = cn.features(frame.rgb, CFG.feat_offset, CFG.bright) if cands else None
    for c in cands:
        cn.measure(c, resp, feat, CFG)
    return cands


def work(stem):
    f = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    cands = outlines(f)
    cl = [{"color": c.color, "x": c.x, "row": c.row, "strength": round(c.strength, 2), "box": [round(v, 1) for v in c.box],
           "reasons": list(c.info.get("reasons", [])),
           "gt": next((i for i, g in enumerate(gts) if g.color == c.color and cn._inside(g.bbox, c.x, c.row)), None),
           "gt_other": next((i for i, g in enumerate(gts) if g.color != c.color and cn._inside(g.bbox, c.x, c.row)), None)} for c in cands]
    out = {"stem": stem, "n_gt": len(gts), "clean_empty": bool(not gts and clean), "cands": cl, "ver": {}}
    for n, d in _D.items():
        fc = ct.classify_frame(stem, list(d(f)), gts, clean)
        out["ver"][n] = {"gt": list(fc.gt), "extra": fc.extra}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("versions")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    names = a.versions.split(",")
    stems = [s for s in sorted(jg.train_frames()["ordinary"]) if not any(d in s for d in DIM1)]
    with Pool(a.jobs, initializer=_init, initargs=(names,)) as p:
        rows = p.map(work, stems, chunksize=2)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ceiling.json").write_text(json.dumps(rows))
    place = lambda s: "_".join(s.split("_")[1:3])
    for n in names:
        tab = Counter()
        lst = []
        for r in rows:
            for gi, st in enumerate(r["ver"][n]["gt"]):
                cs = [c for c in r["cands"] if c["gt"] == gi]
                k = "outline passes" if any(not c["reasons"] for c in cs) else ("candidate refused" if cs else "no candidate")
                tab[(st, k)] += 1
                if st != ct.FOUND and cs:
                    lst.append((r["stem"], gi, st, k, [c["reasons"] for c in cs]))
        print(f"\n== {n}: true barrels by the version's result and the photo stripe at them ({len(stems)} frames)")
        sts = sorted({k[0] for k in tab})
        print(f"{'':10s}" + "".join(f"{k:>20s}" for k in ("outline passes", "candidate refused", "no candidate")))
        for st in sts:
            print(f"{st:10s}" + "".join(f"{tab[(st, k)]:>20d}" for k in ("outline passes", "candidate refused", "no candidate")))
        print("not found, with a candidate at them:")
        for stem, gi, st, k, rs in lst:
            print(f"  {stem[5:]:34s} barrel {gi} {st:7s} {k:18s} {rs}")
    stray = [(r["stem"], c) for r in rows for c in r["cands"] if not c["reasons"] and c["gt"] is None]
    print(f"\n== passing outlines on no true barrel of their color: {len(stray)} (on a barrel of the other color: {sum(1 for _, c in stray if c['gt_other'] is not None)})")
    print("by place:", dict(Counter(place(s) for s, _ in stray)))
    for s, c in stray:
        print(f"  {s[5:]:34s} c{c['color']} x {c['x']} row {c['row']} strength {c['strength']} {'ON THE OTHER COLOR' if c['gt_other'] is not None else ''}")
    n_pass = sum(1 for r in rows for c in r["cands"] if not c["reasons"])
    print(f"\ncandidates: {sum(len(r['cands']) for r in rows)}, passing: {n_pass}; on clean empty frames: {sum(1 for r in rows if r['clean_empty'] for c in r['cands'] if not c['reasons'])}")


if __name__ == "__main__":
    main()
