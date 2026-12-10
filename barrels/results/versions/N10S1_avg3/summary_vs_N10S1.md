# N10S1_avg3 against N10S1

N10S1 + each pixel reads the mean of its last 3 frames (still camera, still scene) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | FAIL | 192.86 -> 187.92 | -4.94 | 2 / 15 | 4.85 -> 4.21 | 0 | 0.65 -> 1.85 |
| noise seed 2 | PASS | 180.94 -> 190.03 | +9.08 | 18 / 7 | 7.41 -> 4.76 | 0 | 2.6 -> 0.2 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 186.64 | +3.86 | 12 / 8 | 4.73 -> 3.3 | 0 | 0.2 -> 0.6 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 186.06 | -0.33 | 8 / 11 | 6.16 -> 3.81 | 0 | 2.6 -> 0.0 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 187.97 | +3.94 | 8 / 10 | 6.73 -> 5.21 | 0 | 1.2 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 187.28 | +2.62 | 9 / 9 | 4.0 -> 3.6 | 0 | 1.4 -> 1.85 |

Noise seeds: change -4.94 to +9.08, mean +2.37; verdicts ['FAIL', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_avg3 |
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
| N10S1_avg3 | 43 | 427 | 0.1007 | 72 | 19 | 56 | 409.55 | 14.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_avg3 | 45 | 430 | 0.1047 | 72 | 19 | 56 | 410.73 | 14.73 | 0 |
