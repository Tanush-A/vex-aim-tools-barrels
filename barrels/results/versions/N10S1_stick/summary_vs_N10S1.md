# N10S1_stick against N10S1

N10S1 + a painted pixel stays painted until its reading is 2 noise units outside a limit (hysteresis in time; the first frame is today's mask) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.86 -> 191.55 | -1.31 | 5 / 8 | 4.85 -> 6.22 | 0 | 0.65 -> 1.65 |
| noise seed 2 | PASS | 180.94 -> 188.64 | +7.69 | 16 / 4 | 7.41 -> 5.87 | 0 | 2.6 -> 1.05 |
| noise seed 3 | NO CLEAR DIFFERENCE | 182.78 -> 186.61 | +3.83 | 13 / 5 | 4.73 -> 5.27 | 0 | 0.2 -> 1.65 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 186.5 | +0.11 | 8 / 4 | 6.16 -> 6.67 | 0 | 2.6 -> 1.4 |
| noise seed 5 | PASS | 184.03 -> 190.17 | +6.14 | 11 / 5 | 6.73 -> 6.22 | 0 | 1.2 -> 0.85 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 186.72 | +2.06 | 10 / 10 | 4.0 -> 6.96 | 0 | 1.4 -> 2.65 |

Noise seeds: change -1.31 to +7.69, mean +3.09; verdicts ['NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_stick |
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
| N10S1_stick | 53 | 435 | 0.1218 | 100 | 13 | 49 | 413.09 | 17.82 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_stick | 61 | 444 | 0.1374 | 101 | 16 | 49 | 415.45 | 17.82 | 0 |
