# C1s_bx against today

C1s + stage 12 through the still camera, per box: a box stage 12 adds is kept only when a box of its color was proposed on it in each of the 2 frames before (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.81 | +16.73 | 41 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 184.47 | +11.68 | 31 / 4 | 4.24 -> 5.03 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 182.13 | +10.33 | 35 / 5 | 6.01 -> 5.53 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 184.56 | +12.12 | 33 / 2 | 4.19 -> 4.98 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 184.69 | +12.42 | 36 / 4 | 5.44 -> 6.36 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 183.17 | +14.93 | 40 / 1 | 4.98 -> 7.59 | 0 | 0.4 -> 2.6 |
| noise seed 6 | PASS | 173.41 -> 184.19 | +10.78 | 33 / 4 | 6.16 -> 7.54 | 0 | 1.4 -> 1.4 |

Noise seeds: change +10.33 to +14.93, mean +12.04; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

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

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: shown on/off.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_bx | 389 | 28 | 417 | 0.0671 | 55 | 427 | 21 | 21 | 426 | 26 | 425 | 405.0909 | 21.1818 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_bx | 389 | 28 | 417 | 0.0671 | 55 | 427 | 21 | 21 | 426 | 26 | 425 | 405.0909 | 21.1818 | 0 |
