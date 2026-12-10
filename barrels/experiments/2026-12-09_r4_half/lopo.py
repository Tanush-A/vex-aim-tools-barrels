"""R4: the candidate HP judged leaving one place out (PREREG.md, Part 2).

HP has one number chosen on the train frames: a half-pass candidate is kept when its stripe run is narrower than
0.7 W. Here the number is picked again for each held-out place, from the other places only, with no labels: the
middle of the widest gap between 0.3 and 1.0 W in the run widths of ALL boxes the half pass adds with no check
(results/2026-12-09_r4_half/half_H0.json, clean and noise runs, of the frames of the other places).

    python tools/judge.py --cand-fit experiments/2026-12-09_r4_half/lopo.py:fit_today --name r4_HP_lopo_today
    python tools/judge.py --cand-fit experiments/2026-12-09_r4_half/lopo.py:fit_R1 --base-callable experiments/2026-12-09_r4_half/lopo.py:base_R1 --name r4_HP_lopo_R1
Each pick is appended to results/2026-12-09_r4_half/lopo_picks.json. EXPERIMENT ONLY."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "results" / "2026-12-09_r4_half"
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

LO, HI = 0.3, 1.0
_ROWS: list = []
_BASE: dict = {}


def pick(base: str, train_stems) -> tuple[float, float, float]:
    """(the number, the gap's lower end, its upper end) from the half-pass boxes of ``train_stems``."""
    if not _ROWS:
        _ROWS.extend(json.loads((OUT / "half_H0.json").read_text())["rows"])
    train = set(train_stems)
    w = sorted(r["cand"]["run"]["width"] for r in _ROWS if r["base"] == base and r["stem"] in train and r["cand"] and LO <= r["cand"]["run"]["width"] <= HI)
    if len(w) < 2:
        raise ValueError("under two half-pass boxes in the training places: no gap to read")
    _, a, b = max((b - a, a, b) for a, b in zip(w, w[1:]))
    return (a + b) / 2, a, b


def _fit(base: str):
    def fit(train_stems, held_place):
        thr, a, b = pick(base, train_stems)
        p = OUT / "lopo_picks.json"
        picks = json.loads(p.read_text()) if p.exists() else []
        picks.append({"base": base, "held": held_place, "pick": round(thr, 4), "gap": [round(a, 4), round(b, 4)]})
        p.write_text(json.dumps(picks, indent=1))
        sp = dict(V.spec(base))
        sp["contrast"] = {**sp.get("contrast", {}), "x_half": True, "x_half_part": round(thr, 4)}
        d = V.make(sp)

        def detect_frame(stem, frame):
            return d(frame)
        detect_frame.describe = f"{base} + the half pass, run under {thr:.3f} W (picked without {held_place}: the gap {a:.2f} to {b:.2f})"
        return detect_frame
    return fit


def _base(base: str):
    def detect_frame(stem, frame):
        if base not in _BASE:
            _BASE[base] = V.make(base)
        return _BASE[base](frame)
    detect_frame.describe = f"the version {base}"
    return detect_frame


fit_today, fit_R1, fit_N10S1 = _fit("today"), _fit("R1"), _fit("N10S1")
base_R1, base_N10S1 = _base("R1"), _base("N10S1")
