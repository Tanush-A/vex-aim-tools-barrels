# R3k_N10S1 against today

N10S1 + the cutout, part b only, fixed: no stripe join across the boundary between two ADJACENT outlines of one color, for that color only (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 189.42 | +21.34 | 58 / 6 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 192.86 | +20.07 | 58 / 6 | 4.24 -> 4.85 | 0 | 0.2 -> 0.65 |
| noise seed 2 | PASS | 171.8 -> 181.56 | +9.76 | 50 / 10 | 6.01 -> 7.41 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 183.14 | +10.71 | 51 / 10 | 4.19 -> 4.73 | 0 | 0.4 -> 0.2 |
| noise seed 4 | PASS | 172.27 -> 186.39 | +14.12 | 53 / 10 | 5.44 -> 6.16 | 0 | 0.4 -> 2.6 |
| noise seed 5 | PASS | 168.24 -> 184.28 | +16.04 | 55 / 6 | 4.98 -> 6.73 | 0 | 0.4 -> 1.2 |
| noise seed 6 | PASS | 173.41 -> 184.8 | +11.39 | 51 / 9 | 6.16 -> 4.0 | 0 | 1.4 -> 1.4 |

Noise seeds: change +9.76 to +20.07, mean +13.68; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R3k_N10S1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.67 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 21.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3k_N10S1 | 57 | 433 | 0.1316 | 97 | 28 | 54 | 411.91 | 17.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3k_N10S1 | 64 | 441 | 0.1451 | 98 | 31 | 54 | 413.91 | 17.55 | 0 |
