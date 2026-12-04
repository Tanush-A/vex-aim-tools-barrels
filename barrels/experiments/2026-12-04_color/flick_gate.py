"""A flicker gate, as an experiment (not yet in tools/report.py): an arm against today on the flicker yardstick
(experiments/2026-12-03_flicker/metric.py: results/2026-12-03_flicker/metric_<arm>.json, rec_<arm>.json).

FAIL when the arm is worse than today in any of
- the share of barrels that flicker under photo noise (found in some of 11 runs, not all), of the barrels ever found;
- what the live view shows under photo noise: on/off changes, jumps;
- the recordings: raw gaps, raw one-frame boxes, shown on/off changes.
Jumps on the recordings are not gated: the camera moves in four of the six (rec_jumps.py). No margins yet: a number
is "worse" when it is higher at all.    python flick_gate.py N10S1H2T ..."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2] / "results" / "2026-12-03_flicker"


def load(arm):
    s = json.loads((R / f"metric_{arm}.json").read_text())
    S, B = s["summary"], [b for r in s["noise"] for b in r["barrels"]]
    rec = S["rec"] if S.get("rec") else json.loads((R / f"rec_{arm}.json").read_text())
    ever = sum(1 for b in B if b["n_found"] > 0)
    return {"flicker share": S["flickering"] / max(1, ever), "shown on/off (noise)": S["shown_flips"], "shown jumps (noise)": S["shown_jumps"],
            "rec gaps": sum(r["gaps"] for r in rec), "rec one-frame boxes": sum(r["blips"] for r in rec), "rec shown on/off": sum(r["shown_onoff"] for r in rec),
            "_flickering": S["flickering"], "_ever": ever}


base = load("base")
for arm in sys.argv[1:]:
    a = load(arm)
    worse = [k for k in base if not k.startswith("_") and a[k] > base[k] + 1e-9]
    print(f"{arm:10s} {'FAIL' if worse else 'PASS'}  flickering {a['_flickering']} of {a['_ever']} ever found ({100 * a['flicker share']:.1f} %; today {base['_flickering']} of {base['_ever']}, {100 * base['flicker share']:.1f} %)  "
          + "  ".join(f"{k} {a[k]} (today {base[k]})" for k in list(base)[1:6]) + (f"  WORSE: {worse}" if worse else ""))
