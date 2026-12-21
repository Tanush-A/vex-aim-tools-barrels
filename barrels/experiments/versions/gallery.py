#!/usr/bin/env python3
"""A gallery with a tab per detector version, for looking (Tanush 2026-12-09; also TODO P4 in gallery form).

    python experiments/versions/gallery.py [--versions Current,No-correction] [--out DIR] [--jobs 4] [--fresh] [--live] [--open]

One static page (``index.html`` plus JPEG files in subfolders; no web requests, no libraries). A tab per version of
``specs/*.json`` (the live variants, whose spec has ``hints`` or ``track``, only with ``--live``: on a still photo they
equal their still version). A row per train frame (the judge's ordinary train frames; a test frame is refused by
``judge.load_frame``), in sections: Dave's two frames (diagnosis only, no truth), normal light, harsh light, brightness 1
(collapsed, out of scope for now). The grouping is the 2026-12-04 gallery's. Per row, for the chosen version:

1. the photo with the version's boxes, thick, in the barrel's color; the true barrels thin green; a missed barrel in red
   dashes; a box that is not the one box on its barrel with a red cross (counted by ``counting.classify_frame``);
2. the step view: every painted pixel in the color of the STEP that painted it first (orange class and blue class kept
   apart), from the masks ``stack.run(..., trace={})`` records. Gray: painted by an early step, not in the final mask;
3. the vendor detector's boxes on the same photo, where ``data/vendor/<stem>_vendor.json`` exists.

"Compare with" adds the other version's picture to every row and marks the rows where the two versions' boxes differ.

The boxes drawn are those of the clean judge (``check.py``, the clean photo): an untraced run of
``versions.make(name)``. A version that remembers frames (spec ``avg``, ``x_mask`` or ``favg``) is a new still scene for
every photo, exactly as the judge plays it (``still([photo])``, or ``reset()`` then the photo), so nothing leaks from
the photo a worker read before (2026-12-10). The step view is a second, traced run (``trace_run``), put together here
from the pieces of the version in the order ``arms.make`` and ``versions.make`` wrap them; if its boxes are not the same
the row says so. Pieces with their own paint (2026-12-10): the stripe cutout and touching boundary (``cutout``, R3), the
body-against-table proposer (``body``, R6) and the add-only correction (``addonly``, R5); each is painted where it added
or changed mask pixels, and the boxes it added or changed are outlined in its color. A version the trace does not know
(a spec key added later) still gets its boxes and whatever masks are available.

The pieces of the logic block of 2026-12-12 (L-a to L-g; added 2026-12-13). The already-there rule (``det.x_overlap``):
a white outline just outside a box it let in on an earlier box of the other color. The one-sided stripe
(``contrast.x_oneside_cut``) and the asymmetric pass (``contrast.x_asym``): their own paint, and an outline on the boxes
on it. Stage 12 that paints only clumps that fit one barrel (``s12_solid``): the paint it took away, dim.
``det.x_low_seam`` and ``body.x_table`` paint nothing. The traced run reads these pieces through taps (``_tap``): each
is put on for one traced run, calls the real function, keeps what it painted and is taken off again, so no box changes.
Under the step view, per piece: the boxes added, changed or removed against the same version run WITHOUT that piece
(one more clean run per piece and photo, ``PIECES``; one worker renders every version of a photo, so a run two
versions share, such as C1s for C1s_ov without its piece, is made once).

The pieces of the color block of 2026-12-20 (M1a, M1b, M2, M4; added 2026-12-20), each with its line "against the same
version without it" as above. Blue that follows the light (``warm``; an add-only pass at the very end, or in the color
step): its paint in its own color, an outline on a box it added, and the light reading under the step view. The
occluder's edge read from the photo (``det.x_side_photo``): no paint; the traced run hands the photo over as
``arms._with_photo`` does (``sidecut.photo``, in ``trace_run``), and a box that is new or other than in the same version
without the rule gets a dashed outline. Stage 11 on dark bands (``contrast.x_dark``) and the wider colors far from the
table (``table_far``): their own paint, read through taps. A spec key this file does not know (``KNOWN_KEYS``,
``KNOWN_SUB``) never stops a tab: the boxes are the version's own, the tab says which key the step view does not know,
and a row says so when the traced run drew other boxes or could not run.

Names (DECISIONS 2026-12-19): a tab carries the name it was asked for, in full (shortened on the tab itself only
past 48 letters; the full name is in its tooltip and in the line under the tabs). ``--versions Current,No-correction``
shows the plain names (spec files with ``"alias"``); ``summary.md`` says which spec each one runs.

``summary.md`` also says, per version, on how many train photos the boxes drawn differ from the clean boxes its
experiment stored (``stored_dir``; expected 0), which rows have a note on the step view, and what Dave's two frames
show (looking only).

Cache: a version's pictures live in ``v/<name>-<hash of its spec>/``; a second run renders only new or changed versions
(and frames whose label changed). On a cache hit a few frames are run again; if their boxes changed (the code under the
spec changed), the whole version is rendered again. ``--fresh`` renders everything again.

EXPERIMENT ONLY, measuring only: nothing in the repo is changed. Outputs: ``results/versions/gallery/``.
"""
from __future__ import annotations

import argparse
import contextlib
import dataclasses
import hashlib
import html
import importlib.util
import json
import shutil
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, io, judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

OUT = ROOT / "results" / "versions" / "gallery"
RENDER = "5"                         # raise when the drawing changes: every cached picture is then made again
DAVE = (Path.home() / "Downloads" / "robot_snap0.png", Path.home() / "Downloads" / "robot_snap2.png")
SPOT = 6                                # frames run again per cached version, to see that its boxes are still the same
KNOWN_KEYS = {"stack", "det", "sized", "contrast", "yield", "hints", "track", "color", "blur", "gray", "body", "cutout", "addonly",
              "avg", "x_mask", "favg", "s12_solid", "warm", "table_far"}
# The experiments' switches (fields that start with ``x_``) inside a spec entry that the step view knows: it shows them,
# or they paint nothing and need nothing. Another ``x_`` field is named on the tab (``unknown_keys``).
KNOWN_SUB = {
    "det": {"x_closeup_two", "x_horizon_clip", "x_join_cut", "x_join_span", "x_low_seam", "x_overlap", "x_robust", "x_robust_cols",
            "x_side_mix", "x_side_photo", "x_side_slack", "x_stripe_fill"},
    "contrast": {"x_asym", "x_asym_strong", "x_asym_weak", "x_asym_lower", "x_dark", "x_dark_offset", "x_dark_k", "x_dark_ratio",
                 "x_half", "x_half_body", "x_half_part", "x_half_run", "x_half_wmax", "x_low_keep", "x_oneside_cut", "x_orange_vs_table",
                 "x_pass_mean"},
    "body": {"x_table"},
}

# The pieces of the logic blocks of 2026-12-12 and 2026-12-20: key -> (plain words, the spec entry it sits in, the
# fields of that entry that belong to it; None = the whole entry). ``pieces_of`` takes one out of a spec.
PIECES = {
    "photo": ("the occluder's edge read from the photo (M4)", "det", ("x_side_photo", "x_side_slack")),
    "warm": ("blue that follows the light (M1b)", "warm", None),
    "dark": ("stage 11 on dark bands (M2)", "contrast", ("x_dark", "x_dark_offset", "x_dark_k", "x_dark_ratio")),
    "tablefar": ("the wider colors far from the table (M1a)", "table_far", None),
    "overlap": ("the already-there rule (L-a)", "det", ("x_overlap",)),
    "oneside": ("the one-sided stripe (L-c)", "contrast", ("x_oneside_cut",)),
    "solid": ("stage 12 fits one barrel (L-b)", "s12_solid", None),
    "asym": ("the asymmetric pass (L-f)", "contrast", ("x_asym", "x_asym_strong", "x_asym_weak", "x_asym_lower")),
    "lowseam": ("the lowest-row seam (L-d2)", "det", ("x_low_seam",)),
    "table": ("the bottom-row table in the body proposer (L-g)", "body", ("x_table",)),
}
# The clean boxes a version's experiment stored (``check.py --clean`` writes boxes.json), under results/. A version
# that is not listed here is looked for in the results folder of its experiment (``stored_dir``).
STORED = {
    "today": "versions/today", "C1s": "versions/C1s", "N10S1": "versions/N10S1",
    "C2": "2026-12-13_c2/clean_vs_today/C2", "N2": "2026-12-13_c2/clean_vs_today/N2",
    "Current": "versions/today", "No-correction": "2026-12-13_c2/clean_vs_today/C2", "With-correction": "2026-12-13_c2/clean_vs_today/N2",
    "C1s_ov": "2026-12-12_la_overlap/stage1_vs_C1s/C1s_ov", "N10S1_ov": "2026-12-12_la_overlap/stage1_vs_N10S1/N10S1_ov",
    "C1s_shape": "2026-12-12_lb_specks/clean_vs_C1s/C1s_shape",
    "C1s_O": "2026-12-12_lce_closeup/versions_old/C1s_O", "C1s_YTO": "2026-12-12_lce_closeup/versions_old/C1s_YTO",
    "N10S1_Cs_O": "2026-12-12_lce_closeup/versions_old/N10S1_Cs_O",
    "C1s_asym": "2026-12-12_lf_warm/versions_old/C1s_asym", "C1s_low": "2026-12-12_ld2_bottom/clean_vs_C1s/C1s_low",
    "C1s_ta": "2026-12-12_lg_table/clean_vs_C1s/C1s_ta",
}

SECTIONS = [("dave", "Dave's two frames", "Diagnosis only, no truth boxes: never used to choose a number."),
            ("normal", "Normal light", ""),
            ("harsh", "Harsh light: lamps, dim, glare", ""),
            ("dim1", "Brightness 1, the dimmest lamp setting", "Out of scope for now (2026-12-09).")]
GROUPS = [("normal", "normal light"), ("harsh", "harsh light"), ("scope", "normal + harsh (in scope)"),
          ("dim1", "brightness 1 (out of scope)"), ("all", "all train frames")]

# The step view. key -> (legend text, short name, color of the orange class, color of the blue class). Warm colors are
# always the orange class, cool colors the blue class.
STEPS = {
    "fixed": ("the fixed colors, on the original picture", "fixed colors", "#FF8C00", "#2F6BFF"),
    "corrected": ("the fixed colors, on the corrected picture (image correction)", "corrected picture", "#FFE000", "#00E0FF"),
    "sized": ("the wider color windows, in barrel-sized patches", "wider windows", "#B5651D", "#0FA3A3"),
    "blur": ("the fixed colors, on the smoothed picture", "smoothed picture", "#B5651D", "#0FA3A3"),
    "xmask": ("the steadier color step (R2: sticky pixels or pixel hysteresis)", "steady colors", "#E0A060", "#6090E0"),
    "tablefar": ("the wider colors far from the table (M1a): a pixel of the wider range whose color is far from every color the table "
                 "shows in the bottom rows (with the patch rule: only in a barrel-sized patch)", "far from the table", "#FF4081", "#76FF03"),
    "color": ("the color step of this version (no step view)", "color step", "#FF8C00", "#2F6BFF"),
    "cutout": ("the stripe cutout (R3): colors inside a fitting outline; thin line: the boundary between touching barrels; "
               "outline: a box it changed", "cutout", "#FF5E8A", "#7B68EE"),
    "contrast": ("stage 11, the stripe by contrast", "stage 11", "#FF2D2D", "#A259FF"),
    "oneside": ("the one-sided stripe (L-c): stage 11 on the rows where the frame cuts the lower body; outline: a box on its stripe",
                "one-sided stripe", "#B3001B", "#6A1FD0"),
    "dark": ("stage 11 on dark bands (M2): the stripe read from the bands' sums where stage 11's brightness floor leaves a band out; "
             "outline: a box on its stripe", "dark bands", "#FF7043", "#E040FB"),
    "edge": ("the frame-edge rule", "edge rule", "#FF4FD8", "#2EDB5A"),
    "gray": ("stage 11b, the stripe by structure", "stage 11b", "#C8FF00", "#5E7B99"),
    "stage12": ("stage 12, colors from this frame", "stage 12", "#FFE3BF", "#C6DCFF"),
    "s12drop": ("stage 12's paint that the fits-one-barrel rule took away (L-b): shown dim, it is in no mask", "stage 12, taken away",
                "#8A5A2B", "#2F6F7A"),
    "asym": ("the asymmetric pass (L-f, run last): its stripe paint; outline: a box it added", "asymmetric pass", "#B5B500", "#008B8B"),
    "body": ("the body-against-table proposer (R6, add-only): its stripe paint; outline: a box it added", "body proposer", "#FF9E9E", "#9EFFE8"),
    "addonly": ("the add-only correction (R5): the pass's paint in a box it added; outline: that box", "add-only", "#E8B0FF", "#B0FFB0"),
    "warm": ("blue that follows the light (M1b): blue with wider limits where the light reads as a lamp, in barrel-sized patches "
             "(it paints blue only); outline: a box it added", "lamp-light blue", "#FFF59D", "#00FA9A"),
    "overlap": ("the already-there rule (L-a): a white outline just outside a box it let in on an earlier box of the other color",
                "already-there rule", "#FFFFFF", "#FFFFFF"),
    "photo": ("the occluder's edge read from the photo (M4; it paints nothing): a dashed yellow outline outside a box that is new or "
              "other than in the same version without the rule", "occluder's edge", "#FFEA00", "#FFEA00"),
}
ORDER = list(STEPS)
OUTSIDE = {"overlap": 3, "photo": 6}    # a box outline of these steps is drawn this many pixels outside the box, so that
                                        # another piece's outline on the same box stays visible
