#!/usr/bin/env python3
"""M6, step 3: do the train frames hold the case of Dave's orange barrel? TRAIN FRAMES ONLY; brightness 1 is never
opened; no test frame is opened (``judge.load_frame`` refuses one). MEASURING ONLY: no detector is changed or run.

    python train_like.py collect      # the fixed colors' blobs on every in-scope train frame -> merge.json (run in a heavy slot)
    python train_like.py tables       # results/2026-12-20_m6_dave_orange/train_like.md

What it reads:

- ``results/2026-12-12_lf_warm/measure.json`` (L-f, 2026-12-12): per labelled barrel of the 231 in-scope train frames,
  the median hue, saturation and brightness of its lid, upper body, stripe and lower body (parts from the label box and
  the camera geometry), stage 11's two sides at its stripe, and how well the geometry fits its label box (``err``).
- ``collect`` adds, per labelled barrel, the blob of the fixed colors' mask it sits in: how much of that blob lies
  outside every label box (a hand, a jar, the table), how far the blob reaches beyond the label box, and whether
  stage 1 refuses a piece on it as too wide.
- the stored clean boxes of the three versions on the train frames (Current: ``results/versions/today/boxes.json``;
  No-correction and With-correction: ``results/2026-12-13_c2/clean_vs_today/{C2,N2}/boxes.json``; the rehearsal of the
  test look found them equal to a fresh run on 66 of 66 frames), scored per barrel by ``counting.classify_frame``.

The signatures are descriptions of Dave's barrel put as questions to the train labels. The cut-offs in ``SIGS`` are
round numbers for a search; they are not settings of anything, and each list in the output shows the readings
themselves.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m6_dave_orange"
sys.path.insert(0, str(ROOT / "experiments" / "versions"))

from barrels import conditions as cnd, counting as ct, detector as det, geometry as geo, judge as jg, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
MEASURE = ROOT / "results" / "2026-12-12_lf_warm" / "measure.json"
STORED = {"Current": ROOT / "results" / "versions" / "today" / "boxes.json",
          "No-correction": ROOT / "results" / "2026-12-13_c2" / "clean_vs_today" / "C2" / "boxes.json",
          "With-correction": ROOT / "results" / "2026-12-13_c2" / "clean_vs_today" / "N2" / "boxes.json"}
NAME = {ORANGE: "orange", BLUE: "blue"}
CUT_FLAGS = ("occluded", "truncated", "held", "no_stripe")


# ---------------------------------------------------------------- collect: the blob each barrel sits in

def blob_rows(stem: str) -> list[dict]:
    frame = jg.load_frame(stem)                       # refuses anything that is not a train frame
    gts = jg.load_truth([stem]).gts[stem]
    mask = pl.segment(frame, pl.default_model())[0]
    h, w = mask.shape
    blobs = det.find_blobs(mask)
    log: list = []
    det.find_pieces(mask, CAM, det.DetConfig(), log)
    in_label = np.zeros((h, w), bool)
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        in_label[max(0, y0 - 3):min(h, y1 + 3), max(0, x0 - 3):min(w, x1 + 3)] = True
    out = []
    for i, g in enumerate(gts):
        x0, y0, x1, y1 = g.bbox
        best, n_in = None, 0
        for b in blobs:
            n = int(b.pixels[max(0, y0):min(h, y1), max(0, x0):min(w, x1)].sum())
            if n > n_in:
                best, n_in = b, n
        row = {"i": i, "color": NAME[g.color], "bbox": list(g.bbox), "flags": sorted(g.flags), "blob": None}
        if best is not None and n_in >= 20:
            bx0, by0, bx1, by1 = best.bbox
            px = int(best.pixels.sum())
            foreign = int((best.pixels & ~in_label).sum())
            wide = [e for e in log if e["stage"] == "piece" and e["why"] == "width" and ct.on_share(tuple(e["bbox"]), tuple(g.bbox)) >= ct.ON_SHARE
                    and (e["bbox"][2] - e["bbox"][0]) > 1.6 * e.get("expected_w", np.inf)]
            row["blob"] = {"bbox": [int(v) for v in best.bbox], "px": px, "in_this_label": n_in, "foreign": foreign,
                           "beyond": [int(max(0, x0 - bx0)), int(max(0, y0 - by0)), int(max(0, bx1 - x1)), int(max(0, by1 - y1))],   # left, above, right, below
                           "piece_too_wide": bool(wide)}
        out.append(row)
    return out


def collect() -> int:
    import cv2
    cv2.setNumThreads(1)
    stems = sorted(f["stem"] for f in json.loads(MEASURE.read_text())["frames"])
    jg.require_train(stems)
    assert not any(ct.condition_of(s).startswith(("lampcool1", "lampmid1", "lampwarm1")) for s in stems), "brightness 1 is out"
    OUT.mkdir(parents=True, exist_ok=True)
    res = {}
    for n, s in enumerate(stems):
        res[s] = blob_rows(s)
        if n % 40 == 0:
            print(n, "of", len(stems), flush=True)
    (OUT / "merge.json").write_text(json.dumps(res))
    print(len(res), "frames ->", OUT / "merge.json")
    return 0


# ---------------------------------------------------------------- near: where the picture has the stripe, where the geometry puts it

def stripe_seen(frame, box, color: int):
    """The stripe's rows as the picture shows them, in the middle 40 % of the box's columns: the longest run of rows
    (below the top quarter of the box) whose median channel is on the stripe's side of a line a quarter of the way from
    the stripe's level to the body's. None when body and stripe do not differ by 0.5."""
    from barrels import contrast as cn
    x0, y0, x1, y1 = box
    h, w = frame.shape
    y1 = min(h, y1)
    cx, bw = (x0 + x1) / 2, x1 - x0
    q = cn.channel(frame.rgb, 8.0)[y0:y1, max(0, int(round(cx - 0.2 * bw))):min(w, int(round(cx + 0.2 * bw)))]
    v = (1.0 if color == ORANGE else -1.0) * np.median(q, axis=1)          # the body high, the stripe low, for both colors
    n = len(v)
    a = int(0.25 * n)
    hi, lo = np.percentile(v[a:], 90), np.percentile(v[a:], 5)
    if hi - lo < 0.5:
        return None
    low = v < lo + 0.25 * (hi - lo)
    low[:a] = False
    edges = np.flatnonzero(np.diff(np.concatenate(([0], low.astype(np.int8), [0]))))
    if len(edges) == 0:
        return None
    k = int(np.argmax(edges[1::2] - edges[::2]))
    return y0 + int(edges[::2][k]), y0 + int(edges[1::2][k])


def near_row(frame, box, color: int) -> dict | None:
    from barrels import contrast as cn
    s = stripe_seen(frame, box, color)
    if s is None:
        return None
    x0, y0, x1, y1 = box
    mid = (s[0] + s[1]) / 2
    out = {"box": [int(v) for v in box], "color": NAME[color], "stripe": [int(s[0]), int(s[1])], "mid": mid}
    t = det._closeup_stripe_rows(CAM, y0)
    out["from_top"] = {"stripe_mid": (t[0] + t[1]) / 2, "bottom": float(det.predicted_bottom(CAM, y0))}
    if y1 < frame.shape[0]:
        r = CAM.barrel_rows(CAM.d_axis_from_bottom_row(float(y1)))
        out["from_bottom"] = {"stripe_mid": (r.stripe_top + r.stripe_bottom) / 2, "top": float(r.top)}
    r = CAM.barrel_rows(CAM.f * geo.BARREL_BULGE_DIAMETER_MM / (x1 - x0))
    out["from_width"] = {"stripe_mid": (r.stripe_top + r.stripe_bottom) / 2, "top": float(r.top), "bottom": float(r.bottom)}
    b = cn.barrel_at(CAM, mid)
    if b is not None:
        out["from_stripe"] = {"top": float(b.top), "bottom": float(b.bottom), "width": float(b.width_px), "stripe": [float(b.stripe_top), float(b.stripe_bottom)]}
    return out


def near() -> int:
    """Every whole labelled barrel 100 px wide or more (about 20 frames: light, no detector)."""
    import cv2
    cv2.setNumThreads(1)
    frames = json.loads(MEASURE.read_text())["frames"]
    res = {}
    for f in frames:
        todo = [b for b in f["barrels"] if b["bbox"][2] - b["bbox"][0] >= 100 and not any(x in b["flags"] for x in CUT_FLAGS)]
        if not todo:
            continue
        frame = jg.load_frame(f["stem"])
        for b in todo:
            r = near_row(frame, tuple(b["bbox"]), ORANGE if b["color"] == "orange" else BLUE)
            res[f"{f['stem']}|{b['i']}"] = r
    p = Path.home() / "Downloads" / "robot_snap2.png"
    if p.exists():                                  # Dave's two barrels, the same reading on the by-eye boxes (looking only)
        R = _mod("m6_routes", HERE / "routes.py")
        fr = pl.Frame.from_image(cv2.imread(str(p)))
        for k, b in R.BARRELS["robot_snap2"].items():
            res[f"Dave's robot_snap2, {k} (by eye)|0"] = near_row(fr, b["box"], b["color"])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "near.json").write_text(json.dumps(res, indent=1))
    print(len(res), "barrels ->", OUT / "near.json")
    return 0


# ---------------------------------------------------------------- tables

def _mod(name: str, path: Path):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sys.modules[name] = m
    sp.loader.exec_module(m)
    return m


def dave_row() -> dict | None:
    """Dave's orange barrel read the same way, for the reference line (looking only)."""
    import cv2
    p = Path.home() / "Downloads" / "robot_snap2.png"
    if not p.exists():
        return None
    R = _mod("m6_routes", HERE / "routes.py")
    lf = _mod("lf_measure", ROOT / "experiments" / "2026-12-12_lf_warm" / "measure.py")
    frame = pl.Frame.from_image(cv2.imread(str(p)))
    b = R.BARRELS["robot_snap2"]["orange"]
    parts = {k: R.part_read(frame, r) for k, r in b["parts"].items()}
    _, s11 = R.stage11_at(frame, b)
    return {"stem": "Dave's robot_snap2 (by eye)", "w": b["box"][2] - b["box"][0], "flags": "", "err": float(lf.fit_rows(b["box"], False)["err"]),
            "s_s": parts["stripe"]["hsv"][1], "s_v": parts["stripe"]["hsv"][2], "l_s": parts["lower"]["hsv"][1], "l_v": parts["lower"]["hsv"][2],
            "u_s": parts["upper"]["hsv"][1], "u_v": parts["upper"]["hsv"][2], "lid_h": parts["lid"]["hsv"][0], "up": s11["up"], "low": s11["low"], "cut": False}


