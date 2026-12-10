# S3F against today

image correction for the color step + frame-edge rule + stage 12 + edge blend (2026-12-03)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 182.89 | +14.81 | 47 / 10 | 3.02 -> 2.53 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 172.79 -> 187.03 | +14.23 | 47 / 5 | 4.24 -> 4.25 | 0 | 0.2 -> 0.85 |
| noise seed 2 | PASS | 171.8 -> 179.97 | +8.17 | 41 / 9 | 6.01 -> 7.52 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 183.61 | +11.18 | 52 / 11 | 4.19 -> 3.93 | 0 | 0.4 -> 0.2 |
| noise seed 4 | PASS | 172.27 -> 184.56 | +12.28 | 46 / 9 | 5.44 -> 5.16 | 0 | 0.4 -> 2.6 |
| noise seed 5 | PASS | 168.24 -> 182.42 | +14.18 | 50 / 6 | 4.98 -> 6.48 | 0 | 0.4 -> 1.2 |
| noise seed 6 | PASS | 173.41 -> 182.39 | +8.98 | 44 / 6 | 6.16 -> 4.0 | 0 | 1.4 -> 1.6 |

Noise seeds: change +8.17 to +14.23, mean +11.50; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | S3F |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.89 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: GLASS, BATHROOM, boxes on empty frames with clutter; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| S3F | 63 | 425 | 0.1482 | 117 | 20 | 86 | 404.36 | 17.55 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| S3F | 71 | 434 | 0.1636 | 118 | 23 | 86 | 406.55 | 17.55 | 0 |
