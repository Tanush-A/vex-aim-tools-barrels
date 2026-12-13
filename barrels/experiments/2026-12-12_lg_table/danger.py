#!/usr/bin/env python3
"""Step 2c of L-g (PREREG.md): does the table reading predict where wider color windows are dangerous? Measuring only.

    python experiments/2026-12-12_lg_table/danger.py [--jobs 3] [--limit N]

Six detectors per train frame (``lg.families``: core / patch / wide in family N and family C), the pixels the wide
windows add off a barrel, and the table reading the switch would have (``tablerow.read`` with the boxes of stages 1 to
10 on the fixed colors, on the picture the family's color step reads). Writes results/2026-12-12_lg_table/danger.json
and danger.md. Train frames only. Brightness 1 is shown apart and is in no total.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lg  # noqa: E402
from lg import CAM, OUT, V  # noqa: E402

from barrels import conditions as cnd, counting as ct, detector as det, judge as jg, pipeline as pl, tablerow as tr  # noqa: E402
from barrels.io import OTHER  # noqa: E402

_G: dict = {}
NEAR = ("in_wide", "S", "hue_gap")
DANGER = ("px_wide", "px_patch", "box_patch", "box_wide")


def _init(gts, clean):
    import cv2
    cv2.setNumThreads(1)
    _G.update(gts=gts, clean=clean, det={k: V.make(sp) for k, sp in lg.families().items()})


def one(stem: str) -> dict:
    fr = jg.load_frame(stem)
    gts, clean = _G["gts"][stem], _G["clean"][stem]
    row = {"stem": stem, "n_gt": len(gts), "clean": bool(clean), "det": {}, "fam": {}}
    for k, d in _G["det"].items():
        boxes = d(fr)
        c = ct.classify_frame(stem, boxes, gts, clean)
        row["det"][k] = {"found": c.n_gt(ct.FOUND), "on": c.n_gt(ct.FOUND) + c.n_gt(ct.OFF), "extra": int(c.extra),
                         "boxes": [[int(b.color), [int(v) for v in b.bbox], b.source] for b in boxes]}
    m, mw = lg.core_model(), lg.wide_model()
    off = lg.off_barrel(fr.shape, gts)
    colorx = lg.arms().colorx
    for fam, pic in (("C", fr), ("N", lg.corrected(fr))):
        core, wide = pl.segment(pic, m)[0], pl.segment(pic, mw)[0]
        patch = colorx.sized(pic, m, mw, CAM, **lg.sized_kw())
        ext, pext = (wide != OTHER) & (core == OTHER), (patch != OTHER) & (core == OTHER)
        r = tr.read(pic.rgb, det.detect(core, det.DetConfig(), CAM), CAM)
        row["fam"][fam] = {"px_wide": int((ext & off).sum()), "px_wide_on": int((ext & ~off).sum()),
                           "px_patch": int((pext & off).sum()), "px_patch_on": int((pext & ~off).sum()),
                           "read": lg.pack(r) | lg.shares(r, core, wide)}
    return row


def flat(r: dict, fam: str) -> dict:
    """One frame, one family: the nearness measures and the danger and benefit numbers."""
    f, d = r["fam"][fam], r["det"]
    rd = f["read"]
    return {"stem": r["stem"], "ok": rd["ok"], "in_wide": rd["in_wide"], "S": None if rd["hsv"] is None else rd["hsv"][1],
            "V": None if rd["hsv"] is None else rd["hsv"][2], "H": None if rd["hsv"] is None else rd["hsv"][0],
            "hue_gap": rd["hue_gap"], "px_wide": f["px_wide"], "px_patch": f["px_patch"],
            "box_patch": d[f"{fam}_patch"]["extra"] - d[f"{fam}_core"]["extra"], "box_wide": d[f"{fam}_wide"]["extra"] - d[f"{fam}_core"]["extra"],
            "found_patch": d[f"{fam}_patch"]["found"] - d[f"{fam}_core"]["found"], "found_wide": d[f"{fam}_wide"]["found"] - d[f"{fam}_core"]["found"],
            "extra_core": d[f"{fam}_core"]["extra"], "found_core": d[f"{fam}_core"]["found"], "n_gt": r["n_gt"]}


def _f(v, k=2):
    return "-" if v is None else (f"{v:.{k}f}" if isinstance(v, float) else str(v))


def tables(rows: list[dict], same: dict) -> str:
    L = ["# L-g step 2c: does the table reading predict danger? (measured; nothing judged)", "",
         f"Train frames only, {len(rows)} frames; every total and correlation leaves brightness 1 out ({sum(lg.in_scope(r['stem']) for r in rows)} frames).",
         "Wide windows = N10S1's: orange hue up to 20, blue hue from 95, blue S from 60. Family N: N10S1's stack (the color step reads",
         "the corrected picture). Family C: C1 (the original picture). core = fixed colors only; patch = the wide windows in",
         "barrel-sized patches; wide = the wide windows frame-wide.", f"Checks: {same}.", "",
         "Per frame: `px_wide` / `px_patch` = pixels off every label box that the wide windows / the patches add. `box_patch` /",
         "`box_wide` = boxes off a barrel of patch / wide minus core. `found_*` = barrels found, the same differences. The table",
         "reading is `tablerow.read` with the boxes of stages 1 to 10 on the fixed colors: `in_wide` = the share of the read table",
         "the wide windows paint, `S` = its median saturation, `hue gap` = the distance of its hue to the nearer wide window.", ""]
    for fam, title in (("C", "Family C (C1; original picture)"), ("N", "Family N (N10S1; corrected picture)")):
        F = [flat(r, fam) for r in rows]
        sc = [f for f in F if lg.in_scope(f["stem"])]
        L += [f"## {title}", "",
              "| place | condition | frames | reader ok | table hue / S / V, median | in_wide: median / max | hue gap | px_wide: median / sum | px_patch: median / sum | box_patch: sum (frames > 0, < 0) | box_wide: sum (frames > 0, < 0) | found_patch | found_wide |",
              "|" + "---|" * 13]
        by = defaultdict(list)
        for f in F:
            by[(ct.place_of(f["stem"]), ct.condition_of(f["stem"]))].append(f)

        def line(name, c, fs):
            tag = " (brightness 1: out)" if c in lg.DIM1 else ""
            pos = lambda k: f"{sum(f[k] for f in fs):+d} ({sum(f[k] > 0 for f in fs)}, {sum(f[k] < 0 for f in fs)})"
            return (f"| {name} | {c}{tag} | {len(fs)} | {sum(f['ok'] for f in fs)} | {_f(lg.med([f['H'] for f in fs], 0), 0)} / {_f(lg.med([f['S'] for f in fs], 0), 0)} / {_f(lg.med([f['V'] for f in fs], 0), 0)} | "
                    f"{_f(lg.med([f['in_wide'] for f in fs], 3), 3)} / {_f(lg.mx([f['in_wide'] for f in fs], 3), 3)} | {_f(lg.med([f['hue_gap'] for f in fs], 0), 0)} | "
                    f"{_f(lg.med([f['px_wide'] for f in fs], 0), 0)} / {sum(f['px_wide'] for f in fs)} | {_f(lg.med([f['px_patch'] for f in fs], 0), 0)} / {sum(f['px_patch'] for f in fs)} | "
                    f"{pos('box_patch')} | {pos('box_wide')} | {sum(f['found_patch'] for f in fs):+d} | {sum(f['found_wide'] for f in fs):+d} |")
        for (p, c) in sorted(by):
            L.append(line(p, c, by[(p, c)]))
        byp = defaultdict(list)
        for f in sc:
            byp[ct.place_of(f["stem"])].append(f)
        L += ["", "By place, brightness 1 out:", "",
              "| place | condition | frames | reader ok | table hue / S / V, median | in_wide: median / max | hue gap | px_wide: median / sum | px_patch: median / sum | box_patch: sum (frames > 0, < 0) | box_wide: sum (frames > 0, < 0) | found_patch | found_wide |",
              "|" + "---|" * 13]
        for p in sorted(byp):
            L.append(line(p, "", byp[p]))
        L.append(line("**all**", "", sc))
        ok = [f for f in sc if f["ok"]]
        L += ["", f"Rank correlation over the {len(ok)} frames where the reader says ok (Spearman; + = nearer to the barrel colors goes with more danger for `in_wide` and `S`, - for `hue gap`):", "",
              "| table reading | " + " | ".join(DANGER) + " |", "|---|" + "---|" * len(DANGER)]
        for n in NEAR:
            L.append(f"| {n} | " + " | ".join(_f(lg.spearman([f[n] for f in ok], [f[d] for f in ok])) for d in DANGER) + " |")
        for key, word in (("box_patch", "the patches"), ("box_wide", "frame-wide wide windows")):
            bad = [f for f in sc if f[key] > 0]
            L += ["", f"Frames unsafe for {word} (`{key}` > 0): {len(bad)} of {len(sc)}.", "",
                  "| frame | reader ok | in_wide | S | hue gap | px_wide | px_patch | boxes added | barrels gained |", "|---|---|---|---|---|---|---|---|---|"]
            for f in sorted(bad, key=lambda f: f["stem"]):
                L.append(f"| {f['stem']} | {f['ok']} | {_f(f['in_wide'], 3)} | {_f(f['S'], 0)} | {_f(f['hue_gap'], 0)} | {f['px_wide']} | {f['px_patch']} | {f[key]:+d} | {f['found_' + key[4:]]:+d} |")
        L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames, written to _smoke")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[:: max(1, len(stems) // a.limit)]
    out = OUT / "_smoke" if a.limit else OUT
    out.mkdir(parents=True, exist_ok=True)
    truth = jg.load_truth(stems)
    with Pool(a.jobs, initializer=_init, initargs=(truth.gts, truth.clean)) as pool:
        rows = sorted(pool.imap_unordered(one, stems, chunksize=2), key=lambda r: r["stem"])
    same = {}
    for mine, name in (("N_patch", "N10S1"), ("C_core", "C1")):       # the specs built here against the stored versions
        st = lg.stored_boxes(name)
        same[f"{mine} equals stored {name}"] = f"{sum([tuple(b[1]) for b in r['det'][mine]['boxes']] == st[r['stem']] for r in rows)} of {len(rows)} frames"
    (out / "danger.json").write_text(json.dumps({"same": same, "rows": rows}))
    md = tables(rows, same)
    (out / "danger.md").write_text(md)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