SPARE = [("#D2B48C", "#708090"), ("#9A9A00", "#008B8B")]       # a step the trace names and this file does not know
LOST = "#808080"

COL = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}            # BGR, the detector's boxes
TRUTH = (60, 220, 60)
BAD = (40, 40, 255)
WHITE = (255, 255, 255)
WORDS = {ct.WRONG: "wrong color", ct.SECOND: "second box", ct.NOTHING: "on no barrel"}
FONT = cv2.FONT_HERSHEY_SIMPLEX
JPEG = [cv2.IMWRITE_JPEG_QUALITY, 82]
JPEG_SEG = [cv2.IMWRITE_JPEG_QUALITY, 90] + ([cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]
                                             if hasattr(cv2, "IMWRITE_JPEG_SAMPLING_FACTOR_444") else [])


# ---------------------------------------------------------------- small helpers

def step_style(key: str) -> tuple[str, str, str, str]:
    if key in STEPS:
        return STEPS[key]
    o, b = SPARE[sum(key.encode()) % len(SPARE)]
    return (f"the step '{key}' (new: this file has no name for it yet)", key, o, b)


def _bgr(hx: str) -> tuple[int, int, int]:
    return (int(hx[5:7], 16), int(hx[3:5], 16), int(hx[1:3], 16))


def sig(boxes) -> str:
    """The boxes of a frame as one string (color and corners), order left out: two runs agree when these are equal."""
    return ";".join(sorted(f"{int(b.color)}:{int(b.bbox[0])},{int(b.bbox[1])},{int(b.bbox[2])},{int(b.bbox[3])}" for b in boxes))


def row_sig(row: dict) -> str:
    return ";".join(sorted(f"{b[0]}:{b[1]},{b[2]},{b[3]},{b[4]}" for b in row["boxes"]))


def gt_sig(gts, clean) -> str:
    return "no truth" if gts is None else sig(gts) + ("|clean" if clean else "|not clean")


def spec_hash(spec: dict) -> str:
    return hashlib.sha1((json.dumps(spec, sort_keys=True) + "|render " + RENDER).encode()).hexdigest()[:10]


def is_live(spec: dict) -> bool:
    return bool(spec.get("hints") or spec.get("track"))


def pieces_of(spec: dict) -> list[tuple[str, dict]]:
    """[(piece, the spec without it)] for the pieces of ``PIECES`` that a spec has switched on."""
    out = []
    for k, (_, where, fields) in PIECES.items():
        v = spec.get(where)
        if fields is None:
            if v:
                out.append((k, {a: b for a, b in spec.items() if a != where}))
        elif isinstance(v, dict) and v.get(fields[0]):
            out.append((k, {**spec, where: {a: b for a, b in v.items() if a not in fields}}))
    return out


def unknown_keys(spec: dict) -> list[str]:
    """The keys of a spec the step view does not know: a top-level key outside ``KNOWN_KEYS``, or an experiment's switch
    (a field that starts with ``x_``) outside ``KNOWN_SUB``. The boxes of such a version are still its own."""
    out = sorted(set(spec) - KNOWN_KEYS)
    for k, v in spec.items():
        if isinstance(v, dict) and k in KNOWN_SUB:
            out += sorted(f"{k}.{f}" for f in v if str(f).startswith("x_") and f not in KNOWN_SUB[k])
    return out


def stored_dir(name: str, meta: dict) -> str | None:
    """The folder (under results/) that holds the clean boxes a version's experiment stored (boxes.json), or None.
    ``STORED`` first; else the results folder of the version's experiment (the spec file's ``"from"``): its
    ``clean_vs_<base>/<name>/``, the base being the name up to the first "+", else any ``clean_vs_*/<name>/`` there
    (``check.py --clean --out``); else ``versions/<name>/`` (``check.py``'s own folder). The folder of a test look is
    never looked into: the gallery holds no test frame."""
    if name in STORED:
        return STORED[name]
    res = ROOT / "results"
    frm = str(meta.get("from", ""))
    if frm and "/" not in frm and "test_look" not in frm and (res / frm).is_dir():
        first = f"clean_vs_{name.split('+')[0]}"
        subs = sorted(p.name for p in (res / frm).iterdir() if p.is_dir() and p.name.startswith("clean_vs_"))
        for s in sorted(subs, key=lambda s: s != first):
            if (res / frm / s / name / "boxes.json").exists():
                return f"{frm}/{s}/{name}"
    if (res / "versions" / name / "boxes.json").exists():
        return f"versions/{name}"
    return None


def short_name(name: str) -> str:
    """A version's name as its tab shows it: in full up to 48 letters, else its start and its end (the tab's tooltip and
    the line under the tabs always have the full name)."""
    return name if len(name) <= 48 else name[:28] + "…" + name[-18:]


def dave_words(row: dict) -> str:
    """One of Dave's frames in a version, in words, for ``summary.md``: the boxes drawn, what each piece did, what the
    pieces read. For looking only."""
    bs = sorted(row["boxes"], key=lambda b: b[1])
    s = "no box" if not bs else f"{len(bs)} box{'' if len(bs) == 1 else 'es'}: " + "; ".join(
        f"{'orange' if b[0] == int(ORANGE) else 'blue'} at columns {b[1]} to {b[3]}, rows {b[2]} to {b[4]} ({b[5]})" for b in bs)
    pc = "; ".join(f"{PIECES[k][0]}: {a} added, {c} changed, {r} removed" for k, a, c, r in row.get("pc", []) if a or c or r)
    return s + (f". {pc}" if pc else "") + (f". {row['note']}" if row.get("note") else "") + (f". NOTE: {row['flag']}" if row.get("flag") else "")


def box_diff(new, old) -> list[int]:
    """[added, changed, removed]: the boxes ``new`` against the boxes ``old``. A box with the same color and corners in
    both is unchanged; a box of ``new`` on a left-over box of ``old`` of its color (``counting.is_on``) is that box,
    changed; what is then left of ``new`` was added and what is left of ``old`` was removed."""
    def k(b):
        return (int(b.color), tuple(int(v) for v in b.bbox))
    a, o = {k(b) for b in new}, {k(b) for b in old}
    fresh, gone = [b for b in new if k(b) not in o], [b for b in old if k(b) not in a]
    changed = 0
    for b in fresh:
        i = next((i for i, x in enumerate(gone) if x.color == b.color and ct.is_on(b, x)), None)
        if i is not None:
            gone.pop(i)
            changed += 1
    return [len(fresh) - changed, changed, len(gone)]


def legend_keys(spec: dict, seen: list[str]) -> list[str]:
    """The steps a version can paint with, in the order they run: from its spec, plus whatever its traces named."""
    if not seen or set(seen) <= {"color"}:
        return list(seen)
    st = spec.get("stack") or (None, False, False)
    has = ["fixed"]
    try:
        has += ["corrected"] if st[0] else []
        has += ["sized"] if "sized" in spec else ["blur"] if spec.get("blur") else ["xmask"] if spec.get("x_mask") else []
        has += ["tablefar"] if spec.get("table_far") else []
        has += ["cutout"] if spec.get("cutout") else []
        con, dcf = spec.get("contrast") or {}, spec.get("det") or {}
        has += ["contrast"]
        has += ["oneside"] if con.get("x_oneside_cut") else []
        has += ["dark"] if con.get("x_dark") else []
        has += ["warm"] if spec.get("warm") else []
        has += ["photo"] if dcf.get("x_side_photo") else []
        has += ["edge"] if st[1] else []
        has += ["gray"] if spec.get("gray") is not None else []
        has += ["stage12"] if st[2] else []
        has += ["s12drop"] if st[2] and spec.get("s12_solid") else []
        has += ["asym"] if con.get("x_asym") else []
        has += ["body"] if spec.get("body") is not None else []
        has += ["addonly"] if spec.get("addonly") else []
        has += ["overlap"] if dcf.get("x_overlap") else []
    except (TypeError, IndexError):
        pass
    has += [k for k in seen if k not in has]
    return sorted(has, key=lambda k: ORDER.index(k) if k in ORDER else len(ORDER))


# ---------------------------------------------------------------- drawing

def tag(im, text: str, x: int, y: int, fg, bg) -> None:
    """A small label with its own background; (x, y) is the left end of the text's baseline, kept inside the picture."""
    (tw, th), _ = cv2.getTextSize(text, FONT, 0.45, 1)
    h, w = im.shape[:2]
    x = int(min(max(0, x), w - tw - 5))
    y = int(min(max(th + 4, y), h - 4))
    cv2.rectangle(im, (x, y - th - 4), (x + tw + 4, y + 3), bg, -1)
    cv2.putText(im, text, (x + 2, y - 1), FONT, 0.45, fg, 1, cv2.LINE_AA)


def dashed(im, box, color, t: int = 2, on: int = 6, off: int = 4) -> None:
    x0, y0, x1, y1 = (int(v) for v in box)
    x1, y1 = x1 - 1, y1 - 1
    for a in range(x0, x1, on + off):
        cv2.line(im, (a, y0), (min(a + on, x1), y0), color, t)
        cv2.line(im, (a, y1), (min(a + on, x1), y1), color, t)
    for a in range(y0, y1, on + off):
        cv2.line(im, (x0, a), (x0, min(a + on, y1)), color, t)
        cv2.line(im, (x1, a), (x1, min(a + on, y1)), color, t)


def box_panel(bgr: np.ndarray, boxes, gts, fc) -> np.ndarray:
    """The photo with a detector's boxes (thick, the barrel's color), the true barrels (thin green), a missed barrel
    (red dashes, "missed") and a box that is not the one box on its barrel (red cross and what it is). ``fc``: the
    frame's ``counting.FrameCount``, or None when there is no truth (then only the boxes are drawn)."""
    im = bgr.copy()
    gts = list(gts or []) if fc is not None else []
    gstate = fc.gt if fc is not None else ()
    bstate = fc.boxes if fc is not None else (ct.FOUND,) * len(boxes)
    for g, s in zip(gts, gstate):
        if s != ct.MISSED:
            cv2.rectangle(im, (g.bbox[0], g.bbox[1]), (g.bbox[2] - 1, g.bbox[3] - 1), TRUTH, 1)
    for b in boxes:                                 # a small (far) barrel gets a thinner line, so the box does not hide it
        thick = 3 if min(b.bbox[2] - b.bbox[0], b.bbox[3] - b.bbox[1]) >= 40 else 2
        cv2.rectangle(im, (b.bbox[0], b.bbox[1]), (b.bbox[2] - 1, b.bbox[3] - 1), COL.get(b.color, (0, 255, 0)), thick)
    for b, s in zip(boxes, bstate):
        x0, y0, x1, y1 = (int(v) for v in b.bbox)
        if s in ct.EXTRA_STATES:
            cv2.line(im, (x0, y0), (x1 - 1, y1 - 1), BAD, 2, cv2.LINE_AA)
            cv2.line(im, (x0, y1 - 1), (x1 - 1, y0), BAD, 2, cv2.LINE_AA)
            tag(im, WORDS[s], x0, y0 - 5, WHITE, BAD)
        elif s == ct.OFF:
            tag(im, "loose", x0, y0 - 5, (0, 0, 0), (0, 220, 255))
    for g, s in zip(gts, gstate):
        if s == ct.MISSED:
            dashed(im, g.bbox, BAD)
            tag(im, "missed", g.bbox[0], g.bbox[3] + 15, WHITE, BAD)
    return im


