#!/usr/bin/env python3
"""L-f: Dave's two frames (``~/Downloads/robot_snap0.png``, ``robot_snap2.png``). LOOKING ONLY: a private test; no number
is chosen here, and nothing this script prints is read by the fit (``fit.py`` reads train frames only).

    python dave.py parts                      # the part-by-rule reading of step 1 and stage 11's two sides, per barrel
    python dave.py boxes NAME [NAME ...]      # the boxes of versions (after the build), and the asymmetric candidates

The barrels' boxes below were drawn by eye on the two pictures (no label files exist for them). The rows of each part
come from the top of the box alone (the bottoms are in shadow or cut by the frame). Writes results/2026-12-12_lf_warm/dave.md
(``parts``) or dave_boxes.md (``boxes``).
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure as M  # noqa: E402

from barrels import contrast as cn, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

FRAMES = {
    "robot_snap0": [("orange", (212, 226, 438, 480))],
    "robot_snap2": [("blue", (18, 198, 205, 395)), ("orange", (228, 198, 410, 415))],
}
RULES = (("fixed", "fixed colors"), ("dark", "left: too dark"), ("hue_only", "left: hue"), ("sat_only", "left: saturation"), ("hue_sat", "left: hue and saturation"),
         ("s11", "+ stage 11"), ("r1_final", "R1 final (edge, stage 12)"), ("s12_new", "of it stage 12"), ("n_corr", "fixed, corrected picture"),
         ("n_sized", "+ wider windows in patches"), ("n_final", "N10S1 final"), ("wide_px", "wider windows, every pixel"))


def load(name: str):
    path = Path.home() / "Downloads" / f"{name}.png"
    bgr = cv2.imread(str(path))
    if bgr is None:
        raise SystemExit(f"{path} is not there")
    return pl.Frame.from_image(bgr)


def parts() -> str:
    M.setup()
    L = ["# Dave's two frames: what each rule paints, per barrel part (LOOKING ONLY; no number is chosen here)", "",
         "Boxes drawn by eye; part rows from the top of the box and the camera geometry. Shares are of the part's pixels, painted in the part's own color.", ""]
    for name, boxes in FRAMES.items():
        frame = load(name)
        gts = [Barrel(color=ORANGE if c == "orange" else BLUE, bbox=b, source="gt") for c, b in boxes]
        r = M.read_frame(frame, gts, {}, top_only=True, grid=False)
        for b in r["barrels"]:
            L += [f"## {name}, the {b['color']} barrel {tuple(b['bbox'])} (distance read {b['d_mm']:.0f} mm, {b['width_pred']:.0f} px wide)", "",
                  "| part (paint) | pixels | hue / sat / value (medians) | " + " | ".join(t for _, t in RULES) + " |", "|---|---|---|" + "---|" * len(RULES)]
            for p in M.PARTS:
                v = b["parts"][p]
                if not v["n"]:
                    L.append(f"| {p} | 0 | | " + " | " * len(RULES))
                    continue
                L.append(f"| {p} ({v['want']}) | {v['n']} | {v['hue_med']:.0f} / {v['sat_med']:.0f} / {v['val_med']:.0f} | "
                         + " | ".join(f"{100 * v[k] / v['n']:.0f} %" for k, _ in RULES) + " |")
            s = b["sides"]
            if s.get("cut"):
                L += ["", f"Stage 11 at the stripe (row {s['row']}): not read, the frame cuts one of the row's three bands.", ""]
            else:
                cells = {k: s.get("cell_" + k) for k in ("upper", "stripe", "lower")}
                txt = ", ".join(f"{k} {v:+.2f}" if v is not None else f"{k} unreadable" for k, v in cells.items())
                L += ["", f"Stage 11 at the stripe (row {s['row']}): the channel reads {txt} (usable pixels: upper {s['use_upper']:.0%}, stripe {s['use_stripe']:.0%}, "
                      f"lower {s['use_lower']:.0%}). Over the window: against above {s['up']:.2f}, against below {s['low']:.2f}; stage 11's own strength "
                      f"{s['strength']:.2f} (floor 1.15), share {s['share']:.2f}.", ""]
    return "\n".join(L)


def boxes(names) -> str:
    sys.path.insert(0, str(HERE.parent / "versions"))
    import versions as V
    L = ["# Dave's two frames: the boxes of each version (LOOKING ONLY)", ""]
    for name in FRAMES:
        frame = load(name)
        L += [f"## {name}", ""]
        for n in names:
            d = V.make(n)
            got = d.still([frame]) if getattr(d, "still", None) else d(frame)
            L.append(f"- `{n}`: " + ("; ".join(f"{M.CNAME[b.color]} {tuple(int(v) for v in b.bbox)} ({b.source})" for b in got) or "no box"))
        L.append("")
    return "\n".join(L)


def cands() -> str:
    """What stage 11 and the asymmetric pass see on the two frames with the numbers ALREADY fixed on train (the pick and
    the wood desk fold): every candidate, its strength and what refused it. Nothing here feeds back into a number."""
    from dataclasses import replace
    L = ["# Dave's two frames: the candidates of stage 11 and of the asymmetric pass (LOOKING ONLY; numbers fixed on train before)", ""]
    for name in FRAMES:
        frame = load(name)
        L += [f"## {name}", ""]
        for tag, s, w in (("the pick", 1.15, 0.95), ("the wood desk fold", 1.3, 0.8)):
            log: list = []
            got = pl.detect_frame(frame, contrast_cfg=replace(cn.ContrastConfig(), x_asym=True, x_asym_strong=s, x_asym_weak=w), log=log)
            L.append(f"- {tag} (upper {s}, lower {w}): boxes " + ("; ".join(f"{M.CNAME[b.color]} {tuple(int(v) for v in b.bbox)} ({b.source})" for b in got) or "none"))
            for e in log:
                if isinstance(e, dict) and e.get("stage") in ("contrast", "contrast_asym"):
                    L.append(f"  - {e['stage']}: {M.CNAME[e['color']]} at ({e['x']}, {e['row']}), strength {e['strength']}, "
                             f"{'refused: ' + ', '.join(e['reasons']) if e['reasons'] else 'painted ' + str(e['painted']) + ' px'}")
        L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "parts"
    text = parts() if cmd == "parts" else cands() if cmd == "cands" else boxes(sys.argv[2:])
    M.OUT.mkdir(parents=True, exist_ok=True)
    (M.OUT / {"parts": "dave.md", "cands": "dave_cands.md"}.get(cmd, "dave_boxes.md")).write_text(text + "\n")
    print(text)
