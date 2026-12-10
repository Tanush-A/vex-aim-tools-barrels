# R1_med3 against R1

R1 + each pixel reads the middle value of its last 3 frames (still camera) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 177.67 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 179.78 | +0.89 | 6 / 6 | 4.94 -> 6.66 | 0 | 0.2 -> 0.6 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 178.89 | +1.33 | 8 / 4 | 7.37 -> 6.64 | 0 | 0.4 -> 2.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 182.39 | -0.64 | 7 / 6 | 5.14 -> 7.71 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 178.69 | -0.83 | 1 / 6 | 6.76 -> 8.41 | 0 | 0.6 -> 3.2 |
| noise seed 5 | PASS | 173.31 -> 180.14 | +6.83 | 13 / 2 | 5.23 -> 6.31 | 0 | 0.4 -> 0.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 178.22 | -1.81 | 5 / 4 | 7.82 -> 2.74 | 0 | 2.4 -> 0.0 |

Noise seeds: change -1.81 to +6.83, mean +0.96; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_med3 |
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
| R1_med3 | 27 | 399 | 0.0677 | 48 | 15 | 42 | 387.64 | 18.0 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_med3 | 27 | 399 | 0.0677 | 48 | 15 | 42 | 387.64 | 18.0 | 0 |
