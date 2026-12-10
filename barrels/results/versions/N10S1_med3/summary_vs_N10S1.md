# N10S1_med3 against N10S1

N10S1 + each pixel reads the middle value of its last 3 frames (still camera) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | FAIL | 192.86 -> 187.17 | -5.69 | 3 / 16 | 4.85 -> 5.66 | 0 | 0.65 -> 1.65 |
| noise seed 2 | PASS | 180.94 -> 186.69 | +5.75 | 13 / 8 | 7.41 -> 5.25 | 0 | 2.6 -> 0.6 |
| noise seed 3 | PASS | 182.78 -> 189.53 | +6.75 | 13 / 7 | 4.73 -> 4.72 | 0 | 0.2 -> 1.51 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 189.42 | +3.03 | 11 / 9 | 6.16 -> 5.65 | 0 | 2.6 -> 1.2 |
| noise seed 5 | PASS | 184.03 -> 186.69 | +2.67 | 7 / 7 | 6.73 -> 4.85 | 0 | 1.2 -> 0.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 188.67 | +4.01 | 13 / 11 | 4.0 -> 4.96 | 0 | 1.4 -> 1.65 |

Noise seeds: change -5.69 to +6.75, mean +2.75; verdicts ['FAIL', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_med3 |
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
| N10S1_med3 | 49 | 430 | 0.114 | 82 | 23 | 65 | 409.18 | 16.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_med3 | 50 | 432 | 0.1157 | 82 | 23 | 65 | 410.27 | 16.55 | 0 |
