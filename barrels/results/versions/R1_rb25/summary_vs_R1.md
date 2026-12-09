# R1_rb25 against R1

R1 + robust extents: a row or column counts with at least 0.25 of the typical one (x_robust; R2 switches, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 177.67 -> 174.89 | -2.78 | 3 / 4 | 3.72 -> 3.31 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 177.69 | -1.19 | 9 / 5 | 4.94 -> 4.64 | 0 | 0.2 -> 0.2 |
| noise seed 2 | FAIL | 177.56 -> 172.39 | -5.17 | 3 / 7 | 7.37 -> 5.16 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 183.03 -> 177.58 | -5.44 | 6 / 7 | 5.14 -> 6.43 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 179.53 -> 175.86 | -3.67 | 3 / 4 | 6.76 -> 8.46 | 0 | 0.6 -> 0.6 |
| noise seed 5 | FAIL | 173.31 -> 170.47 | -2.83 | 9 / 5 | 5.23 -> 6.48 | 0 | 0.4 -> 0.4 |
| noise seed 6 | FAIL | 180.03 -> 175.83 | -4.19 | 6 / 5 | 7.82 -> 7.34 | 0 | 2.4 -> 2.4 |

Noise seeds: change -5.44 to -1.19, mean -3.75; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | R1 | R1_rb25 |
|---|---|---|
| home_white | 28.0 | 27.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 9.89 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 10.0 |

Reason: worse than the baseline by more than the noise in: found at home_black.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_rb25 | 40 | 403 | 0.0993 | 61 | 23 | 38 | 385.64 | 20.82 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_rb25 | 40 | 403 | 0.0993 | 61 | 23 | 38 | 385.64 | 20.82 | 0 |
