# N10S1_q2p against N10S1

N10S1 + a second proposer, add-only: a stage 11 stripe at the weaker floor 0.9 whose body stands out from the table beside it by 0.5 (bodytable.propose; 2026-12-09_r6_body rule a)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 190.61 | +1.44 | 8 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 193.72 | +0.86 | 4 / 0 | 4.85 -> 4.96 | 0 | 0.65 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.94 -> 184.17 | +3.22 | 8 / 0 | 7.41 -> 7.41 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 184.64 | +1.86 | 5 / 0 | 4.73 -> 4.73 | 0 | 0.2 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 187.25 | +0.86 | 4 / 0 | 6.16 -> 6.16 | 0 | 2.6 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 185.0 | +0.97 | 5 / 0 | 6.73 -> 6.73 | 0 | 1.2 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 185.52 | +0.86 | 4 / 0 | 4.0 -> 4.0 | 0 | 1.4 -> 1.4 |

Noise seeds: change +0.86 to +3.22, mean +1.44; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_q2p |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 12.11 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 21.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| N10S1_q2p | 56 | 437 | 0.1281 | 101 | 28 | 61 | 416.45 | 17.64 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_q2p | 63 | 445 | 0.1416 | 102 | 31 | 61 | 418.45 | 17.64 | 0 |
