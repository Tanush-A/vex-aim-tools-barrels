# R1AP against today

R1 + add-only correction (mode K) + add-only color patches (C10) on the original picture: R1's boxes kept, each pass only adds; the safest patch form of R5 (= R1AP_b0)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 186.64 | +18.56 | 44 / 1 | 3.02 -> 5.09 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 166.87 -> 185.11 | +18.23 | 48 / 2 | 7.19 -> 12.65 | 0 | 1.4 -> 3.6 |
| noise seed 2 | PASS | 170.7 -> 185.02 | +14.32 | 41 / 2 | 5.82 -> 7.08 | 0 | 0.2 -> 0.4 |
| noise seed 3 | FAIL | 169.9 -> 189.17 | +19.27 | 42 / 1 | 7.48 -> 14.07 | 0 | 1.2 -> 2.4 |
| noise seed 4 | PASS | 164.71 -> 184.33 | +19.63 | 54 / 0 | 8.54 -> 13.11 | 0 | 0.45 -> 1.65 |
| noise seed 5 | PASS | 168.71 -> 190.56 | +21.84 | 53 / 1 | 7.94 -> 12.34 | 0 | 2.2 -> 3.45 |
| noise seed 6 | PASS | 168.84 -> 183.58 | +14.74 | 48 / 3 | 6.81 -> 11.08 | 0 | 0.4 -> 1.4 |

Noise seeds: change +14.32 to +21.84, mean +18.00; verdicts ['PASS', 'PASS', 'FAIL', 'PASS', 'PASS', 'PASS'].

| place | today | R1AP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.89 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 19.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, WOODDESK, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1AP | 349 | 95 | 444 | 0.214 | 174 | 448 | 117 | 28 | 436 | 55 | 432 | 405.9091 | 34.6364 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1AP | 349 | 108 | 457 | 0.2363 | 182 | 458 | 121 | 30 | 438 | 56 | 433 | 408.1818 | 35.5455 | 0 |
