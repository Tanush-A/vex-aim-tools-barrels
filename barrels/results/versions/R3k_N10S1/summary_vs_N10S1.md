# R3k_N10S1 against N10S1

N10S1 + the cutout, part b only, fixed: no stripe join across the boundary between two ADJACENT outlines of one color, for that color only (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.42 | +0.25 | 1 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 192.86 | +0.00 | 0 / 0 | 4.85 -> 4.85 | 0 | 0.65 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.94 -> 181.56 | +0.61 | 3 / 0 | 7.41 -> 7.41 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 183.14 | +0.36 | 2 / 0 | 4.73 -> 4.73 | 0 | 0.2 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 186.39 | +0.00 | 0 / 0 | 6.16 -> 6.16 | 0 | 2.6 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.03 -> 184.28 | +0.25 | 1 / 0 | 6.73 -> 6.73 | 0 | 1.2 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 184.8 | +0.14 | 1 / 1 | 4.0 -> 4.0 | 0 | 1.4 -> 1.4 |

Noise seeds: change +0.00 to +0.61, mean +0.23; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | R3k_N10S1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.67 | 11.67 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 9.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 21.0 | 21.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 60 | 433 | 0.1386 | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| R3k_N10S1 | 57 | 433 | 0.1316 | 97 | 28 | 54 | 411.91 | 17.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| R3k_N10S1 | 64 | 441 | 0.1451 | 98 | 31 | 54 | 413.91 | 17.55 | 0 |
