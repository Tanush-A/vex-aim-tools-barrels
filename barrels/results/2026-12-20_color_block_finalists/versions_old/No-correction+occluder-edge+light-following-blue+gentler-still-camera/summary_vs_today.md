# No-correction+occluder-edge+light-following-blue+gentler-still-camera against today

the No-correction finalist of the color block with the gentler still camera (M5a): a pixel is painted when two of the three copies paint it, and the memory keeps a pixel only where it touches such paint (2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 188.44 | +20.37 | 54 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 189.69 | +16.90 | 48 / 3 | 4.24 -> 4.64 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 185.36 | +13.56 | 48 / 4 | 6.01 -> 5.73 | 0 | 0.4 -> 0.6 |
| noise seed 3 | PASS | 172.43 -> 187.69 | +15.26 | 48 / 3 | 4.19 -> 5.99 | 0 | 0.4 -> 0.8 |
| noise seed 4 | PASS | 172.27 -> 189.56 | +17.28 | 50 / 2 | 5.44 -> 6.72 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 190.92 | +22.68 | 58 / 1 | 4.98 -> 7.28 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 192.81 | +19.39 | 52 / 1 | 6.16 -> 6.73 | 0 | 1.4 -> 1.4 |

Noise seeds: change +13.56 to +22.68, mean +17.51; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | No-correction+occluder-edge+light-following-blue+gentler-still-camera |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.44 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 5.0 | 18.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| No-correction+occluder-edge+light-following-blue+gentler-still-camera | 405 | 23 | 428 | 0.0537 | 45 | 437 | 25 | 9 | 434 | 23 | 434 | 417.6364 | 19.7273 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| No-correction+occluder-edge+light-following-blue+gentler-still-camera | 405 | 23 | 428 | 0.0537 | 45 | 437 | 25 | 9 | 434 | 23 | 434 | 417.6364 | 19.7273 | 0 |
