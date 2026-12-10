# R3_N10S1 against N10S1

N10S1 + the cutout: wider colors inside a stripe's outline + no stripe join across two outlines (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 188.39 | -0.78 | 5 / 4 | 2.72 -> 3.37 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 191.86 | -1.00 | 4 / 5 | 4.85 -> 4.85 | 0 | 0.65 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.94 -> 182.11 | +1.17 | 10 / 2 | 7.41 -> 7.8 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 184.39 | +1.61 | 9 / 5 | 4.73 -> 5.65 | 0 | 0.2 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 186.75 | +0.36 | 6 / 4 | 6.16 -> 6.11 | 0 | 2.6 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 184.28 | +0.25 | 4 / 3 | 6.73 -> 7.9 | 0 | 1.2 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 184.16 | -0.50 | 5 / 4 | 4.0 -> 4.95 | 0 | 1.4 -> 1.4 |

Noise seeds: change -1.00 to +1.61, mean +0.32; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | R3_N10S1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 11.89 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 20.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| R3_N10S1 | 40 | 431 | 0.0928 | 56 | 32 | 31 | 412.73 | 16.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| R3_N10S1 | 47 | 439 | 0.1071 | 57 | 35 | 31 | 414.73 | 16.73 | 0 |
