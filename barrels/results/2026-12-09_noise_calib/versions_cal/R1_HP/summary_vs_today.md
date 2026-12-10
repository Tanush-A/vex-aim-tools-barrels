# R1_HP against today

R1 + the half pass; only a stripe seen in part (its run under 0.7 W): the R4 candidate

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 181.67 | +13.59 | 33 / 1 | 3.02 -> 4.32 | 0 | 0.0 -> 0.4 |
| noise seed 1 | PASS | 166.87 -> 176.94 | +10.07 | 31 / 2 | 7.19 -> 11.33 | 0 | 1.4 -> 2.05 |
| noise seed 2 | PASS | 170.7 -> 181.24 | +10.54 | 26 / 2 | 5.82 -> 7.92 | 0 | 0.2 -> 0.6 |
| noise seed 3 | FAIL | 169.9 -> 183.69 | +13.79 | 29 / 1 | 7.48 -> 14.07 | 0 | 1.2 -> 2.4 |
| noise seed 4 | PASS | 164.71 -> 175.83 | +11.13 | 31 / 0 | 8.54 -> 10.75 | 0 | 0.45 -> 1.65 |
| noise seed 5 | PASS | 168.71 -> 181.53 | +12.82 | 29 / 1 | 7.94 -> 10.94 | 0 | 2.2 -> 3.2 |
| noise seed 6 | PASS | 168.84 -> 177.31 | +8.47 | 32 / 3 | 6.81 -> 9.48 | 0 | 0.4 -> 0.6 |

Noise seeds: change +8.47 to +13.79, mean +11.14; verdicts ['PASS', 'PASS', 'FAIL', 'PASS', 'PASS', 'PASS'].

| place | today | R1_HP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.67 |
| home_bathtile | 13.5 | 14.75 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 14.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1_HP | 337 | 90 | 427 | 0.2108 | 155 | 431 | 93 | 33 | 421 | 48 | 414 | 391.4545 | 28.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1_HP | 337 | 90 | 427 | 0.2108 | 155 | 431 | 96 | 33 | 421 | 48 | 414 | 391.4545 | 29.1818 | 0 |
