# R1_avg3 against R1

R1 + each pixel reads the mean of its last 3 frames (still camera, still scene) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 177.67 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 179.78 | +0.89 | 8 / 8 | 4.94 -> 4.81 | 0 | 0.2 -> 0.2 |
| noise seed 2 | PASS | 177.56 -> 180.58 | +3.02 | 10 / 6 | 7.37 -> 5.11 | 0 | 0.4 -> 0.0 |
| noise seed 3 | FAIL | 183.03 -> 180.25 | -2.78 | 5 / 6 | 5.14 -> 5.57 | 0 | 0.4 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 178.67 | -0.86 | 2 / 6 | 6.76 -> 5.67 | 0 | 0.6 -> 0.2 |
| noise seed 5 | PASS | 173.31 -> 181.5 | +8.19 | 19 / 5 | 5.23 -> 5.31 | 0 | 0.4 -> 0.2 |
| noise seed 6 | PASS | 180.03 -> 183.25 | +3.22 | 8 / 3 | 7.82 -> 4.36 | 0 | 2.4 -> 0.0 |

Noise seeds: change -2.78 to +8.19, mean +1.95; verdicts ['NO CLEAR DIFFERENCE', 'PASS', 'FAIL', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS'].

| place | R1 | R1_avg3 |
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
| R1_avg3 | 24 | 396 | 0.0606 | 49 | 19 | 42 | 386.55 | 19.09 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_avg3 | 24 | 396 | 0.0606 | 49 | 19 | 42 | 386.55 | 19.09 | 0 |
