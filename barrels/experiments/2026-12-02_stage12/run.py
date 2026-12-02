"""Stage 12, "colors from this frame": the judged run of every arm of PREREG.md.

Train frames only (``judge.run_many`` refuses anything else before an image is opened).

    python barrels/experiments/2026-12-02_stage12/run.py            # every arm, the LOPO arm, summary, sheets, gate
    python barrels/experiments/2026-12-02_stage12/run.py --no-gate

Outputs: results/2026-12-02_stage12/<arm>/ (judge.md, judge.json, changes.csv), summary.md, summary.json,
added.csv (every box stage 12 added, every arm), sheets/<arm>/*.png (not committed), gate_<arm>.txt.
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import datetime as dt
import json
import sys
import time
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
from barrels import counting as ct  # noqa: E402
from barrels import cv as bcv  # noqa: E402
from barrels import detect_types as dtp  # noqa: E402
from barrels import gate as gt  # noqa: E402
from barrels import io  # noqa: E402
from barrels import judge as jg  # noqa: E402
from barrels import pipeline as pl  # noqa: E402
from barrels import report as rp  # noqa: E402
from barrels import stage12 as s12  # noqa: E402
from barrels import worldmap_bridge as wb  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

OUT = HERE.parents[1] / "results" / "2026-12-02_stage12"
C = s12.Stage12Config
ARMS = {
    "F_all": C(),
    "F_near": C(region="near"),
    "F_edge": C(region="edge"),
    "H_all": C(method="hs"),
    "F_all_m035": C(match=0.35),
    "F_all_m065": C(match=0.65),
}
ELIGIBLE = ["F_all", "F_near", "F_edge", "H_all", "F_all_lopo"]
LOPO_FROM = {0.35: "F_all_m035", 0.5: "F_all", 0.65: "F_all_m065"}
BGR = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}


class Shared:
    """Today's path once per frame, shared by every arm; checked against the baseline's own boxes."""

    def __init__(self):
        self.stem, self.base, self.today = None, None, {}
        self.ms_base: dict[str, float] = {}

    def get(self, stem, frame) -> s12.Base:
        if self.stem != stem:
            self.stem, self.base = stem, s12.base(frame)
            ref = self.today[stem]
            if [(b.color, b.bbox) for b in self.base.boxes] != [(b.color, b.bbox) for b in ref]:
                raise AssertionError(f"{stem}: stage12.base differs from pipeline.detect_frame")
        return self.base


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-gate", action="store_true")
    args = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    frames = jg.train_frames()
    from barrels import conditions as cnd
    stems = frames[cnd.ORDINARY] + frames[cnd.EXTREME] + frames[cnd.UNLISTED]
    truth = jg.load_truth(stems)
    shared = Shared()
    today = jg.fixed_detector()

    def base_det(stem, frame):
        boxes = today(stem, frame)
        shared.today[stem] = boxes
        return boxes
    base_det.describe = today.describe
    extra_ms = Counter()
    added: list[dict] = []
    infos: dict[str, dict] = {}

    def make(name, cfg):
        S = s12.Stage12(cfg)

        def detect_frame(stem, frame):
            b = shared.get(stem, frame)
            t0 = time.perf_counter()
            r = S.run(frame, b)
            extra_ms[name] += 1000 * (time.perf_counter() - t0)
            infos.setdefault(name, {})[stem] = r.info
            for a in r.added:
                added.append({"arm": name, "stem": stem, "color": "orange" if a.color == ORANGE else "blue",
                              "bbox": " ".join(map(str, a.bbox))})
            return r.boxes
        detect_frame.describe = f"today + stage 12 {cfg}"
        return detect_frame

    dets = {"today": base_det} | {n: make(n, c) for n, c in ARMS.items()}
    t0 = time.time()
    runs = jg.run_many(dets, stems, truth)
    print(f"ran {len(stems)} frames x {len(dets)} in {time.time() - t0:.0f} s", flush=True)
    n = len(stems)
    timing = {"frames": n, "today_ms": 1000 * runs["today"].seconds / n,
              "stage12_extra_ms": {k: v / n for k, v in extra_ms.items()}}

    # the LOPO arm from the three match settings
    ordinary = frames[cnd.ORDINARY]

    def score(run, ss):
        t = ct.tally(run.counts, ss, truth.placements)
        return t.found_w - 2 * t.extra_w - 100 * t.clean_empty
    chosen = {}
    lopo = jg.Run("F_all_lopo", "F_all with match chosen leave one place out from 0.35 / 0.5 / 0.65")
    for place in sorted({ct.place_of(s) for s in stems}):
        rest = [s for s in ordinary if ct.place_of(s) != place]
        sc = {m: score(runs[a], rest) for m, a in LOPO_FROM.items()}
        best = max(sc.values())
        tied = [m for m in sc if abs(sc[m] - best) < 1e-9]
        m = 0.5 if 0.5 in tied else min(tied)
        chosen[place] = {"match": m, "scores": {str(k): round(v, 3) for k, v in sc.items()}}
        src = runs[LOPO_FROM[m]]
        for s in stems:
            if ct.place_of(s) == place:
                lopo.boxes[s], lopo.counts[s] = src.boxes[s], src.counts[s]
    lopo.seconds = runs["F_all"].seconds
    runs["F_all_lopo"] = lopo

    judgements = {}
    for name in list(ARMS) + ["F_all_lopo"]:
        j = jg.compare(runs["today"], runs[name], frames, truth, lopo=name == "F_all_lopo")
        jg.write(j, OUT / name)
        judgements[name] = j
        print(name, j.result, round(j.total[1].found_w - j.total[0].found_w, 2), flush=True)

    # summary
    rows = []
    for name, j in judgements.items():
        b, c = j.total
        g = sum(1 for ch in j.changes if ch.judged and ch.kind == "gained")
        lst = sum(1 for ch in j.changes if ch.judged and ch.kind == "lost")
        oth = sum(1 for ch in j.changes if ch.judged and ch.kind == "other")
        rows.append({"arm": name, "verdict": j.result, "found_w": round(c.found_w, 2), "base_found_w": round(b.found_w, 2),
                     "d_found_w": round(c.found_w - b.found_w, 2), "found": c.found, "base_found": b.found,
                     "gained": g, "lost": lst, "other": oth, "extra_w": round(c.extra_w, 2), "base_extra_w": round(b.extra_w, 2),
                     "empty": c.empty, "clean_empty": c.clean_empty, "base_empty": b.empty,
                     "places_moved": {p: round(t[1].found_w - t[0].found_w, 2) for p, t in j.places.items() if abs(t[1].found_w - t[0].found_w) > 1e-9},
                     "eligible": name in ELIGIBLE, "reason": j.verdict.reason})
    ok = [r for r in rows if r["eligible"] and r["verdict"] != jg.FAIL and r["empty"] == r["base_empty"]]
    best = None
    if ok:
        top = max(r["found_w"] for r in ok)
        near = [r for r in ok if top - r["found_w"] <= 0.5]
        lo = min(r["extra_w"] for r in near)
        best = next(r["arm"] for r in sorted(near, key=lambda r: ELIGIBLE.index(r["arm"])) if r["extra_w"] == lo)

    # miss groups of the barrels gained
    groups = {}
    with (HERE.parents[1] / "results" / "2026-12-02_miss_causes" / "misses.csv").open() as fh:
        for r in csv.DictReader(fh):
            bb = tuple(int(v) for v in r["bbox"].strip("[]").split(","))
            groups[(r["stem"], r["color"], bb)] = r["group"].split(" ")[0]
    gained_groups = {}
    for name, j in judgements.items():
        cnt = Counter()
        for ch in j.changes:
            if ch.kind == "gained":
                cnt[groups.get((ch.stem, ch.color, tuple(int(v) for v in ch.bbox)), "not in the miss list")] += 1
        gained_groups[name] = dict(cnt)

    # sheets: the best arm and F_all
    for name in dict.fromkeys([a for a in ("F_all", best) if a]):
        sheets(name, runs, judgements[name])

    gate_res = {}
    if not args.no_gate:
        for name in dict.fromkeys([a for a in (best, "F_all") if a]):
            cfg = ARMS["F_all"] if name == "F_all_lopo" else ARMS[name]
            if name == "F_all_lopo":
                ms = Counter(v["match"] for v in chosen.values()).most_common(1)[0][0]
                cfg = dataclasses.replace(cfg, match=ms)
            gate_res[name] = run_gate(name, cfg)

    summary = {"made": dt.date.today().isoformat(), "git": bcv.git_hash(), "rows": rows, "best": best,
               "lopo_chosen": chosen, "timing": timing, "gained_groups": gained_groups, "gate": gate_res}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1, default=str) + "\n")
    with (OUT / "added.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, ["arm", "stem", "color", "bbox"])
        w.writeheader()
        w.writerows(added)
    write_summary(summary)
    print((OUT / "summary.md").read_text())
    return 0


def run_gate(name: str, cfg: s12.Stage12Config) -> dict:
    """Never-regress: today's report path with pipeline.detect_frame replaced by today + stage 12 (``cfg``)."""
    orig = pl.detect_frame

    def patched(frame, model=None, cam=None, det_cfg=None, *, contrast=True, mask=None, log=None):
        if not contrast:
            return orig(frame, model, cam, det_cfg, contrast=False, mask=mask, log=log)
        return s12.Stage12(cfg, model, cam, det_cfg).run(frame).boxes
    pl.detect_frame = patched
    try:
        arm = rp.Arm("candidate", wb.DEFAULT_MODEL)
        rep = rp.make_report(arm, arm)
        now = gt.snapshot(rep, made=dt.date.today().isoformat())
    finally:
        pl.detect_frame = orig
    res = gt.compare(gt.load_baseline(), now, gt.load_protected(), gt.load_margins())
    text = gt.format_gate(res, title=f"NEVER-REGRESS CHECK: today + stage 12 ({name})")
    (OUT / f"gate_{name}.txt").write_text(text + "\n")
    print(text, flush=True)
    return {"passed": bool(res.passed), "lower": list(res.lower)}


