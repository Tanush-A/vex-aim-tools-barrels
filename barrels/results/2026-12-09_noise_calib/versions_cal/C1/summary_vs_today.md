# C1 against today

R1 + the body-against-table proposer (R6 color 2, add-only) + the stripe boundary between touching barrels (R3k): the single-frame combination (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.81 | +16.73 | 41 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 177.86 | +10.98 | 32 / 2 | 7.19 -> 9.12 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 181.27 | +10.57 | 31 / 3 | 5.82 -> 6.77 | 0 | 0.2 -> 0.2 |
| noise seed 3 | PASS | 169.9 -> 181.86 | +11.96 | 31 / 1 | 7.48 -> 13.05 | 0 | 1.2 -> 2.2 |
| noise seed 4 | PASS | 164.71 -> 175.61 | +10.91 | 34 / 0 | 8.54 -> 9.35 | 0 | 0.45 -> 0.45 |
| noise seed 5 | PASS | 168.71 -> 182.58 | +13.87 | 33 / 1 | 7.94 -> 9.94 | 0 | 2.2 -> 2.2 |
| noise seed 6 | PASS | 168.84 -> 177.97 | +9.13 | 35 / 3 | 6.81 -> 9.03 | 0 | 0.4 -> 1.4 |

Noise seeds: change +9.13 to +13.87, mean +11.24; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | C1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.56 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1 | 345 | 81 | 426 | 0.1901 | 148 | 430 | 82 | 27 | 420 | 44 | 413 | 394.6364 | 26.1818 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1 | 345 | 81 | 426 | 0.1901 | 148 | 430 | 83 | 27 | 420 | 44 | 413 | 394.6364 | 26.2727 | 0 |
