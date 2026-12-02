# Stage 12, colors from this frame: summary (2026-12-02)

Plan: `experiments/2026-12-02_stage12/PREREG.md`. Train frames only; the judge against today's `pipeline.detect_frame`.

| arm | verdict | found (of 219) | change | per frame | gained | lost | box off <-> missed | boxes not on their barrel | boxes on empty frames (clean) | stage 12 ms/frame |
|---|---|---|---|---|---|---|---|---|---|---|
| `F_all` (sensitivity) | PASS | 174.19 | +6.11 | 362 -> 372 | 10 | 0 | 0 | 3.02 -> 6.08 | 0 -> 0 (0) | 103 |
| `F_G1` | PASS | 174.08 | +6.00 | 362 -> 371 | 9 | 0 | 0 | 3.02 -> 4.22 | 0 -> 0 (0) | 104 |
| `F_G2` | NO CLEAR DIFFERENCE | 173.77 | +5.69 | 362 -> 375 | 13 | 0 | 2 | 3.02 -> 5.05 | 0 -> 0 (0) | 97 |
| `F_G3` | PASS | 174.19 | +6.11 | 362 -> 372 | 10 | 0 | 0 | 3.02 -> 5.83 | 0 -> 0 (0) | 98 |
| `F_G123` | NO CLEAR DIFFERENCE | 173.66 | +5.58 | 362 -> 374 | 12 | 0 | 2 | 3.02 -> 3.69 | 0 -> 0 (0) | 94 |

Today's path: 86 ms/frame in this run (261 frames; the laptop shared with other runs).

**Best arm (PREREG rule):** F_G1

Places that moved (placements):

- `F_all`: {'home_wooddesk': 0.11, 'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 5.0}
- `F_G1`: {'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 5.0}
- `F_G2`: {'home_wooddesk': 0.44, 'home_bathtile': 0.75, 'home_ottoman': 0.5, 'home_black': 4.0}
- `F_G3`: {'home_wooddesk': 0.11, 'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 5.0}
- `F_G123`: {'home_wooddesk': 0.33, 'home_bathtile': 0.75, 'home_ottoman': 0.5, 'home_black': 4.0}

LOPO choice of `match` per held place:


Barrels gained, by miss group (`results/2026-12-02_miss_causes/misses.csv`):

- `F_all`: {'1': 2, '3': 5, '4': 3}
- `F_G1`: {'3': 5, '1': 1, '4': 3}
- `F_G2`: {'1': 5, '3': 5, '4': 3}
- `F_G3`: {'1': 2, '3': 5, '4': 3}
- `F_G123`: {'1': 4, '3': 5, '4': 3}

Never-regress:

- `F_G1`: PASS; lower inside the margin: ['GLASS', 'BATHROOM'] (`gate_F_G1.txt`)