def load_rows() -> list[dict]:
    frames = json.loads(MEASURE.read_text())["frames"]
    merge = json.loads((OUT / "merge.json").read_text())
    stored = {v: json.loads(p.read_text()) for v, p in STORED.items()}
    truth = jg.load_truth([f["stem"] for f in frames])
    rows = []
    for f in frames:
        stem = f["stem"]
        gts = truth.gts[stem]
        states = {}
        for v, d in stored.items():
            preds = [Barrel(color=c, bbox=tuple(bb), source=s) for c, bb, s in d.get(stem, [])]
            states[v] = ct.classify_frame(stem, preds, gts, truth.clean[stem]).gt
        for b in f["barrels"]:
            i = b["i"]
            assert list(gts[i].bbox) == list(b["bbox"]), (stem, i)
            p, s, m = b["parts"], b["sides"], merge[stem][i]

            def g(part, key):
                return p.get(part, {}).get(key)
            rows.append({"stem": stem, "short": stem[5:], "i": i, "color": b["color"], "bbox": b["bbox"], "w": b["bbox"][2] - b["bbox"][0],
                         "flags": ",".join(b["flags"]), "cutflag": any(x in b["flags"] for x in CUT_FLAGS), "err": b["err"],
                         "scene": stem.rsplit("_", 2)[-2], "place": f["place"], "condition": f["condition"],
                         "s_n": p.get("stripe", {}).get("n", 0), "s_s": g("stripe", "sat_med"), "s_v": g("stripe", "val_med"),
                         "l_n": p.get("lower", {}).get("n", 0), "l_s": g("lower", "sat_med"), "l_v": g("lower", "val_med"),
                         "u_s": g("upper", "sat_med"), "u_v": g("upper", "val_med"), "lid_h": g("lid", "hue_med"),
                         "up": s.get("up"), "low": s.get("low"), "cut": bool(s.get("cut", False)), "blob": m["blob"],
                         "states": {v: states[v][i] for v in states}})
    return rows


