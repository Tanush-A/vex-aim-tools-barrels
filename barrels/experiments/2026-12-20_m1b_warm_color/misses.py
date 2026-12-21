#!/usr/bin/env python3
"""M1b step 1a: which barrels do the three base versions miss, by set? MEASURING ONLY, from the clean boxes ``check.py``
stored (no detector runs here). Train frames only; brightness 1 out.

    python misses.py        -> results/2026-12-20_m1b_warm_color/misses.md, misses.json
"""
from __future__ import annotations

import json
from collections import defaultdict

import common as C
from common import ct, jg


def main():
    all_stems = C.train_stems(scope_only=False)
    stems = C.train_stems()
    truth = jg.load_truth(all_stems)
    L = ["# M1b step 1a: what the base versions miss, by set (stored clean boxes; brightness 1 out)", "",
         f"{len(stems)} train frames in scope. `found` = each barrel once (`counting.tally`); per frame = barrels with a box that counts.", ""]
    counts, rows = {}, []
    L += ["| version | found, in scope (of placements) | per frame | boxes off a barrel |", "|---|---|---|---|"]
    for name in C.BASES:
        bx = C.stored_boxes(name)
        counts[name] = {s: ct.classify_frame(s, bx[s], truth.gts[s], truth.clean[s]) for s in all_stems}
        t = ct.tally(counts[name], stems, truth.placements)
        L.append(f"| {name} | {t.found_w:.2f} of {t.placements} | {t.found} of {t.barrels} | {t.extra_w:.2f} |")
    L += ["", "## Barrels with no box that counts, per frame, by set", "",
          "| set | frames | barrels | Current | No-correction | With-correction |", "|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for s in stems:
        by[ct.condition_of(s)].append(s)
    for cond in sorted(by, key=lambda c: (C.lamp_of(c), c)):
        ss = by[cond]
        nb = sum(len(truth.gts[s]) for s in ss)
        L.append(f"| {cond} | {len(ss)} | {nb} | " + " | ".join(str(sum(counts[n][s].n_gt(ct.MISSED) + counts[n][s].n_gt(ct.OFF) * 0 for s in ss)) for n in C.BASES) + " |")
    L += ["", "## Every barrel No-correction or With-correction misses (state per version: F found, O a box that is off, M missed)", "",
          "| set | frame | barrel | color | flags | box | Current | No-correction | With-correction |", "|---|---|---|---|---|---|---|---|---|"]
    code = {ct.FOUND: "F", ct.OFF: "O", ct.MISSED: "M"}
    for s in stems:
        for i, g in enumerate(truth.gts[s]):
            st = {n: counts[n][s].gt[i] for n in C.BASES}
            rows.append({"stem": s, "i": i, "color": int(g.color), "flags": sorted(g.flags), "bbox": list(g.bbox), "cond": ct.condition_of(s),
                         "state": {n: code[v] for n, v in st.items()}})
            if st["No-correction"] != ct.FOUND or st["With-correction"] != ct.FOUND:
                L.append(f"| {ct.condition_of(s)} | {s} | {i} | {'orange' if g.color == 1 else 'blue'} | {' '.join(sorted(g.flags))} | {list(g.bbox)} | "
                         + " | ".join(code[st[n]] for n in C.BASES) + " |")
    C.OUT.mkdir(parents=True, exist_ok=True)
    (C.OUT / "misses.md").write_text("\n".join(L) + "\n")
    (C.OUT / "misses.json").write_text(json.dumps(rows))
    print("\n".join(L))


if __name__ == "__main__":
    main()
