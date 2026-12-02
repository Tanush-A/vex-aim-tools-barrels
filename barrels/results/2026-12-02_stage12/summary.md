# Stage 12, colors from this frame: summary (2026-12-02)

Plan: `experiments/2026-12-02_stage12/PREREG.md`. Train frames only; the judge against today's `pipeline.detect_frame`.

| arm | verdict | found (of 219) | change | per frame | gained | lost | box off <-> missed | boxes not on their barrel | boxes on empty frames (clean) | stage 12 ms/frame |
|---|---|---|---|---|---|---|---|---|---|---|
| `F_all` | PASS | 174.19 | +6.11 | 362 -> 372 | 10 | 0 | 0 | 3.02 -> 6.08 | 0 -> 0 (0) | 99 |
| `F_near` | NO CLEAR DIFFERENCE | 169.44 | +1.36 | 362 -> 365 | 3 | 0 | 0 | 3.02 -> 4.13 | 0 -> 0 (0) | 91 |
| `F_edge` | NO CLEAR DIFFERENCE | 169.83 | +1.75 | 362 -> 366 | 4 | 0 | 0 | 3.02 -> 3.22 | 0 -> 0 (0) | 88 |
| `H_all` | NO CLEAR DIFFERENCE | 171.41 | +3.33 | 362 -> 368 | 6 | 0 | 3 | 3.02 -> 5.27 | 0 -> 0 (0) | 32 |
| `F_all_m035` (sensitivity) | NO CLEAR DIFFERENCE | 173.19 | +5.11 | 362 -> 371 | 9 | 0 | 1 | 3.02 -> 5.53 | 0 -> 0 (0) | 57 |
| `F_all_m065` (sensitivity) | PASS | 175.19 | +7.11 | 362 -> 373 | 11 | 0 | 1 | 3.02 -> 6.08 | 0 -> 0 (0) | 127 |
| `F_all_lopo` | NO CLEAR DIFFERENCE | 173.19 | +5.11 | 362 -> 371 | 9 | 0 | 1 | 3.02 -> 6.08 | 0 -> 0 (0) | 99 |

Today's path: 81 ms/frame in this run (261 frames; the laptop shared with other runs).

**Best arm (PREREG rule):** F_all

Places that moved (placements):

- `F_all`: {'home_wooddesk': 0.11, 'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 5.0}
- `F_near`: {'home_wooddesk': 0.11, 'home_ottoman': 0.25, 'home_black': 1.0}
- `F_edge`: {'home_bathtile': 0.75, 'home_black': 1.0}
- `H_all`: {'home_wooddesk': 0.33, 'home_black': 3.0}
- `F_all_m035`: {'home_wooddesk': 0.11, 'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 4.0}
- `F_all_m065`: {'home_wooddesk': 0.11, 'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 6.0}
- `F_all_lopo`: {'home_wooddesk': 0.11, 'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 4.0}

LOPO choice of `match` per held place:

- abp_gray: 0.65 (scores {'0.35': 147.133, '0.5': 147.033, '0.65': 148.033})
- abp_white: 0.65 (scores {'0.35': 135.133, '0.5': 135.033, '0.65': 136.033})
- campus_study: 0.65 (scores {'0.35': 127.133, '0.5': 127.033, '0.65': 128.033})
- home_bathtile: 0.65 (scores {'0.35': 150.883, '0.5': 152.283, '0.65': 153.283})
- home_black: 0.35 (scores {'0.35': 153.133, '0.5': 152.033, '0.65': 152.033})
- home_glass: 0.65 (scores {'0.35': 149.333, '0.5': 148.833, '0.65': 149.833})
- home_ottoman: 0.65 (scores {'0.35': 154.383, '0.5': 154.283, '0.65': 155.283})
- home_white: 0.65 (scores {'0.35': 134.133, '0.5': 134.033, '0.65': 135.033})
- home_wooddesk: 0.65 (scores {'0.35': 154.8, '0.5': 154.7, '0.65': 155.7})
- uc_palewood: 0.65 (scores {'0.35': 153.133, '0.5': 153.033, '0.65': 154.033})

Barrels gained, by miss group (`results/2026-12-02_miss_causes/misses.csv`):

- `F_all`: {'1': 2, '3': 5, '4': 3}
- `F_near`: {'1': 2, '4': 1}
- `F_edge`: {'3': 3, '4': 1}
- `H_all`: {'3': 3, '1': 1, '4': 2}
- `F_all_m035`: {'1': 2, '3': 4, '4': 3}
- `F_all_m065`: {'1': 2, '3': 6, '4': 3}
- `F_all_lopo`: {'1': 2, '3': 4, '4': 3}

Never-regress:

- `F_all`: FAIL; lower inside the margin: ['GLASS', 'PALEWOOD', 'BATHROOM', 'WOODDESK'] (`gate_F_all.txt`)
