# ENTRY — the stack with the flicker fixes (2026-12-03)

Branch `wip/exp-stack-flicker` = `wip/exp-stack` + `wip/exp-flicker` (merge 9ee626c). Arms in `arms.py` (`stack.run`
from `experiments/2026-12-02_stack`, its det_cfg with `edge_mix`). Same judge, noise seeds 1–6, gate, flicker
yardstick as `ENTRY.md`. Train frames only.

| arm | what | found (of 219) | noise Δ min / mean | stray boxes (3.02 today) | black table (of 26) | gate | flickering barrels (60 today) | always found, 11 of 11 (331 today) | ms/frame (62 today, same run) |
|---|---|---|---|---|---|---|---|---|---|
| S4 | 2026-12-02 stack | 180.36 | +6.39 / +8.66 | 4.89 | 12 | PASS | — | — | — |
| S3 | the cautious stack | 179.78 | +5.09 / +7.76 | 2.78 | 13 | PASS | 97 | 341 | — |
| S4F | S4 + edge blend (edge_mix 0.25) | 184.47 | +6.87 / +11.93 | 4.64 | 16 | PASS | 75 | 368 | — |
| **S3F** | **S3 + edge blend: the pick** | **182.89** | **+8.17 / +11.50** | **2.53** | **16** | **PASS** | 71 | 363 | 191 |
| S3FH | S3F + live hysteresis | as S3F on stills | — | — | — | — | 70 (rec gaps 11 → 9, rec blips 16 → 10, rec shown on/off 40 → 35) | — | — |
| S5F | S3F, but stage 11 reads the corrected picture on a dark frame (gain ≥ 2, fixed before running) | 184.00 | +9.53 / +12.68 | 3.64 (7 wrong-color boxes, all on the brightness-1 wood desk) | 16 | — | — | — | — |
| S6F | S5F capped at gain 3 (cap chosen AFTER seeing S5F's boxes) | 183.39 | +8.67 / +12.00 | 2.53 | 16 | — | — | — | — |

- **S3F**: 47 gained, 10 lost (frames); every noise seed PASS, none put a box on a clean empty frame.
  Fewer stray boxes than today. It finds more barrels every time (363 always found against 331) but also more
  marginal ones; flicker per barrel ever found 16.4 % against 15.3 % today (F1b2 alone: 9.9 %). Many of its 10-of-11
  barrels are a box 11 px off on a 105 px barrel, at the scoring tolerance, not a box that vanishes.
- Lost (10): the blue bodies half painted at the lamp-lit wood desk (box drawn short), the orange-behind-blue pairs
  (`occl_02`, `occl_04`), two close-ups cut by the frame bottom: the same as S3 on 2026-12-02.
- S5F / S6F: not picked. +1.1 / +0.5 over S3F for a new number, and S6F's cap was chosen in-sample.
- Speed: the stack runs stage 11's response twice on the same picture in K mode (E and stage 11) and stage 12's
  color distances take about 90 ms on the frames where it paints; both can be cut without changing a box.
