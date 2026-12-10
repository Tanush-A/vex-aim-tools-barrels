# R1_hystA against R1

R1 + pixel hysteresis: today's pixels are seeds; a pixel up to 2 noise units outside a limit counts when joined to a seed (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 177.67 -> 184.03 | +6.36 | 18 / 13 | 3.72 -> 12.73 | 0 | 0.0 -> 2.8 |
| noise seed 1 | FAIL | 178.89 -> 182.69 | +3.81 | 18 / 17 | 4.94 -> 14.5 | 0 | 0.2 -> 1.8 |
| noise seed 2 | PASS | 177.56 -> 183.55 | +5.99 | 23 / 15 | 7.37 -> 13.16 | 0 | 0.4 -> 1.6 |
| noise seed 3 | FAIL | 183.03 -> 184.06 | +1.03 | 13 / 16 | 5.14 -> 12.8 | 0 | 0.4 -> 1.6 |
| noise seed 4 | FAIL | 179.53 -> 183.24 | +3.72 | 12 / 14 | 6.76 -> 13.39 | 0 | 0.6 -> 1.6 |
| noise seed 5 | FAIL | 173.31 -> 182.58 | +9.28 | 24 / 15 | 5.23 -> 15.52 | 0 | 0.4 -> 1.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 181.53 | +1.50 | 14 / 17 | 7.82 -> 13.13 | 0 | 2.4 -> 1.6 |

Noise seeds: change +1.03 to +9.28, mean +4.22; verdicts ['FAIL', 'PASS', 'FAIL', 'FAIL', 'FAIL', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_hystA |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 14.0 |
| home_wooddesk | 9.67 | 9.78 |
| home_bathtile | 14.25 | 13.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.75 |
| uc_palewood | 13.0 | 12.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 12.0 | 20.0 |

Reason: worse than the baseline by more than the noise in: boxes that are not on their barrel.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_hystA | 49 | 411 | 0.1192 | 61 | 36 | 56 | 387.64 | 42.64 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_hystA | 49 | 411 | 0.1192 | 61 | 36 | 56 | 387.64 | 42.64 | 0 |
