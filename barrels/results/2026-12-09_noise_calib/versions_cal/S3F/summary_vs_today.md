# S3F against today

image correction for the color step + frame-edge rule + stage 12 + edge blend (2026-12-03)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 182.89 | +14.81 | 47 / 10 | 3.02 -> 2.53 | 0 | 0.0 -> 0.2 |
| noise seed 1 | FAIL | 166.87 -> 180.97 | +14.10 | 51 / 17 | 7.19 -> 6.32 | 0 | 1.4 -> 2.6 |
| noise seed 2 | PASS | 170.7 -> 181.94 | +11.24 | 48 / 9 | 5.82 -> 4.91 | 0 | 0.2 -> 0.2 |
| noise seed 3 | PASS | 169.9 -> 184.61 | +14.71 | 45 / 5 | 7.48 -> 6.94 | 0 | 1.2 -> 2.2 |
| noise seed 4 | PASS | 164.71 -> 181.17 | +16.46 | 57 / 5 | 8.54 -> 6.29 | 0 | 0.45 -> 1.65 |
| noise seed 5 | PASS | 168.71 -> 182.72 | +14.01 | 51 / 11 | 7.94 -> 7.71 | 0 | 2.2 -> 3.25 |
| noise seed 6 | PASS | 168.84 -> 181.42 | +12.58 | 53 / 9 | 6.81 -> 7.95 | 0 | 0.4 -> 1.0 |

Noise seeds: change +11.24 to +16.46, mean +13.85; verdicts ['FAIL', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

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

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| S3F | 333 | 107 | 440 | 0.2432 | 193 | 443 | 76 | 28 | 427 | 60 | 423 | 402.0909 | 21.9091 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| S3F | 333 | 120 | 453 | 0.2649 | 201 | 453 | 80 | 29 | 429 | 61 | 424 | 404.3636 | 22.8182 | 0 |
