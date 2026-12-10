# R1A against today

R1 + add-only correction: R1's boxes kept; R1 with the corrected color step (mode K) only adds boxes on no kept box

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 183.39 | +15.31 | 40 / 1 | 3.02 -> 5.09 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 172.79 -> 184.94 | +12.15 | 37 / 2 | 4.24 -> 6.49 | 0 | 0.2 -> 0.85 |
| noise seed 2 | PASS | 171.8 -> 180.25 | +8.45 | 33 / 1 | 6.01 -> 11.74 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 186.11 | +13.68 | 46 / 1 | 4.19 -> 7.72 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 183.69 | +11.42 | 40 / 1 | 5.44 -> 10.11 | 0 | 0.4 -> 2.8 |
| noise seed 5 | PASS | 168.24 -> 180.72 | +12.48 | 40 / 2 | 4.98 -> 7.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 184.19 | +10.78 | 38 / 1 | 6.16 -> 9.97 | 0 | 1.4 -> 3.6 |

Noise seeds: change +8.45 to +13.68, mean +11.49; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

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
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| R1A | 377 | 47 | 424 | 0.1108 | 89 | 432 | 54 | 11 | 422 | 30 | 421 | 403.3636 | 29.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| R1A | 378 | 55 | 433 | 0.127 | 90 | 437 | 54 | 12 | 424 | 30 | 423 | 405.5455 | 29.3636 | 0 |