def seg_panel(bgr: np.ndarray, steps: list, boxes, marks: list = (), drop: np.ndarray | None = None) -> tuple[np.ndarray, list, int, list]:
    """The step view: the photo dark and gray, every pixel of the final mask in the color of the first step whose mask
    has it (``steps``: (step name, class mask) in the order the steps ran, the last one the final mask), the version's
    boxes as thin light outlines. ``marks`` (``trace_run``): (step, "box", class, bbox), a box that step added or
    changed, outlined in the step's color; (step, "line", class, (column, top, bottom)), a boundary the step drew
    (the cutout's boundary between touching barrels), a thin line. A box of the step ``overlap`` (the already-there
    rule) is outlined in white 3 pixels outside the box, and a box of the step ``photo`` (the occluder's edge) in yellow
    dashes 6 pixels outside it (``OUTSIDE``), so that another piece's outline on the same box stays visible.
    ``drop``: a class mask of paint a rule took away before any step had it (``s12_solid``): shown dim, where the final
    mask has nothing, and counted as the step ``s12drop``. Returns (picture, [[step, orange pixels, blue
    pixels], ...], pixels painted by an earlier step that are not in the final mask, [[step, boxes, lines], ...])."""
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    im = cv2.cvtColor((gray * 0.28).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    px: dict[str, list[int]] = {}
    n_lost = 0
    if steps:
        final = steps[-1][1]
        painted = (final == ORANGE) | (final == BLUE)
        owner = np.full(final.shape, -1, np.int16)
        ever = np.zeros(final.shape, bool)
        for i, (_, m) in enumerate(steps):
            ever |= (m == ORANGE) | (m == BLUE)
            owner[(owner < 0) & painted & (m == final)] = i
        lost = ever & ~painted
        n_lost = int(lost.sum())
        im[lost] = _bgr(LOST)
        for i, (k, _) in enumerate(steps):
            style = step_style(k)
            for j, c in enumerate((ORANGE, BLUE)):
                sel = (owner == i) & (final == c)
                n = int(sel.sum())
                if n:
                    im[sel] = _bgr(style[2 + j])
                    px.setdefault(k, [0, 0])[j] += n
        if drop is not None:
            style = step_style("s12drop")
            for j, c in enumerate((ORANGE, BLUE)):
                sel = (drop == c) & ~painted
                n = int(sel.sum())
                if n:
                    im[sel] = _bgr(style[2 + j])
                    px.setdefault("s12drop", [0, 0])[j] += n
    for b in boxes:
        cv2.rectangle(im, (b.bbox[0], b.bbox[1]), (b.bbox[2] - 1, b.bbox[3] - 1), (225, 225, 225), 1)
    mk: dict[str, list[int]] = {}
    h, w = im.shape[:2]
    for k, kind, c, geom in marks:
        col = _bgr(step_style(k)[3 if c == BLUE else 2])
        if kind == "box":
            x0, y0, x1, y1 = (int(v) for v in geom)
            g = OUTSIDE.get(k, 0)
            if k == "photo":                    # dashed: the rule paints nothing, and the box may carry other outlines
                dashed(im, (x0 - g, y0 - g, x1 + g, y1 + g), col, 2)
            else:
                cv2.rectangle(im, (x0 - g, y0 - g), (x1 - 1 + g, y1 - 1 + g), col, 2)
            mk.setdefault(k, [0, 0])[0] += 1
        else:
            x, y0, y1 = min(max(int(round(geom[0])), 0), w - 1), max(0, int(geom[1])), min(h - 1, int(geom[2]))
            cv2.line(im, (x, y0), (x, y1), col, 1)
            mk.setdefault(k, [0, 0])[1] += 1
    return im, [[k, *v] for k, v in px.items()], n_lost, [[k, *v] for k, v in mk.items()]


# ---------------------------------------------------------------- the workers (one frame of one version; one vendor frame)

_D: dict = {}


def _detector(name):
    """``versions.make`` of a version name, or of a spec dict (a version without one of its pieces): once per worker."""
    k = name if isinstance(name, str) else "spec " + json.dumps(name, sort_keys=True)
    if k not in _D:
        _D[k] = V.make(name)
    return _D[k]


_SPECS: dict = {}
_MEMO: dict = {}


def _spec(name: str) -> dict:
    """A version's spec, the spec files read once per worker (``versions.spec`` reads every file at each call)."""
    if not _SPECS:
        _SPECS.update({k: v["spec"] for k, v in V.load().items()})
    return _SPECS[name]


def _clean(what, key: str, frame) -> list:
    """``clean_boxes`` of a version name or a spec dict on the photo ``key``, kept while a worker renders that photo
    (``render_frame`` empties the memo): two versions with the same spec are the same run, so it is made once."""
    k = (key, json.dumps(_spec(what) if isinstance(what, str) else what, sort_keys=True))
    if k not in _MEMO:
        _MEMO[k] = clean_boxes(_detector(what), frame)
    return list(_MEMO[k])


def clean_boxes(detect, frame) -> list:
    """The boxes the clean judge draws on one photo (``check.py``, ``_one`` with seed 0): a version that keeps frames
    (``avg``, a sticky ``x_mask``: ``still``; ``favg``: ``reset``) is a new still scene for this photo, so nothing is
    left over from the photo this worker read before. Every other version is called as it is."""
    if getattr(detect, "still", None):
        return list(detect.still([frame]))
    if hasattr(detect, "reset"):
        detect.reset()
    return list(detect(frame))


# ---------------------------------------------------------------- the traced run (the step view), piece by piece

def _module(key: str, rel: str):
    """An experiment's module, loaded once under the name ``arms.py`` gives it (so both share it)."""
    if key not in sys.modules:
        sp = importlib.util.spec_from_file_location(key, HERE.parent / rel)
        sys.modules[key] = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(sys.modules[key])
    return sys.modules[key]


def _without(spec: dict, *keys) -> dict:
    return {k: v for k, v in spec.items() if k not in keys}


@contextlib.contextmanager
def _tap(spec: dict):
    """Taps for ONE traced run. While it is open, the pieces that keep nothing of their own paint hand it over; every tap
    calls the real function and returns its answer, and all are taken off again at the end: no box changes. Yields a
    dict: ``oneside`` [(stage 11's mask before the one-sided stripe, the same mask after it, its candidates)]; ``asym``
    [(the mask the asymmetric pass painted or None, the mask it was given, the boxes it added)]; ``solid`` [(stage 12's paint before the
    fits-one-barrel rule, after it)], only when the rule took paint away; ``rec`` (``overlap.RECORD``: every new box
    that lies on an earlier box, and whether that blocked it); ``front`` [(color, x, row)], the stage 11 candidates the
    already-there rule no longer leaves alone (their stripe point is inside an earlier box of the other color).
    The pieces of 2026-12-20, each only when the spec has it: ``dark`` [(stage 11's mask before the dark-band reading
    painted, the same mask after it, its candidates)]; ``warm`` [(the mask ``warmcolor.paint`` was given, the mask it
    gave back (the same object when it painted nothing), what it read: the light reading, the limits, the pixels)];
    ``tf`` [(the color mask ``tablefar.candidates`` was given, the mask with the far pixels of the wider range, what it
    read)]."""
    from barrels import contrast as cn, contrast_asym as ca, contrast_oneside as co, detector as det, overlap as ov
    T: dict = {"oneside": [], "asym": [], "solid": [], "rec": [], "front": [], "dark": [], "warm": [], "tf": []}
    undo = []

    def put(obj, name, new):
        undo.append((obj, name, getattr(obj, name)))
        setattr(obj, name, new)

    real_ext, real_asym, real_fa = co.extend, ca.asym_pass, ov.found_already

    def extend(rgb, out, *a, **k):
        before = out.copy()
        new = real_ext(rgb, out, *a, **k)
        T["oneside"].append((before, out, new))
        return new

    def asym_pass(rgb, painted, boxes, *a, **k):
        seen, real_det = [], det.detect

        def spy(mask, *aa, **kk):               # the pass runs stages 1-10 once, on the mask it painted: keep it
            seen.append(np.asarray(mask).copy())
            return real_det(mask, *aa, **kk)
        det.detect = spy
        try:
            out = real_asym(rgb, painted, boxes, *a, **k)
        finally:
            det.detect = real_det
        T["asym"].append((seen[-1] if seen else None, np.asarray(painted), [x for x in out if not any(x is o for o in boxes)]))
        return out

    def found_already(c, found, cam=None):
        r = real_fa(c, found, cam)
        if not r and any(cn._inside(o.bbox, c.x, c.row) for o in found):
            T["front"].append((int(c.color), int(c.x), int(c.row)))
        return r
    put(co, "extend", extend)
    put(ca, "asym_pass", asym_pass)
    if (spec.get("contrast") or {}).get("x_dark"):          # M2: stage 11 on dark bands paints into stage 11's mask
        from barrels import contrast_dark as cdk
        real_dark = cdk.extend

        def dark_extend(rgb, out, *a, **k):
            before = out.copy()
            new = real_dark(rgb, out, *a, **k)
            T["dark"].append((before, out, new))
            return new
        put(cdk, "extend", dark_extend)
    if spec.get("warm"):                                    # M1b: blue that follows the light (the pass and the color step
        from barrels import warmcolor as wc                 # both paint through warmcolor.paint)
        real_paint = wc.paint

        def warm_paint(frame, mask, cfg, cam=None, model=None, info=None):
            i = {} if info is None else info                # what the piece read; it only writes to this dict
            out = real_paint(frame, mask, cfg, cam, model, i)
            T["warm"].append((np.asarray(mask), out, dict(i)))
            return out
        put(wc, "paint", warm_paint)
    if spec.get("table_far"):                               # M1a: the wider colors far from the table (in the color step)
        from barrels import tablefar as tfar
        real_cand = tfar.candidates

        def candidates(frame, base, *a, **k):
            out, info = real_cand(frame, base, *a, **k)
            T["tf"].append((np.asarray(base), out, dict(info)))
            return out, info
        put(tfar, "candidates", candidates)
    if (spec.get("det") or {}).get("x_overlap"):
        put(ov, "found_already", found_already)
        put(ov, "RECORD", T["rec"])             # a list: overlap.blocked writes to it and answers the same
    if spec.get("s12_solid") is not None:
        S = V._arms()._solid().Solid12
        real_fp = S.filter_paint

        def filter_paint(self, paint):
            out = real_fp(self, paint)
            if out is not paint:                # the rule took paint away (it then works on a copy; stage 12 goes on with it)
                T["solid"].append((paint, out.copy()))
            return out
        put(S, "filter_paint", filter_paint)
    try:
        yield T
    finally:
        for obj, name, old in reversed(undo):
            setattr(obj, name, old)


def _let_in(T: dict, boxes) -> list:
    """The boxes of ``boxes`` that the already-there rule (L-a) let in during a tapped run: a box a step added although
    it lies on an earlier box (the two are two barrels, one in front of the other), or a stage 11 box on a stripe point
    that lies inside an earlier box of the other color."""
    from barrels import contrast as cn
    keys = {(int(r["new"][0]), tuple(int(v) for v in r["new"][1])) for r in T["rec"] if r["on"] and not r["blocked"]}
    return [b for b in boxes if (int(b.color), tuple(int(v) for v in b.bbox)) in keys
            or (b.source == cn.SOURCE and any(c == int(b.color) and cn._inside(b.bbox, x, y) for c, x, y in T["front"]))]


def _split_color(steps: list, T: dict) -> dict:
    """The color step of a traced run (the step just before stage 11) split into the version's own color step and the
    pieces of 2026-12-20 that paint on top of it, in the order ``arms.make`` puts them on: the wider colors far from
    the table (``table_far``; step ``tablefar``), then blue that follows the light when it is painted in the color step
    (``warm`` with ``where = "color"``; step ``warm``). ``steps`` is changed in place. Returns what the pieces read on
    this photo: ``{"tf": ..., "light": ...}``. A piece whose masks do not fit the color step's mask (something changed
    the mask after it) is left inside the color step."""
    names = [k for k, _ in steps]
    i = names.index("contrast") - 1 if "contrast" in names else -1
    if i < 0 or not (T["tf"] or T["warm"]):
        return {}
    name, top = steps[i]
    out, seq = {}, []
    for given, painted, info in T["warm"]:
        if painted is top or (painted.shape == top.shape and np.array_equal(painted, top)):
            out["light"] = info
            if painted is not given and not np.array_equal(given, top):
                seq.insert(0, ("warm", top))
                top = given
            break
    for base, _cand, info in T["tf"]:
        if base.shape == top.shape and bool(np.all((base == OTHER) | (base == top))):       # the piece adds only
            out["tf"] = info
            if not np.array_equal(base, top):
                seq.insert(0, ("tablefar", top))
                top = base
            break
    if seq:
        steps[i:i + 1] = [(name, top)] + seq
    return out


def _core(spec: dict, frame) -> tuple[list, list, list, dict]:
    """``arms.make`` of a spec with no wrapper left (no body, no add-only), traced: (boxes, [(step, mask), ...], marks,
    extra). A new detector each call: its memory (the sticky color step) is empty, as on the clean photo of a still
    scene. The steps are ``stack.run``'s own, and from the taps (``_tap``): ``oneside`` after ``contrast`` (stage 11's
    mask is then the mask before the one-sided stripe painted), ``asym`` last (the last step's mask with the pass's own
    paint; the pass itself paints on the mask before stage 12); ``extra["drop"]``: the paint the
    fits-one-barrel rule took from stage 12. Marks: the boxes on a one-sided stripe, the boxes the asymmetric pass
    added, the boxes the already-there rule let in."""
    from barrels import contrast as cn
    tr: dict = {}
    with _tap(spec) as T:
        boxes = list(V._arms().make({**spec, "_plain": True})(frame, (), trace=tr))   # _plain: never the R5 hook or its memo
    steps = [(str(k), np.asarray(m)) for k, m in tr.get("masks", [])]
    if spec.get("x_mask") and "sized" not in spec and not spec.get("blur"):
        steps = [("xmask" if k == "blur" else k, m) for k, m in steps]     # arms.make calls every own color step "blur"
    marks: list = []
    extra: dict = _split_color(steps, T)        # the color step's own pieces (table_far, warm in the color step)
    names = [k for k, _ in steps]
    if "contrast" in names:
        i = names.index("contrast")
        final = steps[i][1]
        chain = []                              # stage 11's extensions, in the order contrast_mask runs them; each
        for key in ("oneside", "dark"):         # painted into stage 11's own mask
            for before, after, new in T[key]:
                if after is final or np.array_equal(after, final):                  # stage 11's own call (not another reader's)
                    chain.append((key, before, new))
                    break
        seq = [("contrast", chain[0][1])] if chain else []
        for j, (key, before, new) in enumerate(chain):
            after = chain[j + 1][1] if j + 1 < len(chain) else final               # the mask when the next extension began
            if not np.array_equal(before, after):
                seq.append((key, after))
            pts = [c for c in new if c.info.get("painted")]
            marks += [(key, "box", b.color, b.bbox) for b in boxes
                      if b.source == cn.SOURCE and any(c.color == b.color and cn._inside(b.bbox, c.x, c.row) for c in pts)]
        if len(seq) > 1:
            steps[i:i + 1] = seq
    for mask, given, added in T["asym"]:
        if mask is not None and steps:          # the pass paints on the mask BEFORE stage 12 (stack.run): the step view
            m = steps[-1][1].copy()             # keeps stage 12's paint and puts the pass's own paint on top of it
            sel = (mask != given) & (m == OTHER)
            m[sel] = mask[sel]
            steps.append(("asym", m))
            marks += [("asym", "box", b.color, b.bbox) for b in added]
    if T["solid"]:
        paint, kept = T["solid"][-1]
        extra["drop"] = np.where(kept == OTHER, paint, OTHER)
    marks += [("overlap", "box", b.color, b.bbox) for b in _let_in(T, boxes)]
    return boxes, steps, marks, extra


def _paint_in(base: np.ndarray, more: np.ndarray, boxes, keep: np.ndarray | None = None) -> np.ndarray:
    """``base`` with the painted pixels of ``more`` that are inside ``boxes`` and unpainted in ``base`` (and in
    ``keep``, when given: the mask ``more`` was painted on, so only the piece's own paint is taken)."""
    out = base.copy()
    h, w = out.shape
    for b in boxes:
        x0, y0, x1, y1 = max(0, int(b.bbox[0])), max(0, int(b.bbox[1])), min(w, int(b.bbox[2])), min(h, int(b.bbox[3]))
        o, m = out[y0:y1, x0:x1], more[y0:y1, x0:x1]
        sel = (o == OTHER) & (m != OTHER)
        if keep is not None:
            sel &= keep[y0:y1, x0:x1] == OTHER
        o[sel] = m[sel]
    return out


def _trace(spec: dict, frame) -> tuple[list, list, list, dict]:
    """(boxes, [(step, mask), ...], marks, extra) of a version on ONE clean photo of a still scene, for the step view. The
    pieces are taken off in the order ``versions.make`` and ``arms.make`` put them on, outermost first:

    - ``avg`` (R2, the last k frames as one picture) and ``favg`` (frame averaging): one photo of a fresh still scene is
      read unchanged, so the trace runs without them (the boxes are compared with the real run all the same);
    - ``addonly`` (R5): the base spec traced; each add pass (on its own picture, when its light allows) traced; a box of
      the pass on no box so far is added (``addonly.merge``); step ``addonly`` = the pass's paint inside those boxes;
    - ``warm`` as an add-only pass (M1b, the last thing ``arms.make`` puts on): the version without it traced;
      ``warmcolor.add_pass`` on its color mask, as ``arms._with_warm``; step ``warm`` = the blue it painted, on top of
      the last step's mask; the boxes it added are outlined. (``warm`` in the color step is split off in ``_core``.)
    - ``body`` (R6): the version without it traced; ``bodytable.propose`` on the color mask, as ``arms._with_body``;
      step ``body`` = the stripes it painted, inside the boxes it added (its mask is caught at its own stages 1-10);
    - ``cutout`` (R3): traced with and without; the color steps of the run without it, step ``cutout`` = the color
      step's mask with it (part a, when it changed a pixel), then the rest of the run with it; its boundaries between
      touching barrels (part b) are drawn as lines, and every box that differs from the run without it is outlined;
    - the rest: ``arms.make(spec)(frame, trace=...)`` (``stack.run``'s own steps), with the taps of ``_core`` for the
      pieces of 2026-12-12 (the one-sided stripe, the asymmetric pass, stage 12's fits-one-barrel rule, the
      already-there rule). ``det.x_low_seam`` and ``body.x_table`` need nothing: they are fields of the configs the
      pieces are built with here as in ``arms.make``.

    ``extra``: ``{"drop": class mask}`` when stage 12's fits-one-barrel rule took paint away; ``"light"``: what blue
    that follows the light read (the light reading ``w``, the moved limits, the pixels); ``"tf"``: what the wider
    colors far from the table read (the pixels of the wider range, those far from the table, whether the table was read).

    Called through ``trace_run`` (the photo for ``det.x_side_photo``, and a memo). For looking only: nothing here
    changes a box of the version (``render`` compares the two runs' boxes)."""
    A = V._arms()
    if spec.get("avg") or spec.get("favg"):
        return trace_run(_without(spec, "avg", "favg"), frame)
    if spec.get("addonly"):
        R5 = _module("r5_addonly", "2026-12-09_r5_addonly/addonly.py")
        base, passes = R5.split(spec)
        boxes, steps, marks, extra = trace_run(base, frame)
        for p in passes:
            if not R5.passes_when(p["when"], frame.bgr):
                continue
            fr = pl.Frame.from_image(R5.PICTURES[p["picture"]](np.asarray(frame.bgr))) if p.get("picture") else frame
            pb, ps, _, _ = trace_run(p["spec"], fr)
            merged = R5.merge(boxes, pb, p["tag"])
            added = [b for b in merged if not any(b is k for k in boxes)]
            if added and steps:
                steps = steps + [("addonly", _paint_in(steps[-1][1], ps[-1][1], added) if ps else steps[-1][1])]
                marks = marks + [("addonly", "box", b.color, b.bbox) for b in added]
            boxes = merged
        return boxes, steps, marks, extra
    warm = spec.get("warm") or {}
    if warm and warm.get("where", "pass") == "pass":
        from barrels import detector as det, warmcolor as wc
        base = _without(spec, "warm")
        boxes, steps, marks, extra = trace_run(base, frame)
        wcfg = wc.from_spec(warm)
        if not (wcfg.light or wcfg.relative):
            return boxes, steps, marks, extra
        dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
        info: dict = {}
        with _tap(spec) as T:                   # the tap keeps the mask the pass was given and the mask it painted
            out = list(wc.add_pass(frame, A.color_mask(base, frame), boxes, wcfg, A.CAM, dcfg, A.model_for(spec.get("color", {})), info))
        added = [b for b in out if not any(b is k for k in boxes)]
        for given, painted, _ in T["warm"][-1:]:
            if painted is not given and steps:  # the pass paints on the color mask: the step view keeps every later step's
                m = steps[-1][1].copy()         # paint and puts the pass's own blue on top of it
                sel = (painted != given) & (m == OTHER)
                m[sel] = painted[sel]
                steps = steps + [("warm", m)]
        marks = marks + [("warm", "box", b.color, b.bbox) for b in added] + [("overlap", "box", b.color, b.bbox) for b in _let_in(T, added)]
        return out, steps, marks, {**extra, "light": info}
    if spec.get("body") is not None:
        from barrels import bodytable as bt, contrast as cn, detector as det
        boxes, steps, marks, extra = trace_run(_without(spec, "body"), frame)
        dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
        ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
        pcfg = dataclasses.replace(bt.ProposeConfig(), **spec["body"])
        cm = np.asarray(A.color_mask(spec, frame))
        seen, real = [], det.detect

        def spy(mask, *a, **k):                 # propose's own stages 1-10 read the mask it painted: keep it
            seen.append(np.asarray(mask).copy())
            return real(mask, *a, **k)
        det.detect = spy
        try:
            with _tap(spec) as T:
                out = list(bt.propose(frame.rgb, cm, boxes, A.CAM, dcfg, pcfg, ccfg))
        finally:
            det.detect = real
        added = [b for b in out if not any(b is k for k in boxes)]
        if added and steps:
            steps = steps + [("body", _paint_in(steps[-1][1], seen[-1], added, keep=cm) if seen else steps[-1][1])]
            marks = marks + [("body", "box", b.color, b.bbox) for b in added]
        marks = marks + [("overlap", "box", b.color, b.bbox) for b in _let_in(T, added)]
        return out, steps, marks, extra
    if spec.get("cutout"):
        from barrels import contrast as cn, detector as det
        b0, s0, _, _ = trace_run(_without(spec, "cutout"), frame)
        boxes, s1, m1, extra = _core(spec, frame)
        i0 = [k for k, _ in s0].index("contrast")
        i1 = [k for k, _ in s1].index("contrast")
        changed = not np.array_equal(s0[i0 - 1][1], s1[i1 - 1][1])
        steps = s0[:i0] + ([("cutout", s1[i1 - 1][1])] if changed else []) + s1[i1:]
        before = {(int(b.color), tuple(int(v) for v in b.bbox)) for b in b0}
        marks = [("cutout", "box", b.color, b.bbox) for b in boxes if (int(b.color), tuple(int(v) for v in b.bbox)) not in before]
        opt = spec["cutout"]
        o = {} if opt is True else dict(opt)
        if o.get("cuts", True):
            C = _module("r3_cutout", "2026-12-09_r3_cutout/cutout.py")
            dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
            ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
            outs, _w = C.fitted_outlines(frame, opt, A.CAM, dcfg, ccfg, corrected=bool(spec.get("stack") and spec["stack"][0]))
            if any(c.fits for c in outs):
                for c in C.cuts(outs, o.get("adjacent", False)):
                    marks.append(("cutout", "line", c[3] if len(c) > 3 else ORANGE, c[:3]))
        return boxes, steps, marks + m1, extra
    return _core(spec, frame)


_TRACE: dict = {}


def trace_run(spec: dict, frame) -> tuple[list, list, list, dict]:
    """``_trace`` of a spec on a photo. A version whose ``det`` has ``x_side_photo`` (M4, the occluder's edge) gets the
    photo of the frame handed to ``sidecut`` for the whole traced run, as ``arms._with_photo`` does for the real one:
    every pass of stages 1 to 10 that the pieces make on this frame can then ask the rule, here as there. Made once per
    worker, photo and spec (``render_frame`` empties the memo; the frame is kept with the answer, so its id stays its
    own): a version's traced run without one piece is often another version's whole traced run."""
    k = (id(frame), json.dumps(spec, sort_keys=True))
    if k not in _TRACE:
        if float((spec.get("det") or {}).get("x_side_photo") or 0) > 0:
            from barrels import sidecut
            with sidecut.photo(frame.rgb):
                r = _trace(spec, frame)
        else:
            r = _trace(spec, frame)
        _TRACE[k] = (frame, r)
    b, s, m, e = _TRACE[k][1]
    return list(b), list(s), list(m), dict(e)


def _notes(spec: dict, extra: dict) -> str:
    """What the pieces of 2026-12-20 read on this photo, in plain words (a line under the step view): the light reading
    of blue that follows the light and the limits it gives; the pixels of the wider colors far from the table."""
    out = []
    li = extra.get("light") or {}
    if "w" in li and spec.get("warm"):
        from barrels import warmcolor as wc
        cfg = wc.from_spec(spec["warm"])
        lo = V._arms().model_for(spec.get("color", {})).boxes[BLUE].lo
        h0, s0 = float(lo[0]), float(lo[1])
        s = f"light reading {li['w']:.3f}"
        if cfg.light and li.get("limits"):
            h, sf = li["limits"]
            s += (f": lamp light, blue hue from {h} and saturation from {sf} (fixed: {h0:g} and {s0:g})" if (h < h0 or sf < s0)
                  else f": no lamp (it starts at {cfg.w0:g}), the fixed blue limits")
        if cfg.relative:
            s += f"; bluer than both sides is {'on' if li['w'] >= cfg.w_rel else 'off'} (on from {cfg.w_rel:g})"
        if li.get("raw"):
            s += f"; {li['raw']:,} new blue pixels" + (f", {li.get('kept', 0):,} of them in barrel-sized patches" if cfg.patch else "")
        out.append(s)
    tf = extra.get("tf") or {}
    if "ext" in tf:
        s = f"wider colors: {tf['ext']:,} pixels in the wider range"
        if "ok" in tf:
            s += f", {tf.get('kept', 0):,} far from the table" if tf["ok"] else "; the table could not be read, so none is taken"
        out.append(s)
    return " · ".join(out)


_PHOTO: dict = {}


def _photo(key: str, stem: str, path: str | None):
    """The photo of a row, read once while a worker renders that row for every version (``render_frame``)."""
    if key not in _PHOTO:
        _PHOTO[key] = _frame(stem, path)
    return _PHOTO[key]


def _frame(stem: str, path: str | None):
    if path:                                        # Dave's frames: not in our data, no label
        return pl.Frame.from_image(cv2.imread(path))
    return jg.load_frame(stem)                      # refuses anything that is not a train frame


def _truth(stem: str, path: str | None):
    if path:
        return None, True
    g, c = ct.load_gts([stem])
    return g[stem], c[stem]


def _row(key: str, boxes, gts, clean, fc) -> dict:
    return {"key": key, "boxes": [[int(b.color), *(int(v) for v in b.bbox), b.source] for b in boxes], "gt": gt_sig(gts, clean),
            "st": None if fc is None else {"gt": fc.to_dict()["gt"], "boxes": fc.to_dict()["boxes"]}}


def render(task: tuple) -> dict:
    name, vdir, key, stem, path = task
    frame = _photo(key, stem, path)
    bgr = np.asarray(frame.bgr)
    boxes = _clean(name, key, frame)                # THE boxes of the version: the clean judge's run of versions.make(name)
    sp = _spec(name)
    steps, marks, extra, flag = [], [], {}, ""
    new = unknown_keys(sp)                          # a key added after this file: the boxes above are right all the same
    why = f" (the step view does not know {', '.join(new)})" if new else ""
    try:
        traced, steps, marks, extra = trace_run(sp, frame)
        if not steps:
            flag = "no step view for this version" + why
        elif sig(traced) != sig(boxes):
            flag = "the traced run drew other boxes: the step view may not match" + why
    except Exception as e:                          # a version built after this file: boxes always, masks when possible
        flag = f"no step view for this version ({type(e).__name__})" + why
    if not steps:
        marks, extra = [], {}
        try:
            steps = [("color", np.asarray(V._arms().color_mask(sp, frame)))]
        except Exception:
            steps = []
    gts, clean = _truth(stem, path)
    fc = None if gts is None else ct.classify_frame(stem, boxes, gts, clean)
    cv2.imwrite(f"{vdir}/{key}_b.jpg", box_panel(bgr, boxes, gts, fc), JPEG)
    pc = []                                         # per piece (PIECES): the boxes against the same version without it
    for k, without in pieces_of(sp):
        try:
            wb = _clean(without, key, frame)
            pc.append([k, *box_diff(boxes, wb)])
            if k == "photo" and steps:              # the occluder's edge paints nothing: outline what it changed or added
                old = {(int(b.color), tuple(int(v) for v in b.bbox)) for b in wb}
                marks = list(marks) + [("photo", "box", b.color, b.bbox) for b in boxes
                                       if (int(b.color), tuple(int(v) for v in b.bbox)) not in old]
        except Exception as e:
            flag = flag or f"the version without {PIECES[k][0]} could not run ({type(e).__name__}): no comparison"
    seg, px, n_lost, mk = seg_panel(bgr, steps, boxes, marks, extra.get("drop"))
    cv2.imwrite(f"{vdir}/{key}_s.jpg", seg, JPEG_SEG)
    try:
        note = _notes(sp, extra)
    except Exception:
        note = ""
    return {"name": name, **_row(key, boxes, gts, clean, fc), "px": px, "lost": n_lost, "mk": mk, "flag": flag, "pc": pc, "note": note}


def render_frame(tasks: list) -> list[dict]:
    """Every version of ONE photo (``render`` tasks of the same key), in one worker: the photo, the clean runs and the
    traced runs are shared."""
    for memo in (_MEMO, _TRACE, _PHOTO):
        memo.clear()
    out = [render(t) for t in tasks]
    for memo in (_MEMO, _TRACE, _PHOTO):
        memo.clear()
    return out


def render_vendor(task: tuple) -> dict:
    vdir, stem = task
    gts, clean = _truth(stem, None)
    try:
        boxes, _ = io.vendor_barrels(io.load_vendor(stem))
    except (FileNotFoundError, ValueError) as e:    # no file, or the robot had no vendor data: not measured
        return {"key": stem, "boxes": [], "gt": gt_sig(gts, clean), "st": None, "none": type(e).__name__}
    fc = ct.classify_frame(stem, boxes, gts, clean)
    cv2.imwrite(f"{vdir}/{stem}.jpg", box_panel(np.asarray(jg.load_frame(stem).bgr), boxes, gts, fc), JPEG)
    return _row(stem, boxes, gts, clean, fc)


def spot(task: tuple) -> tuple[str, str, bool]:
    name, stem, expect = task
    return name, stem, sig(clean_boxes(_detector(name), jg.load_frame(stem))) == expect


# ---------------------------------------------------------------- the cache

def read_rows(d: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    p = d / "rows.jsonl"
    if p.exists():
        for line in p.read_text().splitlines():
            try:
                r = json.loads(line)
                out[r["key"]] = r
            except (ValueError, KeyError):
                pass
    return out


def write_rows(d: Path, rows: dict[str, dict]) -> None:
    d.mkdir(parents=True, exist_ok=True)
    (d / "rows.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows.values()))


def valid(rows: dict, d: Path, want: dict[str, str], files: tuple[str, ...]) -> dict:
    """The cached rows that can be used again: the frame is wanted, its label is unchanged, its pictures are there."""
    return {k: r for k, r in rows.items() if want.get(k) == r.get("gt") and (r.get("none") or all((d / f.format(k)).exists() for f in files))}


# ---------------------------------------------------------------- the frames, in page order

def _grouping():
    """NORMAL, DIM1 and ``note`` (a condition in plain words) of the 2026-12-04 gallery, reused as they are."""
    sp = importlib.util.spec_from_file_location("gallery_2026_12_04", HERE.parent / "2026-12-04_color" / "gallery.py")
    mod = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


def frame_list(limit: int = 0, only: tuple = ()) -> tuple[list[dict], dict[str, str]]:
    """([{key, stem, path, sec, cond}] in page order, {condition: plain words}). ``only``: just these train frames (a
    name that is not an ordinary train frame is left out) and Dave's two."""
    old = _grouping()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if only:
        stems = [s for s in stems if s in set(only)]
    if limit:
        stems = stems[::max(1, len(stems) // limit)]
    by: dict[str, list[str]] = {}
    for s in stems:
        by.setdefault(ct.condition_of(s), []).append(s)
    normal = [c for c in old.NORMAL if c in by]
    dim1 = [c for c in old.DIM1 if c in by]
    harsh = sorted(c for c in by if c not in normal and c not in dim1)
    frames = [{"key": f"dave_{p.stem}", "stem": p.stem, "path": str(p), "sec": "dave", "cond": "dave"} for p in DAVE if p.exists()]
    notes = {"dave": "from Dave, 2026-12-04: frames where the vendor detector fails"}
    for sec, conds in (("normal", normal), ("harsh", harsh), ("dim1", dim1)):
        for c in conds:
            try:
                notes[c] = old.note(c)
            except Exception:
                notes[c] = c
            frames += [{"key": s, "stem": s, "path": None, "sec": sec, "cond": c} for s in by[c]]
    return frames, notes


# ---------------------------------------------------------------- the page

CSS = """
:root{--bg:#f6f6f3;--fg:#1e1e1e;--mut:#6a6a6a;--card:#fff;--line:#d8d8d2;--bad:#c62828;--good:#1b7f3b;--acc:#3451c6;--chip:#ebebe6}
@media (prefers-color-scheme:dark){:root{--bg:#141414;--fg:#ececec;--mut:#9c9c9c;--card:#1e1e1e;--line:#343434;--bad:#ff6b6b;--good:#5fd38a;--acc:#8aa2ff;--chip:#2a2a2a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.45 -apple-system,system-ui,"Segoe UI",sans-serif}
main{max-width:1800px;margin:0 auto;padding:0 16px 80px}
h1{font-size:20px;margin:14px 0 4px}
h2{font-size:17px;margin:34px 0 4px;padding-bottom:4px;border-bottom:2px solid var(--line)}
h3{font-size:14px;margin:18px 0 4px}
.mut,.tag,.stat{color:var(--mut);font-weight:normal}
.tag{font:12px ui-monospace,Menlo,monospace}
.stat{font-size:13px;margin-left:8px}
.bad{color:var(--bad)}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:8px 16px 6px}
.barin{max-width:1768px;margin:0 auto}
.line{display:flex;gap:6px 14px;flex-wrap:wrap;align-items:center}
.line+.line{margin-top:6px}
.tab{border:1px solid var(--line);background:var(--card);color:var(--fg);padding:3px 9px;border-radius:6px;font:inherit;font-size:13px;font-weight:600;cursor:pointer}
.tab.on{background:var(--acc);border-color:var(--acc);color:#fff}
select{font:inherit;padding:2px 4px}
label{white-space:nowrap}
#note{font-weight:600}
#warn{color:var(--bad)}
.lg{font-size:12px;white-space:nowrap}
.lg i,.cs i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:2px;vertical-align:-1px}
.lg i:last-of-type,.cs i{margin-right:4px}
.lg b{display:inline-block;width:14px;height:10px;margin-right:4px;vertical-align:-1px;box-sizing:border-box}
table.sum{border-collapse:collapse;margin:8px 0 4px;display:block;overflow-x:auto;font-variant-numeric:tabular-nums}
.sum td,.sum th{border:1px solid var(--line);padding:3px 9px;text-align:right;white-space:nowrap}
.sum th{font-weight:600;background:var(--chip)}
.sum td:first-child,.sum th:first-child,.sum td:nth-child(2),.sum th:nth-child(2){text-align:left}
.sum tr.cur td{font-weight:600}
.sum tr.sep td{border-top:2px solid var(--line)}
.row{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--line);border-radius:6px;padding:6px 8px 8px;margin:8px 0}
.row.nok{border-left-color:var(--bad)}
.rh{display:flex;gap:10px;flex-wrap:wrap;align-items:baseline;margin-bottom:4px}
.rh code{font:12px ui-monospace,Menlo,monospace;color:var(--mut)}
.diff,.flag{display:none;font-size:12px;padding:1px 8px;border-radius:10px;background:var(--chip)}
.row.chg .diff{display:inline-block;border:1px solid var(--acc);color:var(--acc)}
.row.chg .diff.up{border-color:var(--good);color:var(--good)}
.row.chg .diff.down{border-color:var(--bad);color:var(--bad)}
.flag.on{display:inline-block;color:var(--bad)}
.cells{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
body.cmp .cells{grid-template-columns:repeat(4,minmax(0,1fr))}
figure{margin:0;min-width:0}
figure.fc{display:none}
body.cmp figure.fc{display:block}
.cells img,.ph{display:block;width:100%;aspect-ratio:4/3;border-radius:4px;background:#222}
.cells img{cursor:zoom-in}
.ph{background:none;border:1px dashed var(--line);color:var(--mut);display:flex;align-items:center;justify-content:center;font-size:13px}
figcaption{font-size:13px;margin-top:3px;overflow-wrap:anywhere}
figcaption.cs{font-size:12px;color:var(--mut)}
.row.chg .diff.small{border-color:var(--line);color:var(--mut)}
body.f-nok .row.ok,body.f-chg .row.same,body.f-cnt .row.nocnt,.grp.empty{display:none}
details>summary{cursor:pointer;list-style-position:outside}
details>summary h2{display:inline-block;width:calc(100% - 24px);vertical-align:top}
#lb{position:fixed;inset:0;z-index:9;background:rgba(0,0,0,.88);display:flex;flex-direction:column;align-items:center;justify-content:center;cursor:zoom-out}
#lb[hidden]{display:none}
#lb img{width:min(96vw,124vh);max-height:92vh;object-fit:contain}
#lb div{color:#ddd;font-size:13px;margin-top:6px;text-align:center}
@media (max-width:1000px){.cells,body.cmp .cells{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.cells,body.cmp .cells{grid-template-columns:1fr}}
"""

JS = r"""
const $ = (s, e) => (e || document).querySelector(s);
const $$ = (s, e) => [...(e || document).querySelectorAll(s)];
const R = $$('.row').map(el => ({el, ib: $('.ib', el), is: $('.is', el), ic: $('.ic', el), cb: $('.cb', el), cs: $('.cs', el),
  cc: $('.cc', el), cv: $('.cv', el), diff: $('.diff', el), flag: $('.flag', el)}));
let cur = 0, cmp = -1;
const st = {nok: false, chg: false};
const num = x => x.toLocaleString('en-US');
const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : (w.endsWith('x') ? 'es' : 's'));
// what an outlined box of a step is (default: a box the step added)
const WHAT = {cutout: 'changed', overlap: 'let in', photo: 'new or changed', oneside: 'on its stripe', dark: 'on its stripe'};
// the pieces of 2026-12-12: this version's boxes against the same version run without the piece
function pcs(v, a) {
  if (!a || !a.length) return '';
  return '<br>against the same version without ' + a.map(p => `${v.pieces[p[0]]}: ` +
    ([[p[1], 'added'], [p[2], 'changed'], [p[3], 'removed']].filter(x => x[0]).map(x => `<b>${plural(x[0], 'box')} ${x[1]}</b>`).join(', ') || 'the same boxes')).join(' · ');
}

function cap(name, n, r) {
  if (n === null) return `${name}: ${plural(r[4], 'box')} <span class=mut>(no truth)</span>`;
  let s = n === 0 ? `${name}: no barrel here` : `${name}: found ${r[0]} of ${n}`;
  s += r[3] ? `, <b class=bad>${r[3]} wrong</b>` : (n === 0 ? ', no box' : ', 0 wrong');
  const ex = [];
  if (r[1]) ex.push(`${r[1]} loose`);
  if (r[2]) ex.push(`<b class=bad>${r[2]} missed</b>`);
  return s + (ex.length ? ` <span class=mut>(${ex.join(', ')})</span>` : '');
}
const perfect = (n, r) => n === null ? null : (r[0] === n && r[3] === 0);
function sums(v, idx) {
  const t = {fr: 0, n: 0, f: 0, o: 0, m: 0, x: 0, p: 0};
  for (const i of idx) {
    const f = G.frames[i], r = v.rows[i];
    if (f.n === null) continue;
    t.fr++; t.n += f.n; t.f += r[0]; t.o += r[1]; t.m += r[2]; t.x += r[3];
    if (perfect(f.n, r)) t.p++;
  }
  return t;
}
const IDX = {};
G.frames.forEach((f, i) => { (IDX[f.s] = IDX[f.s] || []).push(i); (IDX['c:' + f.c] = IDX['c:' + f.c] || []).push(i); });
IDX.scope = (IDX.normal || []).concat(IDX.harsh || []);
IDX.all = IDX.scope.concat(IDX.dim1 || []);
const line = (v, t) => `${v.name}: found ${t.f} of ${t.n} barrels in ${plural(t.fr, 'frame')}, ${plural(t.x, 'wrong box')}, ${t.p} perfect`;
function setsrc(img, u) { if (img.getAttribute('src') !== u) img.setAttribute('src', u); }
// two frames' boxes ("color:x0,y0,x1,y1;..."): the largest move of a box edge in pixels when they pair up one to one, else null
function moved(a, b) {
  const P = s => s ? s.split(';').map(t => t.split(/[:,]/).map(Number)).sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]) : [];
  const A = P(a), B = P(b);
  if (A.length !== B.length || A.some((p, i) => p[0] !== B[i][0])) return null;
  let m = 0;
  A.forEach((p, i) => { for (let j = 1; j < 5; j++) m = Math.max(m, Math.abs(p[j] - B[i][j])); });
  return m;
}

function table(v, c) {
  let h = '<tr><th>section</th><th>version</th><th>frames</th><th>barrels</th><th>found, per frame</th><th>by placement</th><th>loose box</th><th>missed</th><th>wrong boxes</th><th>perfect frames</th></tr>';
  for (const [k, title] of G.groups) {
    if (!(IDX[k] || []).length) continue;
    [v, c].forEach((x, j) => {
      if (!x) return;
      const t = sums(x, IDX[k]), w = x.w[k];
      h += `<tr class="${j ? '' : 'cur sep'}"><td>${j ? '' : title}</td><td>${x.name}</td><td>${t.fr}</td><td>${t.n}</td><td>${t.f} (${t.n ? Math.round(100 * t.f / t.n) : 0}%)</td>` +
        `<td>${w ? w[0].toFixed(1) + ' of ' + w[1] : ''}</td><td>${t.o}</td><td>${t.m}</td><td>${t.x}</td><td>${t.p}</td></tr>`;
    });
  }
  return h;
}

function apply() {
  const v = G.vers[cur], c = (cmp >= 0 && cmp !== cur) ? G.vers[cmp] : null;
  document.body.classList.toggle('cmp', !!c);
  $$('.tab').forEach((b, i) => b.classList.toggle('on', i === cur));
  $('#note').textContent = v.name + ': ' + v.note;
  $('#warn').textContent = v.warn;
  $('#legend').innerHTML = '<span class=lg><strong>step view</strong> (left square: orange class, right square: blue class)</span>' +
    v.legend.map(l => `<span class=lg><i style="background:${l[2]}"></i><i style="background:${l[3]}"></i>${l[1]}</span>`).join('') +
    `<span class=lg><i style="background:${G.lost}"></i>painted by an earlier step, not in the final mask</span>`;
  $('#sum').innerHTML = table(v, c);
  $('#chg').disabled = !c; $('#cnt').disabled = !c;
  R.forEach((o, i) => {
    const f = G.frames[i], r = v.rows[i], rc = c ? c.rows[i] : null;
    setsrc(o.ib, v.dir + '/' + f.k + '_b.jpg');
    setsrc(o.is, v.dir + '/' + f.k + '_s.jpg');
    o.cb.innerHTML = cap(v.name, f.n, r);
    o.cs.innerHTML = (r[6].length ? 'painted, in pixels: ' + r[6].map(p => { const l = v.legend[p[0]];
      return `${l[4]} <i style="background:${l[2]}"></i>${num(p[1])} <i style="background:${l[3]}"></i>${num(p[2])}`; }).join(' · ') : 'nothing painted') +
      (r[7] ? ` · <i style="background:${G.lost}"></i>${num(r[7])} not in the final mask` : '') +
      (r[9] || []).map(p => { const l = v.legend[p[0]], what = WHAT[l[0]] || 'added';
        return ` · ${l[4]}: ` + [p[1] ? `${plural(p[1], 'box')} ${what}` : '', p[2] ? `${p[2]} ${p[2] === 1 ? 'boundary' : 'boundaries'}` : ''].filter(Boolean).join(', '); }).join('') + (r[11] ? '<br>' + r[11] : '') + pcs(v, r[10]);
    o.flag.textContent = r[8]; o.flag.classList.toggle('on', !!r[8]);
    const p = perfect(f.n, r), pc = rc ? perfect(f.n, rc) : true;
    o.el.classList.toggle('ok', p === true && pc !== false);
    o.el.classList.toggle('nok', p === false);
    const chg = !!rc && rc[5] !== r[5], cnt = chg && [0, 1, 3, 4].some(j => r[j] !== rc[j]);
    o.el.classList.toggle('chg', chg); o.el.classList.toggle('same', !!rc && !chg); o.el.classList.toggle('nocnt', !!rc && !cnt);
    if (rc) {
      setsrc(o.ic, c.dir + '/' + f.k + '_b.jpg');
      o.cc.innerHTML = cap(c.name, f.n, rc);
      if (chg) {
        const up = f.n !== null && (r[0] > rc[0] || (r[0] === rc[0] && r[3] < rc[3])), down = f.n !== null && (r[0] < rc[0] || (r[0] === rc[0] && r[3] > rc[3]));
        const mv = moved(r[5], rc[5]);
        o.diff.className = 'diff' + (up ? ' up' : down ? ' down' : cnt ? '' : ' small');
        o.diff.textContent = !cnt ? `same counts as ${c.name}; ` + (mv === null ? 'other boxes' : `box edges moved by up to ${mv} px`) :
          f.n === null ? `differs from ${c.name}: ${plural(r[4], 'box')} against ${rc[4]}` :
          `differs from ${c.name}: found ${r[0]} against ${rc[0]}, wrong ${r[3]} against ${rc[3]}` + (r[1] !== rc[1] ? `, loose ${r[1]} against ${rc[1]}` : '');
      }
    } else { o.ic.removeAttribute('src'); }
  });
  for (const s of ['dave', 'normal', 'harsh', 'dim1']) {
    const el = $('#stat-' + s); if (!el || s === 'dave') continue;
    const nd = c ? IDX[s].filter(i => v.rows[i][5] !== c.rows[i][5]).length : 0;
    const nc = c ? IDX[s].filter(i => [0, 1, 3, 4].some(j => v.rows[i][j] !== c.rows[i][j])).length : 0;
    el.textContent = line(v, sums(v, IDX[s])) + (c ? ' · ' + line(c, sums(c, IDX[s])) + ` · boxes differ on ${plural(nd, 'frame')}, the counts on ${nc}` : '');
  }
  $$('.gstat').forEach(el => { const t = sums(v, IDX['c:' + el.dataset.c]); el.textContent = `found ${t.f} of ${t.n}, ${t.x} wrong` + (c ? (() => { const u = sums(c, IDX['c:' + el.dataset.c]); return ` · ${c.name}: found ${u.f}, ${u.x} wrong`; })() : ''); });
  sweep();
  const h = 'v=' + encodeURIComponent(v.name) + (c ? '&c=' + encodeURIComponent(c.name) : '') + (st.nok ? '&nok' : '') + (st.chg ? '&chg' : '') + (st.cnt ? '&cnt' : '');
  history.replaceState(null, '', '#' + h);
}
function sweep() {
  const c = cmp >= 0 && cmp !== cur;
  document.body.classList.toggle('f-nok', st.nok);
  document.body.classList.toggle('f-chg', st.chg && c);
  document.body.classList.toggle('f-cnt', st.cnt && c);
  let shown = 0;
  $$('.grp').forEach(g => {
    let n = 0;
    $$('.row', g).forEach(el => { if (!((st.nok && el.classList.contains('ok')) || (st.chg && c && el.classList.contains('same')) || (st.cnt && c && el.classList.contains('nocnt')))) n++; });
    g.classList.toggle('empty', n === 0); shown += n;
  });
  $('#shown').textContent = `showing ${shown} of ${R.length} frames`;
}
function pick(i) { cur = i; apply(); }
$$('.tab').forEach((b, i) => b.addEventListener('click', () => pick(i)));
$('#cmp').addEventListener('change', e => { cmp = +e.target.value; apply(); });
$('#nok').addEventListener('change', e => { st.nok = e.target.checked; apply(); });
$('#chg').addEventListener('change', e => { st.chg = e.target.checked; apply(); });
$('#cnt').addEventListener('change', e => { st.cnt = e.target.checked; apply(); });

// a click on a picture shows it large; left / right: the other pictures of the row; up / down: the row before / after
const lb = $('#lb'); let lbi = null;
function show(img) { if (!img || !img.getAttribute('src')) return; lbi = img; $('img', lb).src = img.src;
  $('div', lb).innerHTML = img.closest('.row').querySelector('code').textContent + ' · ' + img.parentNode.querySelector('figcaption').innerHTML; lb.hidden = false; }
const vis = el => el.offsetParent !== null;
document.addEventListener('click', e => { if (e.target.tagName === 'IMG' && e.target.closest('.cells')) show(e.target); else if (!lb.hidden) lb.hidden = true; });
document.addEventListener('keydown', e => {
  if (e.target.tagName === 'SELECT' || e.target.tagName === 'INPUT') return;
  if (lb.hidden) { const k = +e.key; if (k >= 1 && k <= G.vers.length) pick(k - 1); return; }
  if (e.key === 'Escape') { lb.hidden = true; return; }
  const imgs = $$('img', lbi.closest('.cells')).filter(i => vis(i) && i.getAttribute('src')), at = imgs.indexOf(lbi);
  if (e.key === 'ArrowRight') show(imgs[(at + 1) % imgs.length]);
  else if (e.key === 'ArrowLeft') show(imgs[(at + imgs.length - 1) % imgs.length]);
  else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    const rows = R.map(o => o.el).filter(vis), ri = rows.indexOf(lbi.closest('.row')), nx = rows[ri + (e.key === 'ArrowDown' ? 1 : -1)];
    if (nx) { nx.scrollIntoView({block: 'center'}); const cl = lbi.className; show($('img.' + cl, nx) || $('img', nx)); }
    e.preventDefault();
  }
});

(function start() {
  const q = new URLSearchParams(location.hash.slice(1));
  // a name with "+" typed into the address by hand arrives with a space in its place: both spellings find the tab
  const at = s => G.vers.findIndex(v => v.name === s || v.name.replace(/\+/g, ' ') === s);
  const iv = at(q.get('v')), ic = at(q.get('c'));
  if (iv >= 0) cur = iv;
  cmp = ic; $('#cmp').value = String(ic);
  st.nok = q.has('nok'); st.chg = q.has('chg'); st.cnt = q.has('cnt'); $('#nok').checked = st.nok; $('#chg').checked = st.chg; $('#cnt').checked = st.cnt;
  apply();
})();
"""


def build_page(data: dict, frames: list[dict], notes: dict[str, str], vendor: dict[str, dict], vdir_name: str, built: str) -> str:
    e = html.escape

    def row(i: int, f: dict) -> str:
        v = vendor.get(f["key"])
        if v is not None and not v.get("none"):
            vcell = f"<figure><img class=iv loading=lazy alt='' src='{vdir_name}/{e(f['key'])}.jpg'><figcaption class=cv>{e(f['vcap'])}</figcaption></figure>"
        else:
            vcell = f"<figure><div class=ph>{e(f['vcap'])}</div></figure>"
        return (f"<div class=row id='f-{e(f['key'])}'><div class=rh><code>{e(f['stem'])}</code><span class=diff></span><span class=flag></span></div><div class=cells>"
                "<figure><img class=ib loading=lazy alt=''><figcaption class=cb></figcaption></figure>"
                "<figure><img class=is loading=lazy alt=''><figcaption class='cs'></figcaption></figure>"
                f"{vcell}<figure class=fc><img class=ic loading=lazy alt=''><figcaption class=cc></figcaption></figure></div></div>")

    body = []
    for sec, title, note in SECTIONS:
        idx = [i for i, f in enumerate(frames) if f["sec"] == sec]
        if not idx:
            continue
        head = f"<h2>{e(title)} <span class=stat>{e(note)}</span> <span class=stat id='stat-{sec}'></span></h2>"
        inner = ""
        for c in dict.fromkeys(frames[i]["cond"] for i in idx):
            rows = "".join(row(i, frames[i]) for i in idx if frames[i]["cond"] == c)
            h3 = "" if sec == "dave" else f"<h3 id='{e(c)}'>{e(notes.get(c, c))} <span class=tag>{e(c)}</span> <span class='stat gstat' data-c='{e(c)}'></span></h3>"
            inner += f"<div class=grp>{h3}{rows}</div>"
        body.append(f"<details id='sec-{sec}'><summary>{head}</summary>{inner}</details>" if sec == "dim1" else f"<section id='sec-{sec}'>{head}{inner}</section>")
    tabs = "".join(f"<button class=tab title='{e(v['name'])}: {e(v['note'])}'>{e(short_name(v['name']))}</button>" for v in data["vers"])
    opts = "<option value='-1'>nothing</option>" + "".join(f"<option value='{i}'>{e(v['name'])}</option>" for i, v in enumerate(data["vers"]))
    marks = ("<span class=lg><strong>pictures</strong></span>"
             "<span class=lg><b style='border:3px solid #FF8C00'></b><b style='border:3px solid #0078FF'></b>the detector's box, in the barrel's color</span>"
             "<span class=lg><b style='border:1px solid #3CDC3C'></b>a true barrel</span>"
             "<span class=lg><b style='border:2px dashed #FF2828'></b>a missed barrel</span>"
             "<span class=lg><b style='border:2px solid #FF2828;background:linear-gradient(45deg,transparent 42%,#FF2828 42%,#FF2828 58%,transparent 58%)'></b>a box that is not the one box on its barrel (red cross)</span>"
             "<span class=lg>click a picture to enlarge it; keys 1 to 9 change the tab</span>")
    return ("<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>Barrel detector versions</title><style>{CSS}</style></head><body>"
            f"<div class=bar><div class=barin><div class=line>{tabs}<label>compare with <select id=cmp>{opts}</select></label>"
            "<label><input type=checkbox id=nok> only frames that are not perfect</label>"
            "<label><input type=checkbox id=chg> only frames where the two differ</label>"
            "<label><input type=checkbox id=cnt> only frames where their counts differ</label><span class=mut id=shown></span></div>"
            "<div class=line><span id=note></span><span id=warn></span></div>"
            f"<div class=line id=legend></div><div class=line>{marks}</div></div></div>"
            "<main><h1>Barrel detector, every train frame, by version</h1>"
            f"<p class=mut>Built {e(built)}. Per row: the chosen version's boxes; its step view (which step painted each pixel); the vendor detector's boxes "
            "where a vendor file exists; with \"compare with\", the other version's boxes. A version with a piece of the logic blocks of 2026-12-12 and 2026-12-20 "
            "(the already-there rule, the one-sided stripe, stage 12 fits one barrel, the asymmetric pass, the lowest-row seam, the bottom-row table; "
            "the occluder's edge read from the photo, blue that follows the light, stage 11 on dark bands, the wider colors far from the table) "
            "has one more line under the step view: the boxes that piece added, changed or removed, against the same version run without it. "
            "Dave's two frames are for looking only: they have no truth, and no number is ever chosen from them. Counting: <code>counting.classify_frame</code> "
            "(found = same color, overlap at least 0.5, bottom edge within a tenth of the height; a loose box is on its barrel but fails that; "
            "a wrong box is on another color, a second box on a barrel, or on no barrel). Train frames only.</p>"
            f"<table class=sum id=sum></table>{''.join(body)}</main>"
            "<div id=lb hidden><img alt=''><div></div></div>"
            f"<script>const G = {json.dumps(data, separators=(',', ':'))};{JS}</script></body></html>")


def py_cap(name: str, n: int | None, r: list) -> str:
    """The caption of a boxes picture in plain text (the page's ``cap`` in JS says the same for a version)."""
    if n is None:
        return f"{name}: {r[4]} box{'' if r[4] == 1 else 'es'}"
    s = f"{name}: no barrel here" if n == 0 else f"{name}: found {r[0]} of {n}"
    s += f", {r[3]} wrong" if r[3] else (", no box" if n == 0 else ", 0 wrong")
    ex = ([f"{r[1]} loose"] if r[1] else []) + ([f"{r[2]} missed"] if r[2] else [])
    return s + (f" ({', '.join(ex)})" if ex else "")


def counts_of(row: dict) -> list[int]:
    """[found, loose, missed, wrong boxes, boxes] of a cached row."""
    if not row.get("st"):
        return [0, 0, 0, 0, len(row["boxes"])]
    g, b = row["st"]["gt"], row["st"]["boxes"]
    return [g.count("F"), g.count("O"), g.count("M"), sum(b.count(x) for x in "WSN"), len(b)]


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--versions", default="", help="comma list of version names (default: every spec that is not a live variant)")
    ap.add_argument("--out", default="", help=f"the folder to write (default {OUT})")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--live", action="store_true", help="also the live variants (spec with hints or track)")
    ap.add_argument("--fresh", action="store_true", help="render every picture again")
    ap.add_argument("--no-spot", action="store_true", help="trust the cache without running a few frames again")
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames (default folder: gallery_smoke)")
    ap.add_argument("--frames", default="", help="SMOKE TEST ONLY: just these train frames, a comma list (default folder: gallery_smoke)")
    ap.add_argument("--open", action="store_true", help="open the page when done (macOS)")
    a = ap.parse_args()
    t0 = time.time()
    specs = V.load()
    names = [n for n in a.versions.split(",") if n] or sorted((n for n, v in specs.items() if a.live or not is_live(v["spec"])),
                                                               key=lambda n: (specs[n].get("from") != "main", str(specs[n].get("from", "")), n))   # today first, then by date
    bad = [n for n in names if n not in specs]
    if bad:
        ap.error(f"no spec for {bad}; there are: {', '.join(specs)}")
    smoke = bool(a.limit or a.frames)
    out = Path(a.out) if a.out else (OUT.with_name("gallery_smoke") if smoke else OUT)
    (out / "v").mkdir(parents=True, exist_ok=True)

    frames, notes = frame_list(a.limit, tuple(s for s in a.frames.split(",") if s))
    train = [f["stem"] for f in frames if not f["path"]]
    truth = jg.load_truth(train)
    want = {f["key"]: gt_sig(None, True) if f["path"] else gt_sig(truth.gts[f["stem"]], truth.clean[f["stem"]]) for f in frames}

    # the cache: which pictures are there already
    vdirs, rows = {}, {}
    for n in names:
        d = out / "v" / f"{n}-{spec_hash(specs[n]['spec'])}"
        for old in (out / "v").glob(f"{n}-*"):
            if old != d and old.name.rsplit("-", 1)[0] == n:
                shutil.rmtree(old)                  # the same name with another spec: obsolete
        if a.fresh and d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True, exist_ok=True)
        vdirs[n], rows[n] = d, valid(read_rows(d), d, want, ("{}_b.jpg", "{}_s.jpg"))
    ven_dir = out / f"vendor_{RENDER}"
    for old in out.glob("vendor_*"):
        if old != ven_dir:
            shutil.rmtree(old)                      # drawn by an older RENDER
    if a.fresh and ven_dir.exists():
        shutil.rmtree(ven_dir)
    ven_dir.mkdir(parents=True, exist_ok=True)
    ven = {k: r for k, r in valid(read_rows(ven_dir), ven_dir, want, ("{}.jpg",)).items() if not r.get("none")}   # "no file" is asked again: cheap

    with Pool(a.jobs, initializer=cv2.setNumThreads, initargs=(1,)) as pool:
        if not a.no_spot:
            checks = []
            for n in names:
                have = [k for k in train if k in rows[n]]
                checks += [(n, k, row_sig(rows[n][k])) for k in have[::max(1, len(have) // SPOT)][:SPOT]]
            stale = sorted({n for n, _, same in pool.imap_unordered(spot, checks) if not same})
            for n in stale:
                print(f"{n}: the boxes of a cached frame changed (the code under the spec changed): rendering it again")
                rows[n] = {}
        tasks = [(n, str(vdirs[n]), f["key"], f["stem"], f["path"]) for n in names for f in frames if f["key"] not in rows[n]]
        for n in names:
            todo = sum(1 for t in tasks if t[0] == n)
            print(f"{n}: {len(rows[n])} frames cached, {todo} to render")
            write_rows(vdirs[n], rows[n])
        files = {n: (vdirs[n] / "rows.jsonl").open("a") for n in names}
        by_frame: dict[str, list] = {}
        for t in tasks:                             # one worker renders every version of a photo (render_frame)
            by_frame.setdefault(t[2], []).append(t)
        i = 0
        for rs in pool.imap_unordered(render_frame, list(by_frame.values()), chunksize=1):
            for r in rs:
                i += 1
                n = r.pop("name")
                rows[n][r["key"]] = r
                files[n].write(json.dumps(r) + "\n")
                files[n].flush()
                if i % 100 == 0 or i == len(tasks):
                    print(f"  {i} of {len(tasks)} pictures, {time.time() - t0:.0f} s", flush=True)
        for f in files.values():
            f.close()
        vt = [(str(ven_dir), s) for s in train if s not in ven]
        for r in pool.imap_unordered(render_vendor, vt, chunksize=8):
            ven[r["key"]] = r
        write_rows(ven_dir, ven)

    # the page
    for f in frames:
        gts = None if f["path"] else truth.gts[f["stem"]]
        f["n"] = None if gts is None else len(gts)
        v = ven.get(f["key"])
        f["vcap"] = "no vendor file" if v is None or v.get("none") == "FileNotFoundError" else \
            "the robot had no vendor data for this frame" if v.get("none") else py_cap("vendor", f["n"], counts_of(v))
    groups = {"normal": [f["stem"] for f in frames if f["sec"] == "normal"], "harsh": [f["stem"] for f in frames if f["sec"] == "harsh"],
              "dim1": [f["stem"] for f in frames if f["sec"] == "dim1"]}
    groups["scope"] = groups["normal"] + groups["harsh"]
    groups["all"] = groups["scope"] + groups["dim1"]
    data = {"lost": LOST, "groups": GROUPS, "frames": [{"k": f["key"], "s": f["sec"], "c": f["cond"], "n": f["n"]} for f in frames], "vers": []}
    md = ["# The gallery of detector versions", "", f"Built {time.strftime('%Y-%m-%d %H:%M')} by `experiments/versions/gallery.py`. The page: `index.html` in this folder (not committed).",
          "Counted per frame by `counting.classify_frame`; \"by placement\" counts each physical barrel once (`counting.tally`).", "",
          "| version | section | frames | barrels | found, per frame | by placement | loose box | missed | wrong boxes | perfect frames |", "|---|---|---|---|---|---|---|---|---|---|"]
    checks_md: list = []
    for n in names:
        sp = specs[n]["spec"]
        seen = list(dict.fromkeys(k for f in frames for k, *_ in rows[n][f["key"]].get("px", []) + rows[n][f["key"]].get("mk", [])))
        keys = legend_keys(sp, seen)
        kidx = {k: i for i, k in enumerate(keys)}
        pkeys = [k for k, _ in pieces_of(sp)]
        pidx = {k: i for i, k in enumerate(pkeys)}
        vrows = []
        for f in frames:
            r = rows[n][f["key"]]
            vrows.append(counts_of(r) + [row_sig(r), [[kidx[k], o, b] for k, o, b in r.get("px", []) if k in kidx], r.get("lost", 0), r.get("flag", ""),
                                         [[kidx[k], nb, nl] for k, nb, nl in r.get("mk", []) if k in kidx],
                                         [[pidx[k], *p] for k, *p in r.get("pc", []) if k in pidx], html.escape(r.get("note", ""))])
        counts = {f["stem"]: ct.FrameCount.from_dict({"stem": f["stem"], "clean": truth.clean[f["stem"]], **rows[n][f["key"]]["st"]}) for f in frames if not f["path"]}
        w = {}
        for g, stems in groups.items():
            try:
                t = ct.tally(counts, stems, truth.placements) if stems else None
                w[g] = None if t is None else [round(t.found_w, 2), t.placements, round(t.extra_w, 2)]
            except Exception:
                w[g] = None
        unknown = unknown_keys(sp)
        flagged = sum(1 for r in vrows if r[8])
        warn = "; ".join(filter(None, [
            (f"the step view does not know the key{'s' if len(unknown) > 1 else ''} {', '.join(unknown)} (newer than gallery.py): the boxes are this version's own, "
             "but that piece has no color or outline of its own in the step view") if unknown else "",
            f"{flagged} of {len(frames)} frames have a note on the step view" if flagged else ""]))
        data["vers"].append({"name": n, "note": specs[n].get("note", ""), "dir": f"v/{vdirs[n].name}", "legend": [[k, *step_style(k)[:1], *step_style(k)[2:], step_style(k)[1]] for k in keys],
                             "warn": warn, "rows": vrows, "w": w, "pieces": [PIECES[k][0] for k in pkeys]})
        # the check: the boxes drawn against the clean boxes the version's experiment stored; what each piece did
        sd = stored_dir(n, specs[n])
        st_path = ROOT / "results" / sd / "boxes.json" if sd else None
        if st_path is not None and st_path.exists():
            st = json.loads(st_path.read_text())
            comp = [s for s in train if s in st]
            differ = [s for s in comp if row_sig(rows[n][s]) != ";".join(sorted(f"{int(b[0])}:{','.join(str(int(v)) for v in b[1])}" for b in st[s]))]
            stored = (f"results/{sd}/boxes.json", len(comp), differ)
        else:
            stored = ("none stored" if sd is None else f"results/{sd}/boxes.json is not there", 0, [])
        pcs = [p for s in train for p in rows[n][s].get("pc", [])]
        tot = {k: [sum(p[j] for p in pcs if p[0] == k) for j in (1, 2, 3)] + [sum(1 for p in pcs if p[0] == k and any(p[1:]))] for k in pkeys}
        checks_md.append((n, stored, flagged, tot))
        at = {f["stem"]: r for f, r in zip(frames, vrows) if not f["path"]}
        for g, title in GROUPS:
            rs = [at[s] for s in groups[g]]
            if not rs:
                continue
            nb = sum(len(truth.gts[s]) for s in groups[g])
            perf = sum(1 for s in groups[g] if at[s][0] == len(truth.gts[s]) and at[s][3] == 0)
            md.append(f"| {n} | {title} | {len(rs)} | {nb} | {sum(r[0] for r in rs)} | {'' if not w[g] else f'{w[g][0]:.1f} of {w[g][1]}'} | {sum(r[1] for r in rs)} | {sum(r[2] for r in rs)} | {sum(r[3] for r in rs)} | {perf} |")
            if g == "all":
                print(f"{n}: found {sum(r[0] for r in rs)} of {nb} per frame" + (f", {w[g][0]:.1f} of {w[g][1]} placements" if w[g] else "") +
                      f", {sum(r[3] for r in rs)} wrong boxes, {perf} of {len(rs)} frames perfect" + (f"  [{warn}]" if warn else ""))
    md += ["", "## The check: the boxes drawn against the stored clean boxes, and the step view", "",
           "Per train photo, the boxes drawn here against the clean boxes the version's experiment stored (`check.py --clean`). A row has a note",
           "when the traced run behind the step view drew other boxes than the version, or could not run. Both are expected to be 0.", "",
           "| version | stored clean boxes | train photos compared | photos whose boxes differ | rows with a note on the step view |", "|---|---|---|---|---|"]
    for n, (where, nc, differ), flagged, _ in checks_md:
        md.append(f"| {n} | `{where}` | {nc} | {len(differ) if nc else ''} | {flagged} |")
        print(f"check {n}: boxes differ from the stored clean boxes on {len(differ)} of {nc} train photos ({where}); {flagged} rows with a note on the step view"
              + (f"; differ: {', '.join(differ[:6])}" if differ else ""))
    noted = [(n, f["stem"], rows[n][f["key"]]["flag"]) for n in names for f in frames if rows[n][f["key"]].get("flag")]
    if noted:
        md += ["", "## The rows with a note on the step view", "", "| version | frame | note |", "|---|---|---|"]
        md += [f"| {n} | {s} | {t} |" for n, s, t in noted[:300]] + ([f"| | | and {len(noted) - 300} more |"] if len(noted) > 300 else [])
    if any(tot for *_, tot in checks_md):
        md += ["", "## The pieces of 2026-12-12 and 2026-12-20, each against the same version run without it (train photos)", "",
               "| version | piece | boxes added | boxes changed | boxes removed | photos with a change |", "|---|---|---|---|---|---|"]
        for n, _, _, tot in checks_md:
            md += [f"| {n} | {PIECES[k][0]} | {a} | {c} | {r} | {nf} |" for k, (a, c, r, nf) in tot.items()]
    md += ["", "## The versions", "", "A tab carries the name it was asked for. A plain name (DECISIONS 2026-12-19) runs the spec of the version beside it.", "",
           "| version | runs the spec of | what it is |", "|---|---|---|"]
    md += [f"| {n} | {specs[n].get('alias', '')} | {specs[n].get('note', '')} |" for n in names]
    dave = [f for f in frames if f["path"]]
    if dave:
        md += ["", "## Dave's two frames (looking only: no truth, and no number is ever chosen from them)", "",
               "| version | " + " | ".join(f["stem"] for f in dave) + " |", "|---|" + "---|" * len(dave)]
        md += [f"| {n} | " + " | ".join(dave_words(rows[n][f["key"]]) for f in dave) + " |" for n in names]
    (out / "index.html").write_text(build_page(data, frames, notes, ven, ven_dir.name, time.strftime("%Y-%m-%d %H:%M")))
    (out / ("summary_smoke.md" if smoke else "summary.md")).write_text("\n".join(md) + "\n")     # a smoke test never writes summary.md
    n_ven = sum(1 for f in frames if ven.get(f["key"]) and not ven[f["key"]].get("none"))
    print(f"{len(frames)} frames ({len(frames) - len(train)} of Dave's), {len(names)} versions, vendor boxes on {n_ven} frames, {time.time() - t0:.0f} s")
    print(out / "index.html")
    if a.open:
        subprocess.run(["open", str(out / "index.html")])
    return 0


if __name__ == "__main__":
    sys.exit(main())
