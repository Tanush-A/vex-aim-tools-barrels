# R1 against today

the liked package, no image correction: frame-edge rule + stage 12 + edge blend + side blend + horizon clip (2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 177.67 | +9.59 | 23 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 178.89 | +6.09 | 17 / 2 | 4.24 -> 4.94 | 0 | 0.2 -> 0.2 |
| noise seed 2 | PASS | 171.8 -> 177.56 | +5.76 | 18 / 1 | 6.01 -> 7.37 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 183.03 | +10.59 | 22 / 1 | 4.19 -> 5.14 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 179.53 | +7.26 | 21 / 1 | 5.44 -> 6.76 | 0 | 0.4 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 173.31 | +5.07 | 17 / 2 | 4.98 -> 5.23 | 0 | 0.4 -> 0.4 |
| noise seed 6 | PASS | 173.41 -> 180.03 | +6.62 | 19 / 1 | 6.16 -> 7.82 | 0 | 1.4 -> 2.4 |

Noise seeds: change +5.07 to +10.59, mean +6.90; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS'].

| place | today | R1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.67 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 12.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| R1 | 361 | 45 | 406 | 0.1108 | 75 | 413 | 38 | 13 | 406 | 25 | 405 | 386.0909 | 21.2727 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| R1 | 361 | 45 | 406 | 0.1108 | 75 | 413 | 38 | 13 | 406 | 25 | 405 | 386.0909 | 21.2727 | 0 |
