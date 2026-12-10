# R3_N10S1 against today

N10S1 + the cutout: wider colors inside a stripe's outline + no stripe join across two outlines (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 188.39 | +20.31 | 57 / 5 | 3.02 -> 3.37 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 172.79 -> 191.86 | +19.07 | 57 / 6 | 4.24 -> 4.85 | 0 | 0.2 -> 0.65 |
| noise seed 2 | PASS | 171.8 -> 182.11 | +10.31 | 51 / 6 | 6.01 -> 7.8 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 184.39 | +11.96 | 50 / 7 | 4.19 -> 5.65 | 0 | 0.4 -> 0.2 |
| noise seed 4 | PASS | 172.27 -> 186.75 | +14.48 | 51 / 6 | 5.44 -> 6.11 | 0 | 0.4 -> 2.6 |
| noise seed 5 | PASS | 168.24 -> 184.28 | +16.04 | 54 / 5 | 4.98 -> 7.9 | 0 | 0.4 -> 1.2 |
| noise seed 6 | PASS | 173.41 -> 184.16 | +10.75 | 52 / 9 | 6.16 -> 4.95 | 0 | 1.4 -> 1.4 |

Noise seeds: change +10.31 to +19.07, mean +13.77; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R3_N10S1 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.89 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 20.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3_N10S1 | 40 | 431 | 0.0928 | 56 | 32 | 31 | 412.73 | 16.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3_N10S1 | 47 | 439 | 0.1071 | 57 | 35 | 31 | 414.73 | 16.73 | 0 |
