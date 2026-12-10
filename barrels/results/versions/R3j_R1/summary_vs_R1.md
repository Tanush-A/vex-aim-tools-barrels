# R3j_R1 against R1

R1 + the cutout, part b only: no stripe join across two outlines (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 178.14 | +0.47 | 3 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 178.64 | -0.25 | 0 / 1 | 4.94 -> 5.44 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 177.78 | +0.22 | 3 / 1 | 7.37 -> 7.37 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 183.14 | +0.11 | 1 / 0 | 5.14 -> 5.14 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 179.75 | +0.22 | 2 / 0 | 6.76 -> 6.51 | 0 | 0.6 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 173.78 | +0.47 | 3 / 0 | 5.23 -> 5.48 | 0 | 0.4 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 180.03 | +0.00 | 0 / 0 | 7.82 -> 7.57 | 0 | 2.4 -> 2.4 |

Noise seeds: change -0.25 to +0.47, mean +0.13; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1 | R3j_R1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 9.89 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 12.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R3j_R1 | 42 | 406 | 0.1034 | 67 | 26 | 45 | 387.55 | 21.27 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R3j_R1 | 42 | 406 | 0.1034 | 67 | 26 | 45 | 387.55 | 21.27 | 0 |