def sig_gray(r) -> bool:
    return bool(r["s_n"]) and r["s_s"] is not None and r["s_s"] <= 40 and r["s_v"] >= 25


def sig_shadow(r) -> bool:
    return bool(r["l_n"]) and r["u_v"] is not None and r["l_v"] is not None and r["u_v"] >= 100 and r["l_v"] <= 0.5 * r["u_v"]


def sig_shadow_pale(r) -> bool:
    return sig_shadow(r) and r["l_s"] < 140


def sig_lopsided(r) -> bool:
    return r["up"] is not None and r["low"] is not None and r["up"] >= 1.15 and r["low"] < 0.65


def sig_merged(r) -> bool:
    b = r["blob"]
    if not b:
        return False
    return b["foreign"] >= 300 and b["foreign"] >= 0.5 * b["in_this_label"] and max(b["beyond"]) >= 0.3 * r["w"]


def sig_near(r) -> bool:
    return r["w"] >= 120 and not r["cutflag"]


def sig_misfit(r) -> bool:
    return not r["cutflag"] and r["err"] >= 0.08


SIGS = (("A", "the stripe reads gray: stripe saturation 40 or less, brightness 25 or more", sig_gray),
        ("B", "the lower body in shadow under a lit upper body: lower brightness half the upper's or less, upper 100 or more", sig_shadow),
        ("B2", "B, and the lower body under the orange saturation floor of 140", sig_shadow_pale),
        ("C", "stage 11 lopsided: the upper side at 1.15 or more, the lower side under 0.65", sig_lopsided),
        ("D", "one blob with something that is no labelled barrel: 300 px or more of the blob outside every label box, at least half as many as inside this label, reaching 0.3 widths beyond it", sig_merged),
        ("E", "near and whole: 120 px wide or more, no occluded, truncated, held or no-stripe flag", sig_near),
        ("F", "the geometry misfits a whole barrel: top and bottom together off by 8 % of the height or more", sig_misfit))


