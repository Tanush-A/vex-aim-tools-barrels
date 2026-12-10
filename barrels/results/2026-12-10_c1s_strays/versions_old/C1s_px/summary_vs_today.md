# C1s_px against today

C1s + stage 12 through the still camera, per pixel: stage 12's paint counts only where it painted the same color in each of the last 3 frames (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.81 | +16.73 | 41 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 184.72 | +11.93 | 31 / 3 | 4.24 -> 5.33 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 180.88 | +9.08 | 34 / 6 | 6.01 -> 5.78 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.43 -> 183.56 | +11.12 | 32 / 2 | 4.19 -> 5.84 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 183.19 | +10.92 | 34 / 5 | 5.44 -> 6.61 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 183.06 | +14.82 | 39 / 1 | 4.98 -> 7.59 | 0 | 0.4 -> 2.6 |
| noise seed 6 | PASS | 173.41 -> 182.83 | +9.42 | 31 / 5 | 6.16 -> 7.79 | 0 | 1.4 -> 1.4 |

Noise seeds: change +9.08 to +14.82, mean +11.21; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | C1s_px |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.56 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (shown on/off).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_px | 384 | 33 | 417 | 0.0791 | 55 | 427 | 22 | 23 | 426 | 27 | 425 | 404.3636 | 22.0 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| C1s_px | 384 | 33 | 417 | 0.0791 | 55 | 427 | 22 | 23 | 426 | 27 | 425 | 404.3636 | 22.0 | 0 |
