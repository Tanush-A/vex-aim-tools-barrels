# N10S1_med3stick against N10S1

N10S1 + each pixel reads the middle value of its last 3 frames (still camera); and a painted pixel stays painted until its reading is 2 noise units outside a limit (hysteresis in time; the first frame is today's mask) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 189.17 -> 189.17 | +0.00 | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | FAIL | 192.86 -> 185.53 | -7.33 | 3 / 16 | 4.85 -> 5.08 | 0 | 0.65 -> 0.6 |
| noise seed 2 | PASS | 180.94 -> 186.97 | +6.03 | 17 / 4 | 7.41 -> 6.36 | 0 | 2.6 -> 0.8 |
| noise seed 3 | PASS | 182.78 -> 188.56 | +5.78 | 12 / 8 | 4.73 -> 6.34 | 0 | 0.2 -> 1.85 |
| noise seed 4 | NO CLEAR DIFFERENCE | 186.39 -> 187.11 | +0.72 | 11 / 7 | 6.16 -> 5.16 | 0 | 2.6 -> 0.4 |
| noise seed 5 | PASS | 184.03 -> 187.92 | +3.89 | 10 / 7 | 6.73 -> 4.27 | 0 | 1.2 -> 0.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.66 -> 188.92 | +4.26 | 12 / 9 | 4.0 -> 4.51 | 0 | 1.4 -> 0.2 |

Noise seeds: change -7.33 to +6.03, mean +2.23; verdicts ['FAIL', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | N10S1 | N10S1_med3stick |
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
| N10S1_med3stick | 42 | 429 | 0.0979 | 67 | 18 | 48 | 411.27 | 19.45 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| N10S1 | 67 | 441 | 0.1519 | 99 | 34 | 57 | 413.09 | 17.55 | 0 |
| N10S1_med3stick | 44 | 432 | 0.1019 | 67 | 18 | 48 | 412.55 | 19.55 | 0 |
