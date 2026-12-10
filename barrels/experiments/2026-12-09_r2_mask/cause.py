#!/usr/bin/env python3
"""Step 2: why does camera noise change the color mask? Measured on the barrel pixels of every train frame.

Each train frame is played as the judge's 11 runs (clean, then ``metric.noisy`` seeds 1..10). For every pixel inside
a truth box, and for a color step (``today``: ``pipeline.segment`` with the adopted windows; ``n10s1``: the corrected
picture and the barrel-sized patches of ``colorx.sized``; or a fix of ``maskx.py``):

- how many of the 11 runs paint it (its class = the color that paints it most often); a pixel painted in some runs
  and not in others FLICKERS;
- in each run that does not paint a flickering pixel: which test said no (hue under the low limit, hue over the high
  limit, saturation under the floor, brightness under 40, two at once; for ``n10s1`` also: the patch rule refused it);
- how far the pixel sits from its nearest limit in units of its own noise (mean distance over the 11 runs / spread
  over the 11 runs), and which limit that is;
- how the spread of hue grows as chroma (max - min) falls, and the spread of saturation as brightness falls.

    python experiments/2026-12-09_r2_mask/cause.py today n10s1 [--jobs 4]
    python experiments/2026-12-09_r2_mask/cause.py --table today n10s1
    python experiments/2026-12-09_r2_mask/cause.py today@real today+med3@real     (the calibrated camera noise)
    python experiments/2026-12-09_r2_mask/cause.py --maps today 4A8B_lampmid3_wood_core_01 ...
Writes results/2026-12-09_r2_mask/cause_<step>.json, cause_<step>.md and flipmap_<step>_<stem>.png. Measuring only.
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
sys.path.insert(0, str(HERE.parent / "versions"))
import metric as M  # noqa: E402
import versions as V  # noqa: E402

from barrels import conditions as cnd, io, judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_mask"
N = 11
LIMITS = ("hue_low", "hue_high", "s_floor", "dark")
CN = {ORANGE: "orange", BLUE: "blue"}
KEYS = tuple(f"{c}_{L}" for c in ("orange", "blue") for L in LIMITS[:3]) + ("dark",)
WORDS = {"orange_hue_low": "orange: hue too low (red side)", "orange_hue_high": "orange: hue too high (yellow side)",
         "orange_s_floor": "orange: saturation too low", "blue_hue_low": "blue: hue too low (green side)",
         "blue_hue_high": "blue: hue too high (purple side)", "blue_s_floor": "blue: saturation too low",
         "dark": "brightness under 40", "two": "two limits at once", "patch_size": "patch rule: the patch is bigger than a barrel",
         "patch_fill": "patch rule: the patch fills under 0.4 of its box", "patch_below": "patch rule: below the patch's lowest core pixel",
         "patch": "patch rule (not told apart)", "other": "the other color took it"}
WHY = {"size": 1, "fill": 2, "ok": 3}


def key(c: int, L: str) -> str:
    return "dark" if L == "dark" else f"{CN[c]}_{L}"
ZB = (-1e9, 0.0, 1.0, 2.0, 3.0, 5.0, 1e9)
ZN = ("outside on average", "0 to 1", "1 to 2", "2 to 3", "3 to 5", "over 5")
CB = (0, 30, 50, 80, 120, 256)
VB = (40, 70, 100, 150, 200, 256)
GROUPS = {("window", "light"): "home white, daylight", ("campus", "light"): "campus white, daylight", ("both", "abpgray"): "campus gray table",
          ("window", "abpwhite"): "campus white (ABP), daylight", ("window", "glass"): "glass table, daylight",
          ("window", "black"): "black table, daylight", ("overheaddim", "palewood"): "pale wood, dim overhead"}
LAMP = {"bathtile": "lamp, bathroom tile", "glass": "lamp, glass table", "ottoman": "lamp, black ottoman"}


def group(stem: str) -> str:
    p = io.parse_name(stem)
    light, surf = p["light"], p["surface"]
    if light.startswith("lamp"):
        if surf == "wood":
            return "lamp, wood desk, brightness 1 (not a target)" if light.endswith("1") else "lamp, wood desk, brightness 3 and 6"
        return LAMP.get(surf, f"lamp, {surf}")
    return GROUPS.get((light, surf), f"{light} {surf}")


# ---------------------------------------------------------------- the color steps

def _arms():
    return V._arms()


def tests(frame, model, c):
    """Signed distance inside each limit of class ``c`` (>= 0: passes), per pixel."""
    hs = frame.hs(pl.HUE_SHIFT[c])
    box = model.boxes[c]
    return {"hue_low": hs[..., 0] - box.lo[0] + 0.5, "hue_high": box.hi[0] + 0.5 - hs[..., 0], "s_floor": hs[..., 1] - box.lo[1] + 0.5,
            "dark": frame.val.astype(np.float32) - model.cfg.v_min + 0.5}


def step_today(frames):
    m = pl.default_model()
    return [{"mask": pl.segment(f, m)[0], "frame": f, "model": m} for f in frames]


def step_n10s1(frames):
    A = _arms()
    sp = V.spec("N10S1")["sized"]
    m, wide = pl.default_model(), A.model_for(sp["win"])
    kw = {k: v for k, v in sp.items() if k != "win"}
    out = []
    for f in frames:
        fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(f.bgr)))
        log: list = []
        mask = A.colorx.sized(fc, m, wide, A.CAM, log=log, **kw)
        why = {c: np.zeros(mask.shape, np.uint8) for c in (ORANGE, BLUE)}      # per class: what the patch rule said where
        for e in sorted(log, key=lambda e: -(e["box"][2] - e["box"][0]) * (e["box"][3] - e["box"][1])):   # small patches on top
            x0, y0, x1, y1 = e["box"]
            why[e["cls"]][y0:y1, x0:x1] = WHY.get(e["why"], 0)
        out.append({"mask": mask, "frame": fc, "model": wide, "wide": pl.segment(fc, wide)[0], "why": why})
    return out


STEPS = {"today": step_today, "n10s1": step_n10s1}


def step(name: str):
    if name in STEPS:
        return STEPS[name]
    import maskx                                   # a fix of this experiment: "<base>+<fix>", e.g. today+hyst
    return maskx.cause_step(name)


# ---------------------------------------------------------------- one frame

def runs_of(stem: str, real: bool = False):
    """The 11 runs: the clean photo and noise seeds 1..10 (the judge's noise). ``real``: the calibrated camera noise of
    ``realnoise.py`` instead, and the first run is a re-shot copy too (seed 0)."""
    f0 = jg.load_frame(stem)
    if real:
        import realnoise as RN
        return [RN.noisy(f0, s, stem) for s in (0,) + tuple(M.SEEDS)]
    return [f0] + [M.noisy(f0, s, stem) for s in M.SEEDS]


def one(args):
    name, stem = args
    gts = jg.load_truth([stem]).gts[stem]
    frames = runs_of(stem, name.endswith("@real"))         # "<step>@real": under the calibrated camera noise
    R = step(name.split("@")[0])(frames)
    H, W = R[0]["mask"].shape
    boxid = np.full((H, W), -1, np.int32)
    for i, g in enumerate(gts):
        x0, y0, x1, y1 = [int(round(v)) for v in g.bbox]
        sub = boxid[max(0, y0):y1, max(0, x0):x1]
        sub[sub < 0] = i
    sel = boxid >= 0
    row = {"stem": stem, "group": group(stem), "barrels": [], "area": int(sel.sum())}
    if not sel.any():
        return name, row
    mk = np.stack([r["mask"][sel] for r in R])                    # 11 x n
    n_o, n_b = (mk == ORANGE).sum(0), (mk == BLUE).sum(0)
    cls = np.where(n_o >= n_b, ORANGE, BLUE)
    n_on = np.maximum(n_o, n_b)
    ever, flick = n_on > 0, (n_on > 0) & (n_on < N)
    bid = boxid[sel]
    for i, g in enumerate(gts):
        b = bid == i
        row["barrels"].append({"color": int(g.color), "area": int(b.sum()), "ever": int((b & ever).sum()), "always": int((b & (n_on == N)).sum()),
                               "flick": int((b & flick).sum()), "flip_mass": int(np.minimum(n_on, N - n_on)[b].sum())})
    row.update(ever=int(ever.sum()), always=int((n_on == N).sum()), flick=int(flick.sum()), flip_mass=int(np.minimum(n_on, N - n_on).sum()),
               clean=int((mk[0] > 0).sum()))
    ev = {k: 0 for k in WORDS}
    px = {k: 0 for k in WORDS}
    zh = {k: [0] * len(ZN) for k in KEYS}
    hue_c = [[0.0, 0] for _ in CB[1:]]
    sat_v = [[0.0, 0] for _ in VB[1:]]
    clipped = 0
    for c in (ORANGE, BLUE):
        mc = cls == c
        if not (mc & ever).any():
            continue
        T = [tests(r["frame"], r["model"], c) for r in R]
        marg = np.stack([np.stack([t[L][sel] for L in LIMITS]) for t in T])        # 11 x 4 x n
        fail = marg < 0
        on = mk == c
        # the runs that do not paint a flickering pixel: who said no
        fl = mc & flick
        if fl.any():
            off = ~on[:, fl]                                                       # 11 x m
            nf = fail[:, :, fl].sum(1)
            cat = np.full(off.shape, "", dtype=object)
            for j, L in enumerate(LIMITS):
                cat[(nf == 1) & fail[:, j, fl]] = key(c, L)
            cat[nf >= 2] = "two"
            if "wide" in R[0]:
                inwide = np.stack([r["wide"][sel][fl] for r in R]) == c
                cat[(nf == 0) & inwide] = "patch"
                if "why" in R[0]:                                                  # which part of the patch rule
                    code = np.stack([r["why"][c][sel][fl] for r in R])
                    for word, k in (("patch_size", 1), ("patch_fill", 2), ("patch_below", 3)):
                        cat[(nf == 0) & inwide & (code == k)] = word
            cat[(cat == "") & off] = "other"
            names = list(WORDS)
            cnt = np.stack([((cat == k) & off).sum(0) for k in names])            # categories x pixels
            for i, k in enumerate(names):
                ev[k] += int(cnt[i].sum())
            main = cnt.argmax(0)
            for i, k in enumerate(names):
                px[k] += int((main == i).sum())
        # distance to the nearest limit in units of the pixel's own noise
        e = mc & ever
        mu, sd = marg[:, :, e].mean(0), np.maximum(marg[:, :, e].std(0, ddof=1), 0.25)
        z = mu / sd
        near = z.argmin(0)
        zmin = z.min(0)
        for j, L in enumerate(LIMITS):
            h, _ = np.histogram(zmin[near == j], bins=ZB)
            zh[key(c, L)] = [a + int(b) for a, b in zip(zh[key(c, L)], h)]
        # the spread of hue by chroma, of saturation by brightness
        hue = np.stack([r["frame"].hs(pl.HUE_SHIFT[c])[..., 0][sel][e] for r in R])
        sat = np.stack([r["frame"].hs(pl.HUE_SHIFT[c])[..., 1][sel][e] for r in R])
        chroma = np.stack([r["frame"].sat[sel][e] for r in R]).mean(0)
        val = np.stack([r["frame"].val[sel][e] for r in R]).mean(0)
        hv, sv = hue.var(0, ddof=1), sat.var(0, ddof=1)
        for j, (lo, hi) in enumerate(zip(CB, CB[1:])):
            q = (chroma >= lo) & (chroma < hi)
            hue_c[j][0] += float(hv[q].sum())
            hue_c[j][1] += int(q.sum())
        for j, (lo, hi) in enumerate(zip(VB, VB[1:])):
            q = (val >= lo) & (val < hi)
            sat_v[j][0] += float(sv[q].sum())
            sat_v[j][1] += int(q.sum())
        clipped += int((R[0]["frame"].val[sel][e] >= 255).sum())
    row.update(events=ev, pixels=px, z=zh, hue_by_chroma=hue_c, sat_by_value=sat_v, clipped=clipped)
    return name, row


# ---------------------------------------------------------------- tables

def table(name: str) -> str:
    rows = json.loads((OUT / f"cause_{name}.json").read_text())
    groups: dict = {}
    for r in rows:
        groups.setdefault(r["group"], []).append(r)
    order = sorted(groups, key=lambda g: (g.startswith("lamp"), "not a target" in g, g))
    L = [f"## Color step `{name}`: the pixels inside the truth boxes, 11 runs a frame", "",
         "| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |",
         "|---|---|---|---|---|---|---|"]

    def line(tag, rs):
        area = sum(r["area"] for r in rs)
        ever = sum(r.get("ever", 0) for r in rs)
        alw = sum(r.get("always", 0) for r in rs)
        fl = sum(r.get("flick", 0) for r in rs)
        fm = sum(r.get("flip_mass", 0) for r in rs)
        return f"| {tag} | {len(rs)} | {ever} ({100 * ever / max(1, area):.0f} % of the boxes) | {alw} | {fl} | {100 * fl / max(1, ever):.1f} % | {100 * fm / max(1, ever) / N:.2f} |"
    for g in order:
        L.append(line(g, groups[g]))
    scope = [r for r in rows if "not a target" not in r["group"]]
    L += [line("**all, brightness 1 left out**", scope), line("all", rows), ""]
    # who said no
    L += ["Which test said no, in the runs that do not paint a flickering pixel (share of those runs):", "",
          "| place and light | " + " | ".join(WORDS[k] for k in WORDS) + " |", "|---|" + "---|" * len(WORDS)]

    def who(tag, rs):
        tot = {k: sum(r.get("events", {}).get(k, 0) for r in rs) for k in WORDS}
        s = max(1, sum(tot.values()))
        return f"| {tag} | " + " | ".join(f"{100 * tot[k] / s:.0f} %" for k in WORDS) + " |"
    for g in order:
        L.append(who(g, groups[g]))
    L += [who("**all, brightness 1 left out**", scope), ""]
    # distance in noise units
    L += ["How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):", "",
          "| place and light | " + " | ".join(ZN) + " | within 2 |", "|---|" + "---|" * (len(ZN) + 1)]

    def zl(tag, rs, lim=None):
        h = np.zeros(len(ZN))
        for r in rs:
            for Lm, v in r.get("z", {}).items():
                if lim is None or Lm == lim:
                    h += np.array(v)
        tot = max(1.0, sum(sum(np.array(v)) for r in rs for v in r.get("z", {}).values()))
        return f"| {tag} | " + " | ".join(f"{100 * x / tot:.1f} %" for x in h) + f" | {100 * h[:3].sum() / tot:.1f} % |"
    for g in order:
        L.append(zl(g, groups[g]))
    L.append(zl("**all, brightness 1 left out**", scope))
    for Lm in KEYS:
        L.append(zl(f"of which nearest: {WORDS[Lm]}", scope, Lm))
    L.append("")
    # noise growth
    hc = np.array([[sum(r["hue_by_chroma"][j][k] for r in scope if "hue_by_chroma" in r) for k in (0, 1)] for j in range(len(CB) - 1)])
    sv = np.array([[sum(r["sat_by_value"][j][k] for r in scope if "sat_by_value" in r) for k in (0, 1)] for j in range(len(VB) - 1)])
    L += ["The spread of hue over the 11 runs, by chroma (max - min of the three channels):", "", "| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |", "|---|---|---|---|"]
    for j, (lo, hi) in enumerate(zip(CB, CB[1:])):
        if hc[j, 1] > 0:
            mid = (lo + min(hi, 200)) / 2
            L.append(f"| {lo} to {hi - 1} | {int(hc[j, 1])} | {np.sqrt(hc[j, 0] / hc[j, 1]):.2f} | {80 / mid:.2f} |")
    L += ["", "The spread of saturation over the 11 runs, by brightness (max channel):", "", "| brightness | pixels | saturation spread | 255 x 2.0 / brightness |", "|---|---|---|---|"]
    for j, (lo, hi) in enumerate(zip(VB, VB[1:])):
        if sv[j, 1] > 0:
            mid = (lo + hi) / 2
            L.append(f"| {lo} to {hi - 1} | {int(sv[j, 1])} | {np.sqrt(sv[j, 0] / sv[j, 1]):.2f} | {510 / mid:.2f} |")
    ever = sum(r.get("ever", 0) for r in scope)
    L += ["", f"Painted pixels with a channel at 255 in the clean photo (in scope): {sum(r.get('clipped', 0) for r in scope)} of {ever} ({100 * sum(r.get('clipped', 0) for r in scope) / max(1, ever):.1f} %).", ""]
    return "\n".join(L)


# ---------------------------------------------------------------- pictures

def flipmap(name: str, stem: str) -> Path:
    gts = jg.load_truth([stem]).gts[stem]
    frames = runs_of(stem)
    R = step(name)(frames)
    mk = np.stack([r["mask"] for r in R])
    n_o, n_b = (mk == ORANGE).sum(0), (mk == BLUE).sum(0)
    n_on = np.maximum(n_o, n_b)
    photo = np.asarray(frames[0].bgr).copy()
    gray = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)
    canvas = cv2.cvtColor((gray * 0.45).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    canvas[(n_on == N) & (n_o >= n_b)] = (0, 110, 200)            # always orange
    canvas[(n_on == N) & (n_b > n_o)] = (190, 90, 0)              # always blue
    fl = (n_on > 0) & (n_on < N)
    # flickering: yellow = painted in most runs, magenta = in about half, white = in few
    canvas[fl & (n_on >= 8)] = (0, 255, 255)
    canvas[fl & (n_on >= 4) & (n_on < 8)] = (255, 0, 255)
    canvas[fl & (n_on < 4)] = (255, 255, 255)
    for g in gts:
        x0, y0, x1, y1 = [int(round(v)) for v in g.bbox]
        for img in (photo, canvas):
            cv2.rectangle(img, (x0, y0), (x1, y1), (0, 255, 0), 1)
    both = np.hstack([photo, canvas])
    both = cv2.resize(both, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)
    bar = np.zeros((34, both.shape[1], 3), np.uint8)
    cv2.putText(bar, f"{stem}  |  color step {name}, 11 runs: orange / blue = painted in every run; yellow = 8-10 runs, magenta = 4-7, white = 1-3; green = truth boxes",
                (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"flipmap_{name.replace('+', '_')}_{stem}.png"
    cv2.imwrite(str(p), np.vstack([bar, both]))
    return p


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--maps", action="store_true", help="names = one color step, then frame stems")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.maps:
        for s in a.names[1:]:
            print(flipmap(a.names[0], s))
        return 0
    if not a.table:
        stems = sorted(jg.train_frames()[cnd.ORDINARY])
        if a.limit:
            stems = stems[::max(1, len(stems) // a.limit)]
        got = {n: [] for n in a.names}
        with Pool(a.jobs) as pool:
            for n, row in pool.imap_unordered(one, [(n, s) for n in a.names for s in stems], chunksize=2):
                got[n].append(row)
        for n in a.names:
            (OUT / f"cause_{n}.json").write_text(json.dumps(sorted(got[n], key=lambda r: r["stem"])))
    for n in a.names:
        t = table(n)
        (OUT / f"cause_{n}.md").write_text(t)
        print(t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
