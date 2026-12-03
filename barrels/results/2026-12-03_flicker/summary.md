# Flicker, part (b): which checks flip a barrel (2026-12-03)

Measuring only. `experiments/2026-12-03_flicker/run.py` (traces) and `summarize.py` (this file). Train frames: each frame clean and under 10 photo-noise seeds (11 runs). 537 true barrels (per frame); **60 flicker** (found in some runs, not in others). One cause per barrel: the most common among its lost runs.

| cause | barrels | places |
|---|---|---|
| box moves a little, across the scoring tolerance | 20 | home_wooddesk 13, home_bathtile 2, home_ottoman 2, home_black 2, campus_study 1 |
| box moves a lot (over 15% of its height) | 16 | home_wooddesk 7, home_glass 2, home_ottoman 2, home_black 2, abp_gray 1, home_bathtile 1, abp_white 1 |
| color step lost a color; stage 11 sees no stripe | 4 | home_wooddesk 3, uc_palewood 1 |
| color step lost a color; stage 11 strength well under 1.15 | 4 | home_black 3, home_ottoman 1 |
| color step lost a color; stage 11 strength just under 1.15 | 3 | home_wooddesk 2, home_black 1 |
| stages 1-10 drop it (stripe/area); stage 11 painted it, the re-run drops it | 2 | home_ottoman 2 |
| wrong-color box on it; color step lost a color; stage 11 refused: its stripe point is inside another barrel's box | 2 | home_wooddesk 1, home_bathtile 1 |
| wrong-color box on it; color step lost a color; stage 11 sees no stripe | 2 | home_wooddesk 2 |
| color step lost a color; stage 11 refused: stripe or body not reddish enough (orange_min) | 2 | home_black 2 |
| wrong-color box on it; stages 1-10 drop it (stripe/area); stage 11 refused: its stripe point is inside another barrel's box | 1 | home_wooddesk 1 |
| stages 1-10 drop it (barrel/slice_not_full); stage 11 strength just under 1.15 | 1 | home_ottoman 1 |
| color step lost a color; stage 11 painted it, the re-run drops it | 1 | home_wooddesk 1 |
| color step lost a color; stage 11 refused: its stripe point is inside another barrel's box | 1 | home_bathtile 1 |
| wrong-color box on it; stages 1-10 drop it (stripe/width); stage 11 sees no stripe | 1 | home_white 1 |

**Boxes on no barrel:** 58 distinct, 57 come and go. Drawn by: closeup 23, 11/cap 8, barrel:whole_stripe 7, barrel:centred 5, barrel:body_span 5, cap 4, barrel:hidden_side 2, barrel:centred|barrel:hidden_side 2, barrel:hidden_side|barrel:whole_stripe 1.

## The recordings (tm rec, not in any split)

A gap = a barrel with a box in frame t-1 and t+1 and none on it in frame t. A blip = a box in frame t only.

| recording | frames | gaps | blips | causes of the gaps |
|---|---|---|---|---|
| 2026-11-07_campus/r1_static | 54 | 0 | 0 () |  |
| 2026-11-07_campus/r2_pan | 63 | 0 | 2 (barrel:hidden_side 2) |  |
| 2026-11-07_campus/r3_enter_leave | 60 | 0 | 0 () |  |
| 2026-11-07_campus/r4_hand_occlusion | 61 | 0 | 3 (barrel:whole_stripe 2, barrel:hidden_side 1) |  |
| 2026-11-16_black/rec_2026-11-16_131933 | 50 | 7 | 3 (barrel:thin_span 2, barrel:body_span 1) | color step lost a color; stage 11 refused: stripe or body not reddish enough (orange_min) (7) |
| 2026-11-16_wood/rec_2026-11-16_121306 | 48 | 5 | 11 (closeup 6, 11/cap 2, barrel:whole_stripe 1, 11/barrel:whole_stripe 1, barrel:centred 1) | wrong-color box on it; stages 1-10 drop it (stripe/area); stage 11 strength well under 1.15 (1); wrong-color box on it; stages 1-10 drop it (stripe/area); stage 11 painted it, the re-run drops it (1); wrong-color box on it; stages 1-10 drop it (barrel/stripe_piece); stage 11 strength well under 1.15 (1); wrong-color box on it; stages 1-10 drop it (stripe/width); stage 11 painted it, the re-run drops it (1); color step lost a color; stage 11 sees no stripe (1) |
