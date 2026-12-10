# C1s_bx against today

C1s + stage 12 through the still camera, per box: a box stage 12 adds is kept only when a box of its color was proposed on it in each of the 2 frames before (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.81 | +16.73 | 41 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 185.94 | +19.07 | 45 / 7 | 7.19 -> 7.41 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 184.49 | +13.79 | 42 / 9 | 5.82 -> 9.28 | 0 | 0.2 -> 3.4 |
| noise seed 3 | PASS | 169.9 -> 181.63 | +11.73 | 41 / 11 | 7.48 -> 7.53 | 0 | 1.2 -> 2.4 |
| noise seed 4 | FAIL | 164.71 -> 183.19 | +18.49 | 50 / 8 | 8.54 -> 10.28 | 0 | 0.45 -> 2.0 |
| noise seed 5 | PASS | 168.71 -> 184.24 | +15.53 | 41 / 8 | 7.94 -> 9.53 | 0 | 2.2 -> 2.4 |
| noise seed 6 | PASS | 168.84 -> 187.33 | +18.49 | 50 / 7 | 6.81 -> 10.89 | 0 | 0.4 -> 2.4 |

Noise seeds: change +11.73 to +19.07, mean +16.18; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | C1s_bx |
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

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1s_bx | 369 | 51 | 420 | 0.1214 | 75 | 429 | 37 | 21 | 427 | 36 | 424 | 399.9091 | 23.1818 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1s_bx | 369 | 51 | 420 | 0.1214 | 75 | 429 | 37 | 21 | 427 | 36 | 424 | 399.9091 | 23.1818 | 0 |
