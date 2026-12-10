# R1_q2g against R1

R1 with stage 11's check 'the orange part reads reddish at all' replaced by 'redder than the table beside it by 0.5' (ContrastConfig.x_orange_vs_table; 2026-12-09_r6_body rule b)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 177.67 -> 174.53 | -3.14 | 1 / 26 | 3.72 -> 4.61 | 0 | 0.0 -> 1.0 |
| noise seed 1 | FAIL | 178.89 -> 174.75 | -4.14 | 0 / 26 | 4.94 -> 5.83 | 0 | 0.2 -> 1.2 |
| noise seed 2 | FAIL | 177.56 -> 175.42 | -2.14 | 2 / 26 | 7.37 -> 8.01 | 0 | 0.4 -> 1.4 |
| noise seed 3 | FAIL | 183.03 -> 178.78 | -4.25 | 0 / 27 | 5.14 -> 6.03 | 0 | 0.4 -> 1.4 |
| noise seed 4 | FAIL | 179.53 -> 178.5 | -1.03 | 3 / 25 | 6.76 -> 7.28 | 0 | 0.6 -> 1.6 |
| noise seed 5 | FAIL | 173.31 -> 172.17 | -1.14 | 3 / 26 | 5.23 -> 5.62 | 0 | 0.4 -> 1.4 |
| noise seed 6 | FAIL | 180.03 -> 178.78 | -1.25 | 3 / 27 | 7.82 -> 7.71 | 0 | 2.4 -> 2.4 |

Noise seeds: change -4.25 to -1.03, mean -2.32; verdicts ['FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | R1 | R1_q2g |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 7.78 |
| home_bathtile | 14.25 | 12.0 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 13.0 |

Reason: worse than the baseline by more than the noise in: found at home_wooddesk, home_bathtile.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_q2g | 49 | 384 | 0.1276 | 69 | 29 | 52 | 362.0 | 19.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_q2g | 49 | 384 | 0.1276 | 69 | 29 | 52 | 362.0 | 19.55 | 0 |
