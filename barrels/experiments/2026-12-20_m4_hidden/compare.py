#!/usr/bin/env python3
"""M4 (2026-12-20): the one table of the judged versions. Opens no image and runs no detector: it reads

- ``find.json`` (``find.py``): the boxes of the three bases on the 261 clean train photos, and every label's flags;
- ``clean_vs_<base>/<name>/boxes.json`` and ``judge_vs_<base>.json``, written by ``experiments/versions/check.py --clean``
  (the judge's own clean run of each new version);
- the labels, to give every stored box and barrel its state (``counting.classify_frame``, ``counting.tally``).

    python compare.py            # writes results/2026-12-20_m4_hidden/compare.md and prints it
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import find as F  # noqa: E402

from barrels import counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

OUT = F.OUT
BASE_DIR = {"Current": ("clean_vs_Current", "today"), "No-correction": ("clean_vs_No-correction", "No-correction"),
            "With-correction": ("clean_vs_With-correction", "With-correction")}
FIXES = ("occluder-edge", "occluder-edge-slack")
OFF = (ct.WRONG, ct.SECOND, ct.NOTHING)


def light(stem: str) -> str:
    c = ct.condition_of(stem)
    return "normal" if c in F.NORMAL else "dim1" if c in F.DIM1 else "harsh"


def boxes_of_find(d: dict, name: str) -> dict:
    return {s: [Barrel(color=int(r[0]), bbox=tuple(int(v) for v in r[1:5]), source=str(r[5])) for r in rows] for s, rows in d["boxes"][name].items()}


def boxes_of_check(path: Path) -> dict:
    return {s: [Barrel(color=int(c), bbox=tuple(int(v) for v in bb), source=str(src)) for c, bb, src in rows] for s, rows in json.loads(path.read_text()).items()}


def row(boxes: dict, truth, info: dict) -> dict:
    stems = sorted(boxes)
    fc = {s: ct.classify_frame(s, boxes[s], truth.gts[s], truth.clean[s]) for s in stems}
    scope = [s for s in stems if light(s) != "dim1"]
    st = {(s, gi): x for s in stems for gi, x in enumerate(fc[s].gt)}
    normal = [k for k in st if light(k[0]) == "normal"]
    hid_n = [k for k in normal if "occluded" in info[k]["flags"]]
    hid_h = [k for k in st if light(k[0]) == "harsh" and "occluded" in info[k]["flags"]]
    n_pl = Counter(tuple(info[k]["placement"]) for k in hid_h)
    return {"fc": fc, "st": st, "judge": ct.tally(fc, stems, truth.placements).found_w, "scope": ct.tally(fc, scope, truth.placements).found_w,
            "normal": sum(st[k] == ct.FOUND for k in normal), "n_normal": len(normal),
            "hid_n": sum(st[k] == ct.FOUND for k in hid_n), "n_hid_n": len(hid_n),
            "hid_h": sum(st[k] == ct.FOUND for k in hid_h), "n_hid_h": len(hid_h),
            "hid_h_w": sum(1 / n_pl[tuple(info[k]["placement"])] for k in hid_h if st[k] == ct.FOUND), "n_hid_h_w": len(n_pl),
            "off_raw": sum(sum(x in OFF for x in fc[s].boxes) for s in scope),
            "empty_clean": sum(len(boxes[s]) for s in scope if not truth.gts[s] and truth.clean[s]),
            "empty_clut": sum(len(boxes[s]) for s in scope if not truth.gts[s] and not truth.clean[s])}


def main() -> int:
    d = json.loads((OUT / "find.json").read_text())
    stems = sorted(d["boxes"][d["versions"][0]])
    truth = jg.load_truth(stems)
    info = {(b["stem"], b["gi"]): b for b in d["barrels"]}
    boxes = {n: boxes_of_find(d, n) for n in d["versions"]}
    judge = {}
    for base, (sub, bname) in BASE_DIR.items():
        for fix in FIXES:
            n = f"{base}+{fix}"
            if (OUT / sub / n / "boxes.json").exists():
                boxes[n] = boxes_of_check(OUT / sub / n / "boxes.json")
                judge[n] = json.loads((OUT / sub / n / f"judge_vs_{bname}.json").read_text())["clean"]
    rows = {n: row(b, truth, info) for n, b in boxes.items()}
    for n in d["versions"]:                     # the stored trace and this recount must agree
        assert abs(rows[n]["judge"] - d["check"][n]["found"]) < 0.006 and abs(rows[n]["scope"] - d["check"][n]["found_in_scope"]) < 0.006, n

    L = ["# M4, hidden barrels in normal light: the judged versions (clean train photos)", "",
         "Made by `experiments/2026-12-20_m4_hidden/compare.py` from the judge's own clean runs (`check.py --clean`). \"Found, the judge's\"",
         "is of 219 placements and averages brightness 1 in. \"In scope\" leaves brightness 1 out: 231 frames, the headline.",
         "Hidden = the label flag `occluded`. Normal light: 60 frames, 127 barrels, 30 hidden. Harsh light, hidden: 60 barrels per frame,",
         "19 placements. Boxes off a barrel: on nothing, on a barrel of the other color, or a second box, counted per frame.", "",
         "| version | found, the judge's (of 219) | found in scope | normal light, all (of 127) | hidden, normal light (of 30) | hidden, harsh light, per frame (of 60) | the same by placement (of 19) | boxes off a barrel, per frame, in scope | clean-empty boxes | cluttered-empty boxes |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    order = []
    for b in d["versions"]:
        order += [b] + [n for n in rows if n.startswith(b + "+")]
    for n in order:
        r = rows[n]
        L.append(f"| `{n}` | {r['judge']:.2f} | {r['scope']:.2f} | {r['normal']} | {r['hid_n']} | {r['hid_h']} | {r['hid_h_w']:.2f} | {r['off_raw']} | {r['empty_clean']} | {r['empty_clut']} |")
    L += ["", "## Each new version against its own base", "",
          "| version | found in scope, change | gained / lost (barrels per frame, in scope) | the judge: found of 219, gained / lost, verdict | boxes off a barrel, the judge's (weighted) | new boxes off a barrel, per frame | clean-empty | cluttered-empty, the judge's | enters? |",
          "|---|---:|---|---|---|---:|---:|---|---|"]
    notes = []
    for n in order:
        if n not in judge:
            continue
        base, J = n.split("+")[0], judge[n]
        A, B = rows[base], rows[n]
        keys = [k for k in B["st"] if light(k[0]) != "dim1"]
        gained = [k for k in keys if A["st"][k] != ct.FOUND and B["st"][k] == ct.FOUND]
        lost = [k for k in keys if A["st"][k] == ct.FOUND and B["st"][k] != ct.FOUND]
        d_scope, d_off = B["scope"] - A["scope"], B["off_raw"] - A["off_raw"]
        checks = {"found up by 0.5": d_scope >= 0.5 - 1e-9, "gained at least 3 x lost": len(gained) >= 3 * len(lost) and len(gained) > 0,
                  "no clean-empty box": B["empty_clean"] == 0 and J["clean_empty"] == 0,
                  "boxes off a barrel up by at most 0.5": J["extra"] - J["base_extra"] <= 0.5 + 1e-9,
                  "cluttered-empty not up": J["cluttered_empty"] <= J["base_cluttered_empty"] + 1e-9,
                  "stop: more new boxes off a barrel than barrels gained": d_off <= len(gained)}
        bad = [k for k, v in checks.items() if not v]
        L.append(f"| `{n}` | {d_scope:+.2f} | {len(gained)} / {len(lost)} | {J['base_found']} -> {J['found']} ({J['d_found']:+.2f}), {J['gained']} / {J['lost']}, {J['verdict']} | "
                 f"{J['base_extra']} -> {J['extra']} | {d_off:+d} | {B['empty_clean']} | {J['base_cluttered_empty']} -> {J['cluttered_empty']} | {'yes' if not bad else 'no: ' + '; '.join(bad)} |")
        ch = []
        for tag, ks in (("gained", gained), ("lost", lost)):
            for k in ks:
                b = info[k]
                ch.append(f"{tag} `{k[0][5:]}` #{k[1]} {b['color']} ({b['light']} light{', hidden' if 'occluded' in b['flags'] else ''}; was {A['st'][k]}, now {B['st'][k]})")
        other = [k for k in keys if A["st"][k] != B["st"][k] and k not in gained and k not in lost]
        for k in other:
            ch.append(f"`{k[0][5:]}` #{k[1]} {info[k]['color']}: {A['st'][k]} -> {B['st'][k]}")
        diff = []
        for s in sorted(boxes[n]):
            a, bx = sorted(F.key(x) for x in boxes[base][s]), sorted(F.key(x) for x in boxes[n][s])
            if a != bx:
                new = [(x, stt) for x, stt in zip(boxes[n][s], B["fc"][s].boxes) if F.key(x) not in a]
                gone = [x for x in boxes[base][s] if F.key(x) not in bx]
                diff.append(f"`{s[5:]}`{' (brightness 1, out of scope)' if light(s) == 'dim1' else ''}: " +
                            ", ".join([f"new {F.NAMES[x.color]} box {list(x.bbox)} ({x.source}): {stt}" for x, stt in new] + [f"gone {F.NAMES[x.color]} box {list(x.bbox)}" for x in gone]))
        notes += [f"### `{n}`", "", ("Barrels: " + "; ".join(ch) + ".") if ch else "No barrel changes state.", "",
                  f"Frames whose boxes differ from `{base}`: {len(diff)} of {len(boxes[n])}.", ""] + [f"- {x}" for x in diff] + [""]
    L += ["", "\"Enters?\" is the coordinator's rule for a piece (found in scope up by 0.5, gained at least three times lost, no clean-empty box, boxes",
          "off a barrel up by at most 0.5, cluttered-empty not up) and this experiment's stop condition (PREREG, section 6).", "",
          "## What changed, frame by frame", ""] + notes
    (OUT / "compare.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
