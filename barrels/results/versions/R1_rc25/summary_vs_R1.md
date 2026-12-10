# R1_rc25 against R1

R1 + robust side columns: a body column counts with at least 0.25 of the typical column (x_robust_cols; R2 switches, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 177.67 -> 175.92 | -1.75 | 1 / 2 | 3.72 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 178.0 | -0.89 | 3 / 3 | 4.94 -> 5.44 | 0 | 0.2 -> 0.2 |
| noise seed 2 | FAIL | 177.56 -> 172.31 | -5.25 | 0 / 6 | 7.37 -> 7.01 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 183.03 -> 178.14 | -4.89 | 1 / 5 | 5.14 -> 5.28 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 179.53 -> 176.89 | -2.64 | 2 / 3 | 6.76 -> 6.76 | 0 | 0.6 -> 0.6 |
| noise seed 5 | FAIL | 173.31 -> 169.56 | -3.75 | 1 / 4 | 5.23 -> 5.73 | 0 | 0.4 -> 0.4 |
| noise seed 6 | FAIL | 180.03 -> 177.14 | -2.89 | 1 / 3 | 7.82 -> 8.21 | 0 | 2.4 -> 2.4 |

Noise seeds: change -5.25 to -0.89, mean -3.39; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | R1 | R1_rc25 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 9.67 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 10.0 |

Reason: worse than the baseline by more than the noise in: found at home_black.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_rc25 | 44 | 403 | 0.1092 | 69 | 26 | 49 | 383.18 | 21.91 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_rc25 | 44 | 403 | 0.1092 | 69 | 26 | 49 | 383.18 | 21.91 | 0 |
