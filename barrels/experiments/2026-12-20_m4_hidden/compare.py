#!/usr/bin/env python3
"""M4 (2026-12-20): the one table of the judged versions. Opens no image and runs no detector: it reads

- ``find.json`` (the three bases) and ``find_new.json`` (the new versions), both written by ``find.py``;
- ``clean_vs_<base>/<name>/judge_vs_<base>.json``, written by ``experiments/versions/check.py --clean`` (the judge);
- the labels, to give every stored box its state again (``counting.classify_frame``).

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

from barrels import counting as ct  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

OUT = F.OUT
BASE_DIR = {"Current": ("clean_vs_Current", "today"), "No-correction": ("clean_vs_No-correction", "No-correction"),
            "With-correction": ("clean_vs_With-correction", "With-correction")}
OFF = (ct.WRONG, ct.SECOND, ct.NOTHING)


def light(stem: str) -> str:
    c = ct.condition_of(stem)
    return "normal" if c in F.NORMAL else "dim1" if c in F.DIM1 else "harsh"


def frame_counts(d: dict, name: str, gts: dict, clean: dict) -> dict:
    out = {}
    for stem, rows in d["boxes"][name].items():
        boxes = [Barrel(color=int(r[0]), bbox=tuple(int(v) for v in r[1:5]), source=str(r[5])) for r in rows]
        out[stem] = (boxes, ct.classify_frame(stem, boxes, gts[stem], clean[stem]))
    return out


def row(name: str, d: dict, fcs: dict, gts: dict) -> dict:
    bs = [b for b in d["barrels"]]
    st = lambda b: b["state"][name]                                       # noqa: E731
    normal = [b for b in bs if b["light"] == "normal"]
    hid_n = [b for b in normal if "occluded" in b["flags"]]
    hid_h = [b for b in bs if b["light"] == "harsh" and "occluded" in b["flags"]]
    n_pl = Counter(tuple(b["placement"]) for b in hid_h)
    scope = [s for s in fcs if light(s) != "dim1"]
    off = sum(sum(x in OFF for x in fcs[s][1].boxes) for s in scope)
    empty_clean = sum(len(fcs[s][0]) for s in scope if not gts[s] and fcs[s][1].clean)
    empty_clut = sum(len(fcs[s][0]) for s in scope if not gts[s] and not fcs[s][1].clean)
    return {"judge": d["check"][name]["found"], "scope": d["check"][name]["found_in_scope"],
            "normal": sum(st(b) == "found" for b in normal), "n_normal": len(normal),
            "hid_n": sum(st(b) == "found" for b in hid_n), "n_hid_n": len(hid_n),
            "hid_h": sum(st(b) == "found" for b in hid_h), "n_hid_h": len(hid_h),
            "hid_h_w": sum(1 / n_pl[tuple(b["placement"])] for b in hid_h if st(b) == "found"), "n_hid_h_w": len(n_pl),
            "off_raw": off, "empty_clean": empty_clean, "empty_clut": empty_clut}


def main() -> int:
    base_d = json.loads((OUT / "find.json").read_text())
    new_d = json.loads((OUT / "find_new.json").read_text())
    stems = list(base_d["boxes"][base_d["versions"][0]])
    gts, clean = ct.load_gts(stems)
    fc = {n: frame_counts(base_d, n, gts, clean) for n in base_d["versions"]} | {n: frame_counts(new_d, n, gts, clean) for n in new_d["versions"]}
    rows = {n: row(n, base_d, fc[n], gts) for n in base_d["versions"]} | {n: row(n, new_d, fc[n], gts) for n in new_d["versions"]}
    states = {n: {(b["stem"], b["gi"]): b["state"][n] for b in base_d["barrels"]} for n in base_d["versions"]}
    states |= {n: {(b["stem"], b["gi"]): b["state"][n] for b in new_d["barrels"]} for n in new_d["versions"]}
    info = {(b["stem"], b["gi"]): b for b in base_d["barrels"]}

    L = ["# M4, hidden barrels in normal light: the judged versions (clean train photos)", "",
         "Made by `experiments/2026-12-20_m4_hidden/compare.py`. \"Found, the judge's\" is `check.py`'s number of 219 placements, which",
         "averages brightness 1 in. \"In scope\" leaves brightness 1 out: 231 frames, the headline. Hidden = the label flag `occluded`.",
         "Normal light = 60 frames, 127 barrels, 30 hidden. Harsh light, hidden: 60 barrels per frame, 19 placements.", "",
         "| version | found, the judge's (of 219) | found in scope | normal light, all (of 127) | hidden, normal light (of 30) | hidden, harsh light, per frame (of 60) | the same by placement (of 19) | boxes off a barrel, per frame, in scope | clean-empty boxes | cluttered-empty boxes |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    order = []
    for b in base_d["versions"]:
        order += [b] + [n for n in new_d["versions"] if n.split("+")[0] == b]
    for n in order:
        r = rows[n]
        L.append(f"| `{n}` | {r['judge']:.2f} | {r['scope']:.2f} | {r['normal']} | {r['hid_n']} | {r['hid_h']} | {r['hid_h_w']:.2f} | {r['off_raw']} | {r['empty_clean']} | {r['empty_clut']} |")
    L += ["", "## Each new version against its own base", "",
          "| version | found in scope, change | gained / lost (barrels per frame, in scope) | the judge: found of 219, gained / lost, verdict | boxes off a barrel, the judge's (weighted) | new boxes off a barrel per frame | clean-empty | cluttered-empty, the judge's | enters? |",
          "|---|---:|---|---|---|---:|---:|---|---|"]
    notes = []
    for n in new_d["versions"]:
        base = n.split("+")[0]
        sub, bname = BASE_DIR[base]
        jp = OUT / sub / n / f"judge_vs_{bname}.json"
        J = json.loads(jp.read_text())["clean"] if jp.exists() else None
        keys = [k for k in states[n] if light(k[0]) != "dim1"]
        gained = [k for k in keys if states[base][k] != "found" and states[n][k] == "found"]
        lost = [k for k in keys if states[base][k] == "found" and states[n][k] != "found"]
        d_scope = rows[n]["scope"] - rows[base]["scope"]
        d_off = rows[n]["off_raw"] - rows[base]["off_raw"]
        ok = None
        if J is not None:
            checks = {"found up by 0.5": d_scope >= 0.5 - 1e-9, "gained at least 3 x lost": len(gained) >= 3 * len(lost) and len(gained) > 0,
                      "no clean-empty box": rows[n]["empty_clean"] == 0 and J["clean_empty"] == 0, "boxes off a barrel up by at most 0.5": J["extra"] - J["base_extra"] <= 0.5 + 1e-9,
                      "cluttered-empty not up": J["cluttered_empty"] <= J["base_cluttered_empty"] + 1e-9,
                      "stop: more new boxes off a barrel than barrels gained": d_off <= len(gained)}
            bad = [k for k, v in checks.items() if not v]
            ok = "yes" if not bad else "no: " + "; ".join(bad)
        jt = "not run" if J is None else f"{J['base_found']} -> {J['found']} ({J['d_found']:+.2f}), {J['gained']} / {J['lost']}, {J['verdict']}"
        je = "" if J is None else f"{J['base_extra']} -> {J['extra']}"
        jc = "" if J is None else f"{J['base_cluttered_empty']} -> {J['cluttered_empty']}"
        L.append(f"| `{n}` | {d_scope:+.2f} | {len(gained)} / {len(lost)} | {jt} | {je} | {d_off:+d} | {rows[n]['empty_clean']} | {jc} | {ok or 'no judge run'} |")
        ch = []
        for tag, ks in (("gained", gained), ("lost", lost)):
            for k in ks:
                b = info[k]
                ch.append(f"{tag} `{k[0][5:]}` #{k[1]} {b['color']} ({b['light']} light{', hidden' if 'occluded' in b['flags'] else ''})")
        diff = []
        for s in fc[n]:
            if light(s) == "dim1":
                continue
            a, bx = sorted(F.key(x) for x in fc[base][s][0]), sorted(F.key(x) for x in fc[n][s][0])
            if a != bx:
                new = [(x, stt) for x, stt in zip(fc[n][s][0], fc[n][s][1].boxes) if F.key(x) not in a]
                gone = [x for x in fc[base][s][0] if F.key(x) not in bx]
                diff.append(f"`{s[5:]}`: " + ", ".join([f"new {F.NAMES[x.color]} box {list(x.bbox)} ({x.source}): {stt}" for x, stt in new] +
                                                        [f"gone {F.NAMES[x.color]} box {list(x.bbox)}" for x in gone]))
        notes += [f"### `{n}`", "", ("Barrels: " + "; ".join(ch) + ".") if ch else "No barrel gained or lost.", "",
                  f"Frames whose boxes differ from `{base}` ({len(diff)}, in scope):", ""] + [f"- {x}" for x in diff] + [""]
    L += ["", "\"Enters?\" is the coordinator's rule for a piece (found in scope up by 0.5, gained at least three times lost, no clean-empty box,",
          "boxes off a barrel up by at most 0.5, cluttered-empty not up) and this experiment's stop condition.", "", "## What changed, frame by frame", ""] + notes
    (OUT / "compare.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
