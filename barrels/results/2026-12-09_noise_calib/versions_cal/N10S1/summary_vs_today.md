# N10S1 against today

S3F + wider colors in barrel-sized patches + side blend + horizon clip + close-up yield + two-color close-up (2026-12-04)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 189.17 | +21.09 | 57 / 6 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 166.87 -> 185.69 | +18.82 | 60 / 18 | 7.19 -> 7.21 | 0 | 1.4 -> 2.4 |
| noise seed 2 | PASS | 170.7 -> 184.44 | +13.74 | 53 / 10 | 5.82 -> 5.2 | 0 | 0.2 -> 0.85 |
| noise seed 3 | PASS | 169.9 -> 190.19 | +20.29 | 55 / 6 | 7.48 -> 5.63 | 0 | 1.2 -> 2.2 |
| noise seed 4 | PASS | 164.71 -> 188.89 | +24.18 | 68 / 5 | 8.54 -> 7.04 | 0 | 0.45 -> 1.85 |
| noise seed 5 | PASS | 168.71 -> 191.99 | +23.28 | 62 / 11 | 7.94 -> 7.03 | 0 | 2.2 -> 3.25 |
| noise seed 6 | PASS | 168.84 -> 187.58 | +18.74 | 58 / 9 | 6.81 -> 8.32 | 0 | 0.4 -> 1.0 |

Noise seeds: change +13.74 to +24.18, mean +19.84; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | N10S1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.67 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 21.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| N10S1 | 342 | 103 | 445 | 0.2315 | 179 | 448 | 75 | 25 | 436 | 50 | 433 | 409.3636 | 20.7273 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| N10S1 | 342 | 116 | 458 | 0.2533 | 188 | 459 | 79 | 27 | 438 | 51 | 434 | 411.7273 | 21.6364 | 0 |
