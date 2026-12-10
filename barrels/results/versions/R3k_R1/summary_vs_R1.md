# R3k_R1 against R1

R1 + the cutout, part b only, fixed: no stripe join across the boundary between two ADJACENT outlines of one color, for that color only (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 178.14 | +0.47 | 3 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 178.89 | +0.00 | 0 / 0 | 4.94 -> 5.19 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 178.03 | +0.47 | 3 / 0 | 7.37 -> 7.37 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 183.14 | +0.11 | 1 / 0 | 5.14 -> 5.14 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 179.75 | +0.22 | 2 / 0 | 6.76 -> 6.76 | 0 | 0.6 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 173.78 | +0.47 | 3 / 0 | 5.23 -> 5.48 | 0 | 0.4 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 180.03 | +0.00 | 0 / 0 | 7.82 -> 7.82 | 0 | 2.4 -> 2.4 |

Noise seeds: change +0.00 to +0.47, mean +0.21; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1 | R3k_R1 |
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
| R3k_R1 | 41 | 406 | 0.101 | 67 | 20 | 45 | 387.91 | 21.36 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R3k_R1 | 41 | 406 | 0.101 | 67 | 20 | 45 | 387.91 | 21.36 | 0 |
