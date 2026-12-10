# N10S1_rc25 against N10S1

N10S1 + robust side columns: a body column counts with at least 0.25 of the typical column (x_robust_cols; R2 switches, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 188.5 | -0.67 | 3 / 1 | 2.72 -> 4.72 | 0 | 0.45 -> 1.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 191.86 | -1.00 | 1 / 2 | 4.85 -> 6.1 | 0 | 0.65 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.94 -> 181.06 | +0.11 | 4 / 3 | 7.41 -> 8.91 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 182.14 | -0.64 | 2 / 1 | 4.73 -> 4.48 | 0 | 0.2 -> 0.2 |
| noise seed 4 | FAIL | 186.39 -> 184.14 | -2.25 | 3 / 3 | 6.16 -> 7.41 | 0 | 2.6 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 183.28 | -0.75 | 4 / 4 | 6.73 -> 9.07 | 0 | 1.2 -> 1.2 |
| noise seed 6 | FAIL | 184.66 -> 183.27 | -1.39 | 5 / 4 | 4.0 -> 6.05 | 0 | 1.4 -> 2.4 |

Noise seeds: change -2.25 to +0.11, mean -0.99; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL'].

| place | N10S1 | N10S1_rc25 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 12.0 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 20.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| N10S1_rc25 | 58 | 433 | 0.1339 | 88 | 33 | 60 | 411.18 | 18.82 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_rc25 | 63 | 439 | 0.1435 | 90 | 36 | 60 | 413.27 | 18.82 | 0 |
