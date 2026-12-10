# R1_med5 against R1

R1 + each pixel reads the middle value of its last 5 frames (still camera) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 177.67 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 182.0 | +3.11 | 9 / 5 | 4.94 -> 9.06 | 0 | 0.2 -> 3.0 |
| noise seed 2 | PASS | 177.56 -> 180.28 | +2.72 | 10 / 4 | 7.37 -> 5.09 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 183.03 -> 175.89 | -7.14 | 3 / 10 | 5.14 -> 4.81 | 0 | 0.4 -> 0.0 |
| noise seed 4 | PASS | 179.53 -> 179.81 | +0.28 | 3 / 6 | 6.76 -> 5.12 | 0 | 0.6 -> 0.0 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 177.25 | +3.94 | 12 / 3 | 5.23 -> 7.94 | 0 | 0.4 -> 3.0 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 179.25 | -0.78 | 5 / 4 | 7.82 -> 6.06 | 0 | 2.4 -> 1.2 |

Noise seeds: change -7.14 to +3.94, mean +0.35; verdicts ['NO CLEAR DIFFERENCE', 'PASS', 'FAIL', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_med5 |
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
| R1_med5 | 21 | 396 | 0.053 | 43 | 22 | 30 | 387.27 | 18.0 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_med5 | 21 | 396 | 0.053 | 43 | 22 | 30 | 387.27 | 18.0 | 0 |
