#!/usr/bin/env python3
"""Every box the leave-one-place-out verifier touches, by name (clean photos, brightness 1 out): the true boxes it
removes and every box on nothing, removed or kept, with its score, the threshold and its size.

    python listing.py   -> results/2026-12-09_hog_verifier/listing.md
"""
from __future__ import annotations

import numpy as np

import common as C
import data as D


def main() -> int:
    fz = np.load(C.OUT / "fits_lopo.npz")
    W = {k[3:]: fz[k] for k in fz.files if k.startswith("w__")}
    T = {k[3:]: float(fz[k]) for k in fz.files if k.startswith("t__")}
    L = ["# Boxes the verifier touches (leave one place out, clean photos, brightness 1 out)", ""]
    for vi, v in enumerate(C.VERSIONS):
        L += [f"## {v}", "", "| frame | state | color | box | height px | score | threshold | removed |", "|---|---|---|---|---|---|---|---|"]
        for s in C.in_scope(C.ordinary_stems()):
            p = C.ct.place_of(s)
            q = D.props(s, 0, vi)
            for bb, st, col, f in zip(q["bb"], q["state"], q["col"], q["f"]):
                x = float(f @ W[p])
                rem = x < T[p]
                if st == C.ct.NOTHING or rem:
                    L.append(f"| {s} | {st} | {'orange' if col == 1 else 'blue'} | {tuple(int(b) for b in bb)} | {int(bb[3] - bb[1])} | {x:.3f} | {T[p]:.3f} | {'yes' if rem else 'no'} |")
        L.append("")
    (C.OUT / "listing.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
