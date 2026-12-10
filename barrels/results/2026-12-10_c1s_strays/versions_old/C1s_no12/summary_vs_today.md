# C1s_no12 against today

REFERENCE ONLY: C1s without stage 12 (what stage 12 is worth to C1s, and its share of the strays) (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 179.44 | +11.37 | 34 / 1 | 3.02 -> 2.77 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 180.97 | +8.18 | 28 / 6 | 4.24 -> 4.58 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 178.77 | +6.97 | 31 / 6 | 6.01 -> 4.78 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 180.19 | +7.76 | 27 / 2 | 4.19 -> 4.73 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 178.97 | +6.70 | 29 / 6 | 5.44 -> 5.86 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 178.69 | +10.46 | 34 / 2 | 4.98 -> 6.09 | 0 | 0.4 -> 1.6 |
| noise seed 6 | PASS | 173.41 -> 180.47 | +7.06 | 27 / 5 | 6.16 -> 7.14 | 0 | 1.4 -> 1.4 |

Noise seeds: change +6.70 to +10.46, mean +7.85; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | C1s_no12 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.44 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 12.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: shown on/off.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_no12 | 381 | 29 | 410 | 0.0707 | 52 | 419 | 14 | 19 | 418 | 23 | 417 | 397.4545 | 17.8182 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_no12 | 381 | 29 | 410 | 0.0707 | 52 | 419 | 14 | 19 | 418 | 23 | 417 | 397.4545 | 17.8182 | 0 |
