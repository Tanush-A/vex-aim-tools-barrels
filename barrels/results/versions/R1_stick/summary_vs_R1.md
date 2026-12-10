# R1_stick against R1

R1 + a painted pixel stays painted until its reading is 2 noise units outside a limit (hysteresis in time; the first frame is today's mask) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 177.67 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 178.89 -> 186.53 | +7.64 | 13 / 7 | 4.94 -> 7.59 | 0 | 0.2 -> 1.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 181.03 | +3.47 | 8 / 5 | 7.37 -> 7.93 | 0 | 0.4 -> 0.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 182.47 | -0.56 | 5 / 2 | 5.14 -> 6.09 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 179.53 -> 187.28 | +7.75 | 11 / 4 | 6.76 -> 6.73 | 0 | 0.6 -> 0.4 |
| noise seed 5 | PASS | 173.31 -> 181.53 | +8.22 | 13 / 3 | 5.23 -> 10.14 | 0 | 0.4 -> 2.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 181.22 | +1.19 | 8 / 4 | 7.82 -> 7.59 | 0 | 2.4 -> 0.4 |

Noise seeds: change -0.56 to +8.22, mean +4.62; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_stick |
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
| R1_stick | 49 | 409 | 0.1198 | 67 | 31 | 47 | 391.36 | 26.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_stick | 49 | 409 | 0.1198 | 67 | 31 | 47 | 391.36 | 26.73 | 0 |
