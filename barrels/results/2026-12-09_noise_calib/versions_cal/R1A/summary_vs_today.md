# R1A against today

R1 + add-only correction: R1's boxes kept; R1 with the corrected color step (mode K) only adds boxes on no kept box

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 183.39 | +15.31 | 40 / 1 | 3.02 -> 5.09 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 166.87 -> 179.86 | +12.98 | 42 / 2 | 7.19 -> 12.65 | 0 | 1.4 -> 3.6 |
| noise seed 2 | PASS | 170.7 -> 181.02 | +10.32 | 37 / 2 | 5.82 -> 7.08 | 0 | 0.2 -> 0.4 |
| noise seed 3 | FAIL | 169.9 -> 184.17 | +14.27 | 37 / 1 | 7.48 -> 14.07 | 0 | 1.2 -> 2.4 |
| noise seed 4 | PASS | 164.71 -> 180.33 | +15.63 | 50 / 0 | 8.54 -> 13.11 | 0 | 0.45 -> 1.65 |
| noise seed 5 | PASS | 168.71 -> 183.44 | +14.73 | 45 / 1 | 7.94 -> 12.23 | 0 | 2.2 -> 3.45 |
| noise seed 6 | PASS | 168.84 -> 178.33 | +9.49 | 42 / 3 | 6.81 -> 10.88 | 0 | 0.4 -> 1.4 |

Noise seeds: change +9.49 to +15.63, mean +12.90; verdicts ['PASS', 'PASS', 'FAIL', 'PASS', 'PASS', 'PASS'].

| place | today | R1A |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.89 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, WOODDESK, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1A | 345 | 96 | 441 | 0.2177 | 172 | 445 | 117 | 30 | 431 | 54 | 425 | 401.7273 | 34.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1A | 345 | 109 | 454 | 0.2401 | 180 | 455 | 121 | 32 | 433 | 55 | 426 | 404.0 | 35.2727 | 0 |
