"""Stage 12, round 2 (PREREG.md, addendum): F_all with the guards G1, G2, G3 and all three. Train frames only.

    python barrels/experiments/2026-12-02_stage12/run2.py

Outputs: results/2026-12-02_stage12/round2/<arm>/ (judge.md, judge.json, changes.csv), summary.md, summary.json,
added.csv, refused.csv, sheets/<arm>/*.png (not committed), gate_<arm>.txt.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import time
from collections import Counter

import run as R
from run import C, jg, ct, s12, bcv

OUT = R.OUT / "round2"
R.OUT = OUT                           # sheets and run_gate write here
G1 = dict(g_extent=True)
G2 = dict(g_table=True)
G3 = dict(g_trust=True)
ARMS = {
    "F_all": C(),                     # round 1 again (reference: must reproduce +6.11)
    "F_G1": C(**G1),
    "F_G2": C(**G2),
    "F_G3": C(**G3),
    "F_G123": C(**G1, **G2, **G3),
}
ELIGIBLE = ["F_G1", "F_G2", "F_G3", "F_G123"]


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    from barrels import conditions as cnd
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY] + frames[cnd.EXTREME] + frames[cnd.UNLISTED]
    truth = jg.load_truth(stems)
    shared = R.Shared()
    today = jg.fixed_detector()

    def base_det(stem, frame):
        boxes = today(stem, frame)
        shared.today[stem] = boxes
        return boxes
    base_det.describe = today.describe
    extra_ms, added, refused = Counter(), [], []

    def make(name, cfg):
        S = s12.Stage12(cfg)

        def detect_frame(stem, frame):
            b = shared.get(stem, frame)
            t0 = time.perf_counter()
            r = S.run(frame, b)
            extra_ms[name] += 1000 * (time.perf_counter() - t0)
            for a in r.added:
                added.append({"arm": name, "stem": stem, "color": "orange" if a.color == R.ORANGE else "blue", "bbox": " ".join(map(str, a.bbox))})
            for bb, why in r.info.get("refused", []):
                refused.append({"arm": name, "stem": stem, "bbox": " ".join(map(str, bb)), "why": why})
            if r.info.get("trust") is False:
                refused.append({"arm": name, "stem": stem, "bbox": "", "why": "trust (frame skipped)"})
            return r.boxes
        detect_frame.describe = f"today + stage 12 {cfg}"
        return detect_frame

    runs = jg.run_many({"today": base_det} | {n: make(n, c) for n, c in ARMS.items()}, stems, truth)
    n = len(stems)
    timing = {"frames": n, "today_ms": 1000 * runs["today"].seconds / n, "stage12_extra_ms": {k: v / n for k, v in extra_ms.items()}}
    judgements, rows = {}, []
    for name in ARMS:
        j = jg.compare(runs["today"], runs[name], frames, truth)
        jg.write(j, OUT / name)
        judgements[name] = j
        b, c = j.total
        rows.append({"arm": name, "verdict": j.result, "found_w": round(c.found_w, 2), "base_found_w": round(b.found_w, 2),
                     "d_found_w": round(c.found_w - b.found_w, 2), "found": c.found, "base_found": b.found,
                     "gained": sum(1 for ch in j.changes if ch.judged and ch.kind == "gained"),
                     "lost": sum(1 for ch in j.changes if ch.judged and ch.kind == "lost"),
                     "other": sum(1 for ch in j.changes if ch.judged and ch.kind == "other"),
                     "extra_w": round(c.extra_w, 2), "base_extra_w": round(b.extra_w, 2), "empty": c.empty, "clean_empty": c.clean_empty,
                     "base_empty": b.empty, "eligible": name in ELIGIBLE,
                     "places_moved": {p: round(t[1].found_w - t[0].found_w, 2) for p, t in j.places.items() if abs(t[1].found_w - t[0].found_w) > 1e-9}})
        print(name, j.result, rows[-1]["d_found_w"], rows[-1]["extra_w"], flush=True)
    ok = [r for r in rows if r["eligible"] and r["verdict"] != jg.FAIL and r["empty"] == r["base_empty"]]
    order = sorted(ok, key=lambda r: (-r["found_w"], r["extra_w"], ELIGIBLE.index(r["arm"])))
    best = None
    if ok:
        top = order[0]["found_w"]
        near = [r for r in ok if top - r["found_w"] <= 0.5]
        best = sorted(near, key=lambda r: (r["extra_w"], ELIGIBLE.index(r["arm"])))[0]["arm"]
    gate_res = {}
    queue = [best] + [r["arm"] for r in order if r["arm"] != best] if best else []
    for name in queue:                # the best first; if it fails, the next by found (PREREG addendum)
        gate_res[name] = R.run_gate(name, ARMS[name])
        if gate_res[name]["passed"]:
            break
    for name in dict.fromkeys(["F_G123"] + [a for a in gate_res]):
        R.sheets(name, runs, judgements[name])
    groups = {}
    with (R.HERE.parents[1] / "results" / "2026-12-02_miss_causes" / "misses.csv").open() as fh:
        for r in csv.DictReader(fh):
            groups[(r["stem"], r["color"], tuple(int(v) for v in r["bbox"].strip("[]").split(",")))] = r["group"].split(" ")[0]
    gg = {a: dict(Counter(groups.get((ch.stem, ch.color, tuple(int(v) for v in ch.bbox)), "not in the miss list")
                          for ch in j.changes if ch.kind == "gained")) for a, j in judgements.items()}
    sm = {"made": dt.date.today().isoformat(), "git": bcv.git_hash(), "rows": rows, "best": best, "lopo_chosen": {},
          "timing": timing, "gained_groups": gg, "gate": gate_res}
    (OUT / "summary.json").write_text(json.dumps(sm, indent=1, default=str) + "\n")
    for fn, data, keys in (("added.csv", added, ["arm", "stem", "color", "bbox"]), ("refused.csv", refused, ["arm", "stem", "bbox", "why"])):
        with (OUT / fn).open("w", newline="") as fh:
            w = csv.DictWriter(fh, keys)
            w.writeheader()
            w.writerows(data)
    R.write_summary(sm)
    print((OUT / "summary.md").read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
