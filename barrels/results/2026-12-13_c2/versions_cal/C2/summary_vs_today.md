# C2 against today

C1s + the pieces of the block L-a to L-g that pass on the clean photos: the already-there rule with color and depth (L-a), the one-sided stripe on frame-cut rows (L-c), stage 12 paints only clumps that fit one barrel (L-b) (2026-12-13)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 187.0 | +18.92 | 49 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 191.14 | +24.27 | 53 / 4 | 7.19 -> 9.22 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 188.16 | +17.46 | 51 / 6 | 5.82 -> 9.28 | 0 | 0.2 -> 2.4 |
| noise seed 3 | PASS | 169.9 -> 188.83 | +18.93 | 52 / 9 | 7.48 -> 9.89 | 0 | 1.2 -> 3.4 |
| noise seed 4 | FAIL | 164.71 -> 186.28 | +21.57 | 59 / 6 | 8.54 -> 9.28 | 0 | 0.45 -> 1.0 |
| noise seed 5 | PASS | 168.71 -> 189.58 | +20.87 | 50 / 6 | 7.94 -> 10.03 | 0 | 2.2 -> 2.4 |
| noise seed 6 | PASS | 168.84 -> 192.53 | +23.69 | 58 / 4 | 6.81 -> 10.89 | 0 | 0.4 -> 2.4 |

Noise seeds: change +17.46 to +24.27, mean +21.13; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | C2 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.0 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 18.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C2 | 375 | 53 | 428 | 0.1238 | 73 | 438 | 43 | 18 | 435 | 37 | 432 | 408.5455 | 24.7273 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C2 | 375 | 53 | 428 | 0.1238 | 73 | 438 | 43 | 18 | 435 | 37 | 432 | 408.5455 | 24.7273 | 0 |
