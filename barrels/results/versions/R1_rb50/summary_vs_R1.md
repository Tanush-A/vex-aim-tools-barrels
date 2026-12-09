# R1_rb50 against R1

R1 + robust extents: a row or column counts with at least 0.5 of the typical one (x_robust; R2 switches, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 177.67 -> 172.11 | -5.56 | 5 / 10 | 3.72 -> 7.07 | 0 | 0.0 -> 0.0 |
| noise seed 1 | FAIL | 178.89 -> 174.19 | -4.69 | 10 / 11 | 4.94 -> 8.59 | 0 | 0.2 -> 0.2 |
| noise seed 2 | FAIL | 177.56 -> 170.22 | -7.33 | 7 / 12 | 7.37 -> 6.69 | 0 | 0.4 -> 0.6 |
| noise seed 3 | FAIL | 183.03 -> 175.31 | -7.72 | 10 / 13 | 5.14 -> 9.91 | 0 | 0.4 -> 0.2 |
| noise seed 4 | FAIL | 179.53 -> 173.58 | -5.94 | 7 / 10 | 6.76 -> 13.56 | 0 | 0.6 -> 2.8 |
| noise seed 5 | FAIL | 173.31 -> 168.22 | -5.08 | 11 / 10 | 5.23 -> 9.23 | 0 | 0.4 -> 0.4 |
| noise seed 6 | FAIL | 180.03 -> 174.31 | -5.72 | 8 / 9 | 7.82 -> 11.77 | 0 | 2.4 -> 2.2 |

Noise seeds: change -7.72 to -4.69, mean -6.08; verdicts ['FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | R1 | R1_rb50 |
|---|---|---|
| home_white | 28.0 | 26.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.11 |
| home_bathtile | 14.25 | 14.0 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.0 |
| uc_palewood | 13.0 | 12.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 12.0 | 9.0 |

Reason: worse than the baseline by more than the noise in: found over all places; found at home_white, home_black.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_rb50 | 42 | 399 | 0.1053 | 67 | 23 | 50 | 383.0 | 26.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_rb50 | 42 | 399 | 0.1053 | 67 | 23 | 50 | 383.0 | 26.55 | 0 |
