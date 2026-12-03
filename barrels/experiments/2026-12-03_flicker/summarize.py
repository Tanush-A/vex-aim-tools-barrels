"""Group the flips of run.py by cause: one cause per flickering barrel (the most common among its lost runs), and per
gap in the recordings. Writes results/2026-12-03_flicker/summary.md. Measuring only."""
from __future__ import annotations

import json
import sys
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-03_flicker"
MIN = 1.15


def cause(r: dict) -> str:
    if r["what"] == "box off":
        d = [int(v) for v in re.findall(r"-?\d+", r["values"].split(" by ")[0])]
        big = max(abs(v) for v in d) > 0.15 * r["height"]
        return "box moves a lot (over 15% of its height)" if big else "box moves a little, across the scoring tolerance"
    c11 = r.get("c11", "")
    pre = "wrong-color box on it; " if r["what"] == "wrong color box" else ""
    first = "color step lost a color" if r["check"].startswith("color step") else "stages 1-10 drop it (" + r["check"][5:] + ")"
    if c11.startswith("11 no candidate") or c11.startswith("11 suppressed"):
        st = float(re.search(r"best strength=([\d.]+)", r["v11"]).group(1))
        sh = float(re.search(r"best share=([\d.]+)", r["v11"]).group(1))
        if st >= MIN - 0.1:
            s = "stage 11 strength just under 1.15"
        elif sh >= 0.5 and st >= 0.5 * MIN:
            s = "stage 11 strength well under 1.15"
        else:
            s = "stage 11 sees no stripe"
    elif "orange_min" in c11:
        s = "stage 11 refused: stripe or body not reddish enough (orange_min)"
    elif "found_already" in c11:
        s = "stage 11 refused: its stripe point is inside another barrel's box"
    elif "extent" in c11:
        s = "stage 11 refused: " + c11.split(": ")[1]
    elif "painted" in c11:
        s = "stage 11 painted it, the re-run drops it"
    else:
        s = c11
    return pre + first + "; " + s


def main() -> int:
    global OUT
    if len(sys.argv) > 1:
        OUT = OUT / f"diag_{sys.argv[1]}"
    N = json.loads((OUT / "noise_rows.json").read_text())
    Rr = json.loads((OUT / "rec_rows.json").read_text())
    per = defaultdict(list)
    info = {}
    for r in N:
        if r["kind"] == "flip":
            k = (r["stem"], tuple(r["gt"]))
            per[k].append(cause(r))
            info[k] = r
    n_true = len({(r["stem"], tuple(r["gt"])) for r in N if r["kind"] in ("steady", "never", "flip")})
    dom = Counter()
    places = defaultdict(Counter)
    for k, cs in per.items():
        c = Counter(cs).most_common(1)[0][0]
        dom[c] += 1
        places[c][info[k]["place"]] += 1
    md = ["# Flicker, part (b): which checks flip a barrel (2026-12-03)", "",
          "Measuring only. `experiments/2026-12-03_flicker/run.py` (traces) and `summarize.py` (this file). Train frames: each "
          f"frame clean and under 10 photo-noise seeds (11 runs). {n_true} true barrels (per frame); **{len(per)} flicker** (found in "
          "some runs, not in others). One cause per barrel: the most common among its lost runs.", "",
          "| cause | barrels | places |", "|---|---|---|"]
    for c, n in dom.most_common():
        md.append(f"| {c} | {n} | " + ", ".join(f"{p} {m}" for p, m in places[c].most_common()) + " |")
    ex = [r for r in N if r["kind"] == "extra"]
    md += ["", f"**Boxes on no barrel:** {len(ex)} distinct, {sum(1 for r in ex if r['n_found'] < r['n_runs'])} come and go. Drawn by: "
           + ", ".join(f"{k} {v}" for k, v in Counter(r["found_by"] for r in ex if r["n_found"] < r["n_runs"]).most_common()) + "."]
    md += ["", "## The recordings (tm rec, not in any split)", "",
           "A gap = a barrel with a box in frame t-1 and t+1 and none on it in frame t. A blip = a box in frame t only.", "",
           "| recording | frames | gaps | blips | causes of the gaps |", "|---|---|---|---|---|"]
    for s in sorted({r["seq"] for r in Rr}):
        rs = [r for r in Rr if r["seq"] == s]
        gaps = [r for r in rs if r["kind"] == "gap"]
        blips = [r for r in rs if r["kind"] == "blip"]
        frames = [r for r in rs if r["kind"] == "summary"][0]["frames"]
        cs = Counter(cause({**r, "values": r.get("values", "")}) for r in gaps)
        md.append(f"| {s} | {frames} | {len(gaps)} | {len(blips)} ({', '.join(f'{k} {v}' for k, v in Counter(r['found_by'] for r in blips).most_common())}) | "
                  + "; ".join(f"{k} ({v})" for k, v in cs.most_common()) + " |")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