def _boxes(img, bs, th, col=None, dashed=False):
    for b in bs:
        x0, y0, x1, y1 = (int(v) for v in b.bbox)
        c = col or BGR[b.color]
        if dashed:
            for x in range(x0, x1, 6):
                cv2.line(img, (x, y0), (min(x + 3, x1 - 1), y0), c, 1)
                cv2.line(img, (x, y1 - 1), (min(x + 3, x1 - 1), y1 - 1), c, 1)
            for y in range(y0, y1, 6):
                cv2.line(img, (x0, y), (x0, min(y + 3, y1 - 1)), c, 1)
                cv2.line(img, (x1 - 1, y), (x1 - 1, min(y + 3, y1 - 1)), c, 1)
        else:
            cv2.rectangle(img, (x0, y0), (x1 - 1, y1 - 1), c, th)


def sheets(name: str, runs: dict, j) -> None:
    """One picture per frame where the arm changed a barrel or a box: left today, right the arm (added boxes thick),
    truth dotted white in both; and a contact sheet of them all at half size."""
    out = OUT / "sheets" / name
    out.mkdir(parents=True, exist_ok=True)
    stems = sorted({c.stem for c in j.changes} | {b["stem"] for b in j.box_changes})
    tiles = []
    for s in stems:
        frame = jg.load_frame(s)
        gts = j.truth.gts[s]
        before, after = runs["today"].boxes[s], runs[name].boxes[s]
        new = [b for b in after if b.source == s12.SOURCE]
        L, R = frame.bgr.copy(), frame.bgr.copy()
        for img in (L, R):
            _boxes(img, gts, 1, (255, 255, 255), dashed=True)
        _boxes(L, before, 1)
        _boxes(R, [b for b in after if b.source != s12.SOURCE], 1)
        _boxes(R, new, 3)
        ch = [f"{c.color}:{c.before}->{c.after}" for c in j.changes if c.stem == s]
        row = np.hstack([L, np.full((L.shape[0], 4, 3), 255, np.uint8), R])
        cv2.rectangle(row, (0, 0), (row.shape[1], 14), (0, 0, 0), -1)
        cv2.putText(row, f"{s}  today | {name}  {' '.join(ch)}"[:150], (3, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1, cv2.LINE_AA)
        cv2.imwrite(str(out / f"{s}.png"), row)
        tiles.append(cv2.resize(row, (row.shape[1] // 2, row.shape[0] // 2)))
    for k in range(0, len(tiles), 8):
        cv2.imwrite(str(out / f"_sheet_{k // 8:02d}.png"), np.vstack(tiles[k:k + 8]))


def write_summary(sm: dict) -> None:
    L = [f"# Stage 12, colors from this frame: summary ({sm['made']})", "",
         "Plan: `experiments/2026-12-02_stage12/PREREG.md`. Train frames only; the judge against today's `pipeline.detect_frame`.", "",
         "| arm | verdict | found (of 219) | change | per frame | gained | lost | box off <-> missed | boxes not on their barrel | boxes on empty frames (clean) | stage 12 ms/frame |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    t = sm["timing"]
    for r in sm["rows"]:
        ms = t["stage12_extra_ms"].get(r["arm"], t["stage12_extra_ms"].get("F_all") if r["arm"] == "F_all_lopo" else None)
        L.append(f"| `{r['arm']}`{'' if r['eligible'] else ' (sensitivity)'} | {r['verdict']} | {r['found_w']} | {r['d_found_w']:+.2f} | "
                 f"{r['base_found']} -> {r['found']} | {r['gained']} | {r['lost']} | {r['other']} | {r['base_extra_w']} -> {r['extra_w']} | "
                 f"{r['base_empty']} -> {r['empty']} ({r['clean_empty']}) | {ms:.0f} |")
    L += ["", f"Today's path: {t['today_ms']:.0f} ms/frame in this run ({t['frames']} frames; the laptop shared with other runs).",
          "", f"**Best arm (PREREG rule):** {sm['best'] or 'none'}", "", "Places that moved (placements):", ""]
    for r in sm["rows"]:
        L.append(f"- `{r['arm']}`: {r['places_moved'] or 'none'}")
    L += ["", "LOPO choice of `match` per held place:", ""]
    for p, v in sm["lopo_chosen"].items():
        L.append(f"- {p}: {v['match']} (scores {v['scores']})")
    L += ["", "Barrels gained, by miss group (`results/2026-12-02_miss_causes/misses.csv`):", ""]
    for a, g in sm["gained_groups"].items():
        L.append(f"- `{a}`: {g or 'none'}")
    if sm["gate"]:
        L += ["", "Never-regress:", ""]
        for a, g in sm["gate"].items():
            L.append(f"- `{a}`: {'PASS' if g['passed'] else 'FAIL'}; lower inside the margin: {g['lower'] or 'none'} (`gate_{a}.txt`)")
    (OUT / "summary.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
