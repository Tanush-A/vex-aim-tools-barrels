# N10S1_q2g against N10S1

N10S1 with stage 11's check 'the orange part reads reddish at all' replaced by 'redder than the table beside it by 0.5' (ContrastConfig.x_orange_vs_table; 2026-12-09_r6_body rule b)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 2 / 2 | 2.72 -> 4.83 | 0 | 0.45 -> 2.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 192.64 | -0.22 | 0 / 2 | 4.85 -> 5.85 | 0 | 0.65 -> 1.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.94 -> 179.94 | -1.00 | 1 / 2 | 7.41 -> 7.41 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 183.67 | +0.89 | 1 / 1 | 4.73 -> 5.73 | 0 | 0.2 -> 1.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 185.17 | -1.22 | 1 / 4 | 6.16 -> 6.16 | 0 | 2.6 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 186.92 | +2.89 | 4 / 2 | 6.73 -> 6.73 | 0 | 1.2 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 187.55 | +2.89 | 3 / 1 | 4.0 -> 5.0 | 0 | 1.4 -> 2.4 |

Noise seeds: change -1.22 to +2.89, mean +0.71; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_q2g |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 11.67 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 21.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| N10S1_q2g | 62 | 434 | 0.1429 | 99 | 36 | 57 | 410.18 | 18.64 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_q2g | 69 | 442 | 0.1561 | 100 | 39 | 57 | 412.18 | 18.64 | 0 |
