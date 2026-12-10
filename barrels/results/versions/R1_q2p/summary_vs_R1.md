# R1_q2p against R1

R1 + a second proposer, add-only: a stage 11 stripe at the weaker floor 0.9 whose body stands out from the table beside it by 0.5 (bodytable.propose; 2026-12-09_r6_body rule a)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 184.33 | +6.67 | 15 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 180.19 | +1.31 | 8 / 0 | 4.94 -> 4.94 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 181.22 | +3.67 | 12 / 0 | 7.37 -> 7.37 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 185.33 | +2.31 | 9 / 0 | 5.14 -> 5.14 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 181.94 | +2.42 | 10 / 0 | 6.76 -> 6.76 | 0 | 0.6 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 178.72 | +5.42 | 13 / 0 | 5.23 -> 5.23 | 0 | 0.4 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 183.33 | +3.31 | 10 / 0 | 7.82 -> 7.82 | 0 | 2.4 -> 2.4 |

Noise seeds: change +1.31 to +5.42, mean +3.07; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_q2p |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.33 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_q2p | 47 | 418 | 0.1124 | 74 | 22 | 52 | 396.82 | 21.27 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_q2p | 47 | 418 | 0.1124 | 74 | 22 | 52 | 396.82 | 21.27 | 0 |
