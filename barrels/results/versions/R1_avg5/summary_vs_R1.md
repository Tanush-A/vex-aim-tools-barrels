# R1_avg5 against R1

R1 + each pixel reads the mean of its last 5 frames (still camera, still scene) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 177.67 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 178.03 | -0.86 | 7 / 8 | 4.94 -> 4.86 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 179.72 | +2.16 | 8 / 5 | 7.37 -> 6.31 | 0 | 0.4 -> 2.0 |
| noise seed 3 | FAIL | 183.03 -> 179.92 | -3.11 | 5 / 9 | 5.14 -> 4.26 | 0 | 0.4 -> 0.0 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 179.69 | +0.17 | 5 / 9 | 6.76 -> 5.61 | 0 | 0.6 -> 0.0 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 177.39 | +4.08 | 13 / 4 | 5.23 -> 9.69 | 0 | 0.4 -> 3.2 |
| noise seed 6 | FAIL | 180.03 -> 175.53 | -4.50 | 4 / 10 | 7.82 -> 3.47 | 0 | 2.4 -> 0.0 |

Noise seeds: change -4.50 to +4.08, mean -0.34; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL'].

| place | R1 | R1_avg5 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 9.67 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 12.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_avg5 | 26 | 396 | 0.0657 | 39 | 21 | 34 | 386.55 | 17.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_avg5 | 26 | 396 | 0.0657 | 39 | 21 | 34 | 386.55 | 17.73 | 0 |
