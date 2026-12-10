# N10S1_med5 against N10S1

N10S1 + each pixel reads the middle value of its last 5 frames (still camera) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | FAIL | 192.86 -> 188.17 | -4.69 | 3 / 15 | 4.85 -> 3.6 | 0 | 0.65 -> 1.45 |
| noise seed 2 | PASS | 180.94 -> 187.39 | +6.44 | 18 / 8 | 7.41 -> 3.7 | 0 | 2.6 -> 0.45 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 185.67 | +2.89 | 12 / 10 | 4.73 -> 3.61 | 0 | 0.2 -> 0.76 |
| noise seed 4 | PASS | 186.39 -> 189.92 | +3.53 | 12 / 11 | 6.16 -> 4.01 | 0 | 2.6 -> 1.45 |
| noise seed 5 | PASS | 184.03 -> 188.28 | +4.25 | 9 / 7 | 6.73 -> 4.9 | 0 | 1.2 -> 1.45 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 186.31 | +1.64 | 9 / 11 | 4.0 -> 3.2 | 0 | 1.4 -> 0.45 |

Noise seeds: change -4.69 to +6.44, mean +2.34; verdicts ['FAIL', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_med5 |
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
| N10S1_med5 | 35 | 424 | 0.0825 | 74 | 21 | 54 | 409.73 | 15.09 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_med5 | 36 | 426 | 0.0845 | 75 | 21 | 54 | 410.82 | 15.09 | 0 |
