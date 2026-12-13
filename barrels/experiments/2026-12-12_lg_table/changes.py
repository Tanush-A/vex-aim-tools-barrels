#!/usr/bin/env python3
"""Stage 1 of L-g, frame by frame: where each version's boxes differ from its base's, counted against the labels.
Reads the boxes ``check.py --clean`` stored and the label files; opens no picture and runs no detector.

    python experiments/2026-12-12_lg_table/changes.py

Writes results/2026-12-12_lg_table/changes.md.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_lg_table"
VERS = {"C1s_tr": "C1s", "C1s_ta": "C1s", "C1s_tg": "C1s", "C1s_p": "C1s", "N10S1_q2p": "N10S1", "N10S1b_tr": "N10S1", "N10S1b_ta": "N10S1", "N10S1_tg": "N10S1"}

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402


def boxes(path: Path) -> dict[str, list[Barrel]]:
    d = json.loads(path.read_text())
    return {s: [Barrel(int(c), tuple(int(x) for x in b), source=src) for c, b, src in v] for s, v in d.items()}


def main() -> int:
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    truth = jg.load_truth(stems)
    L = ["# L-g stage 1, frame by frame: each version against its base on the clean photos", "",
         "Per frame where the two differ: barrels found (strict) and boxes off a barrel (wrong color, second box, on nothing), base -> version,",
         "and the boxes the version added or dropped with the step that drew them. From the stored boxes and the labels; no picture is opened.", ""]
    for name, base in VERS.items():
        p = OUT / f"clean_vs_{base}" / name / "boxes.json"
        if not p.exists():
            continue
        B, V = boxes(ROOT / "results" / "versions" / base / "boxes.json"), boxes(p)
        rows = []
        for s in stems:
            if [(b.color, b.bbox) for b in B[s]] == [(b.color, b.bbox) for b in V[s]]:
                continue
            cb = ct.classify_frame(s, B[s], truth.gts[s], truth.clean[s])
            cv = ct.classify_frame(s, V[s], truth.gts[s], truth.clean[s])
            kb, kv = {(b.color, b.bbox) for b in B[s]}, {(b.color, b.bbox) for b in V[s]}
            add = [f"{b.color_name} {b.bbox} [{b.source}] = {st}" for b, st in zip(V[s], cv.boxes) if (b.color, b.bbox) not in kb]
            drop = [f"{b.color_name} {b.bbox} [{b.source}] = {st}" for b, st in zip(B[s], cb.boxes) if (b.color, b.bbox) not in kv]
            rows.append((s, cb, cv, add, drop))
        L += [f"## {name} against {base}: {len(rows)} of {len(stems)} frames differ", "",
              f"Frames with more barrels found: {sum(v.n_gt(ct.FOUND) > b.n_gt(ct.FOUND) for _, b, v, _, _ in rows)}; fewer: {sum(v.n_gt(ct.FOUND) < b.n_gt(ct.FOUND) for _, b, v, _, _ in rows)}; "
              f"more boxes off a barrel: {sum(v.extra > b.extra for _, b, v, _, _ in rows)}; fewer: {sum(v.extra < b.extra for _, b, v, _, _ in rows)}.", "",
              "| frame | place | found: base -> version (of) | boxes off a barrel: base -> version | boxes added | boxes dropped |", "|---|---|---|---|---|---|"]
        for s, cb, cv, add, drop in rows:
            L.append(f"| {s} | {ct.place_of(s)} | {cb.n_gt(ct.FOUND)} -> {cv.n_gt(ct.FOUND)} ({len(cb.gt)}) | {cb.extra} -> {cv.extra} | {'; '.join(add) or '-'} | {'; '.join(drop) or '-'} |")
        L.append("")
    (OUT / "changes.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