def line(r) -> str:
    st = r.get("states")
    b = r.get("blob")

    def n(v, d=0):
        return "-" if v is None else f"{v:.{d}f}"
    return (f"| {r.get('short', r['stem'])} | {r['w']} | {r['flags'] or '-'} | {n(r['s_s'])} / {n(r['s_v'])} | {n(r['u_s'])} / {n(r['u_v'])} | {n(r['l_s'])} / {n(r['l_v'])} | "
            f"{'cut' if r.get('cut') else n(r['up'], 2) + ' / ' + n(r['low'], 2)} | {n(r['err'], 2)} | "
            + (f"{b['in_this_label']} px in the label, {b['foreign']} px outside every label, reach {max(b['beyond'])} px{', piece too wide' if b['piece_too_wide'] else ''}" if b else "-") + " | "
            + (" / ".join(st[v] for v in STORED) if st else "-") + " |")


HEAD = ["| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |",
        "|---|---|---|---|---|---|---|---|---|---|"]


def tables() -> int:
    rows = load_rows()
    orange = [r for r in rows if r["color"] == "orange"]
    blue = [r for r in rows if r["color"] == "blue"]
    dave = dave_row()
    frames = sorted({r["stem"] for r in rows})
    md = ["# M6, step 3: do the train frames hold the case of Dave's orange barrel?", "",
          "Made by `experiments/2026-12-20_m6_dave_orange/train_like.py tables`. Train frames only, brightness 1 out: "
          f"{len(json.loads(MEASURE.read_text())['frames'])} frames, {len(frames)} of them with barrels, {len(orange)} labelled orange barrels and {len(blue)} blue ones (per frame, so one placement "
          "under six lamp settings counts six times). Colors in OpenCV units. The part readings and stage 11's sides are L-f's (`results/2026-12-12_lf_warm/measure.json`), "
          "the blobs are `merge.json` here, the versions' states come from their stored clean boxes. Nothing is fitted or chosen; the cut-offs are round numbers for the search.", ""]
    # the scene tags
    md += ["## What the scene tags hold (in scope)", "", "| scene tag | frames | orange barrels | blue barrels | what they are |", "|---|---|---|---|---|"]
    what = {"hand": "a hand beside an orange barrel on the white campus table, normal light", "held": "a barrel held at the lens: only its lid, at the frame bottom",
            "close": "one barrel near the robot, most of them cut by the frame bottom", "occl": "barrels behind barrels or behind a thing", "occlx": "barrels behind things that are not barrels"}
    all_frames = json.loads(MEASURE.read_text())["frames"]
    for tag, w in what.items():
        fs = [f for f in all_frames if f["stem"].rsplit("_", 2)[-2] == tag]
        md.append(f"| `{tag}` | {len(fs)} | {sum(1 for r in orange if r['scene'] == tag)} | {sum(1 for r in blue if r['scene'] == tag)} | {w} |")
    # Dave's line
    md += ["", "## Dave's barrel, read the same way (looking only)", ""] + HEAD
    if dave:
        md.append(line(dave))
        dflags = {k: f(dave | {"s_n": 1, "l_n": 1, "cutflag": False, "blob": None}) for k, _, f in SIGS if k != "D"}
        md += ["", f"By the cut-offs below it has: {', '.join(k for k, v in dflags.items() if v)}, and D by eye (its upper body is one blob with the hand)."]
    # the signatures
    md += ["", "## How many train barrels have each signature (orange barrels)", "",
           "| | signature | orange barrels | frames | places | of them with no occluded, truncated, held or no-stripe flag | found by Current / No-correction / With-correction |", "|---|---|---|---|---|---|---|"]
    sets = {}
    for k, words, f in SIGS:
        hit = [r for r in orange if f(r)]
        sets[k] = {(r["stem"], r["i"]) for r in hit}
        found = " / ".join(str(sum(1 for r in hit if r["states"][v] == ct.FOUND)) for v in STORED)
        md.append(f"| {k} | {words} | {len(hit)} | {len({r['stem'] for r in hit})} | {len({r['place'] for r in hit})} | {sum(1 for r in hit if not r['cutflag'])} | {found} |")
    key = {(r["stem"], r["i"]): r for r in orange}
    md += ["", "## Together", "", "| signatures together | orange barrels | which |", "|---|---|---|"]
    for combo in (("A", "B"), ("A", "C"), ("B", "C"), ("A", "B", "C"), ("A", "D"), ("B", "D"), ("C", "D"), ("A", "E"), ("B", "E"), ("C", "E"), ("D", "E"), ("E", "F"), ("A", "B", "C", "E"), ("A", "B", "C", "D")):
        both = set.intersection(*(sets[k] for k in combo))
        names = Counter(f"{key[x]['short']}" + (" (" + key[x]["flags"] + ")" if key[x]["flags"] else "") for x in sorted(both))
        md.append(f"| {' and '.join(combo)} | {len(both)} | {'; '.join(n + (f' x {c}' if c > 1 else '') for n, c in list(names.items())[:12])}{' ...' if len(names) > 12 else ''} |")
    # the lists
    for k, words, f in SIGS:
        hit = sorted([r for r in orange if f(r)], key=lambda r: (r["cutflag"], r["short"]))
        md += ["", f"## {k}: {words} ({len(hit)})", ""]
        if k == "A":
            c = Counter(r["condition"] for r in hit)
            md += ["By condition: " + ", ".join(f"{a} {b}" for a, b in sorted(c.items())) + ".", "",
                   "Of them, by how stage 11 reads the two sides: both at 1.15 or more: " + str(sum(1 for r in hit if r['up'] and r['low'] and r['up'] >= 1.15 and r['low'] >= 1.15))
                   + "; the lower side under 0.65 with the upper at 1.15 or more: " + str(sum(1 for r in hit if sig_lopsided(r))) + ".", "",
                   "The ones with a shadowed lower body (B) or a lopsided reading (C), and the near ones (100 px or wider):", ""]
            hit = [r for r in hit if sig_shadow(r) or sig_lopsided(r) or r["w"] >= 100]
        md += HEAD + [line(r) for r in hit[:60]]
        if k == "D":
            md += ["", "What the other thing is. Two frames were looked at by eye: at the bath floor under the warm lamp the wooden door behind the floor paints orange and joins the far barrels "
                   "(`lampwarm6_bathtile_core_01`); on the black table the barrels' own reflections join them (`window_black_touch_02`). The rest, from their blob boxes and scene tags: "
                   "the pale wood table, and jars, packs or a tin beside a barrel in the clutter and hidden-barrel scenes. None is a hand, and none sits above a near barrel."]
    hitb = [r for r in blue if sig_merged(r)]
    md += ["", f"Blue barrels with signature D: {len(hitb)}" + (": " + "; ".join(sorted({r['short'] for r in hitb})) if hitb else "") + "."]
    # near barrels, every one
    near = sorted([r for r in orange if r["w"] >= 120], key=lambda r: -r["w"])
    md += ["", f"## Every orange barrel 120 px wide or more ({len(near)}), whole or cut", ""] + HEAD + [line(r) for r in near]
    # the hand frame
    hand = [r for r in rows if r["scene"] == "hand"]
    md += ["", "## The one `hand` frame", ""] + HEAD + [line(r) for r in hand if r["color"] == "orange"]
    md += ["", "The hand lies beside the orange barrel and touches it, in daylight on the white table. The fixed colors paint part of it and it is one blob with the barrel: "
           + ", ".join(f"{r['blob']['in_this_label']} px of the blob in the label box, {r['blob']['foreign']} px outside every label box, reaching {max(r['blob']['beyond'])} px beyond the box"
                       for r in hand if r["color"] == "orange" and r["blob"])
           + ". It is under the cut-off of D (fewer pixels outside than half of those inside). The barrel's stripe is plain blue with both sides far over the floor, "
           "so the stripe route boxes it in every version: the frame holds a hand, not Dave's case."]
    # near barrels: the stripe in the picture against the geometry
    npath = OUT / "near.json"
    if npath.exists():
        nr = json.loads(npath.read_text())

        def d(a, b):
            return "-" if a is None or b is None else f"{a:.0f} ({a - b:+.0f})"
        md += ["", "## G: near whole barrels (100 px or wider, both colors): where the picture has the stripe, and where the geometry puts it", "",
               "The stripe's rows are read off the picture (`stripe_seen`: the middle columns of the label box, the rows on the stripe's side of the channel). "
               "In brackets: predicted minus seen (rows), or predicted minus the label box.", "",
               "| barrel | box | stripe seen, rows | stripe middle from the box's top row | from its bottom row | from its width | from the seen stripe's middle: top | bottom | width |",
               "|---|---|---|---|---|---|---|---|---|"]
        offs = []
        for k in sorted(nr, key=lambda k: (not k.startswith("Dave"), k)):
            r = nr[k]
            name = k.split("|")[0]
            name = name[5:] if name.startswith("4A8B_") else name
            if r is None:
                md.append(f"| {name} | | no stripe read | | | | | | |")
                continue
            x0, y0, x1, y1 = r["box"]
            fs = r.get("from_stripe")
            md.append(f"| {name}, {r['color']} | {tuple(r['box'])} | {r['stripe'][0]} to {r['stripe'][1]} | {d(r['from_top']['stripe_mid'], r['mid'])} | "
                      f"{d(r['from_bottom']['stripe_mid'], r['mid']) if 'from_bottom' in r else 'cut'} | {d(r['from_width']['stripe_mid'], r['mid'])} | "
                      + (f"{d(fs['top'], y0)} | {d(fs['bottom'], y1) if y1 < 480 else 'cut'} | {d(fs['width'], x1 - x0)} |" if fs else "- | - | - |"))
            if not k.startswith("Dave"):
                offs.append(r["from_top"]["stripe_mid"] - r["mid"])
        if offs:
            md += ["", f"Train barrels in this table: {len(offs)}. Stripe middle from the top row minus seen: median {np.median(offs):+.0f} rows, "
                   f"from {min(offs):+.0f} to {max(offs):+.0f}; 15 rows or more off: {sum(1 for v in offs if abs(v) >= 15)}."]
    (OUT / "train_like.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("collect", "near", "tables"))
    a = ap.parse_args()
    sys.exit({"collect": collect, "near": near, "tables": tables}[a.cmd]())
