# R1 against today

the liked package, no image correction: frame-edge rule + stage 12 + edge blend + side blend + horizon clip (2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 177.67 | +9.59 | 23 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 173.44 | +6.57 | 20 / 2 | 7.19 -> 9.12 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 177.38 | +6.68 | 16 / 2 | 5.82 -> 6.52 | 0 | 0.2 -> 0.2 |
| noise seed 3 | PASS | 169.9 -> 180.44 | +10.54 | 22 / 1 | 7.48 -> 12.65 | 0 | 1.2 -> 2.2 |
| noise seed 4 | PASS | 164.71 -> 173.08 | +8.38 | 23 / 0 | 8.54 -> 9.1 | 0 | 0.45 -> 0.45 |
| noise seed 5 | PASS | 168.71 -> 178.53 | +9.82 | 23 / 1 | 7.94 -> 9.69 | 0 | 2.2 -> 2.2 |
| noise seed 6 | PASS | 168.84 -> 175.06 | +6.22 | 23 / 3 | 6.81 -> 8.03 | 0 | 0.4 -> 0.4 |

Noise seeds: change +6.22 to +10.54, mean +8.04; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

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
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1 | 328 | 91 | 419 | 0.2172 | 141 | 419 | 79 | 31 | 411 | 43 | 403 | 382.9091 | 25.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| R1 | 328 | 91 | 419 | 0.2172 | 141 | 419 | 80 | 31 | 411 | 43 | 403 | 382.9091 | 25.4545 | 0 |
