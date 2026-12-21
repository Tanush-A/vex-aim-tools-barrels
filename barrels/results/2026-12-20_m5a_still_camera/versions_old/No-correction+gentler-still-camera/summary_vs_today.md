# No-correction+gentler-still-camera against today

No-correction with a gentler still camera: a pixel is painted when two of the three copies paint it, each read on its own, and the memory keeps a pixel only where it touches such paint (M5a, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 187.0 | +18.92 | 49 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 172.79 -> 188.25 | +15.46 | 43 / 3 | 4.24 -> 4.64 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 171.8 -> 183.92 | +12.12 | 43 / 4 | 6.01 -> 5.73 | 0 | 0.4 -> 0.6 |
| noise seed 3 | PASS | 172.43 -> 186.25 | +13.82 | 43 / 3 | 4.19 -> 5.49 | 0 | 0.4 -> 0.8 |
| noise seed 4 | PASS | 172.27 -> 188.11 | +15.84 | 45 / 2 | 5.44 -> 6.72 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 189.47 | +21.23 | 53 / 1 | 4.98 -> 7.28 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 191.36 | +17.95 | 47 / 1 | 6.16 -> 6.73 | 0 | 1.4 -> 1.4 |

Noise seeds: change +12.12 to +21.23, mean +16.07; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | No-correction+gentler-still-camera |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.0 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 18.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| No-correction+gentler-still-camera | 400 | 23 | 423 | 0.0544 | 45 | 432 | 23 | 9 | 429 | 23 | 429 | 412.6364 | 19.0909 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| No-correction+gentler-still-camera | 400 | 23 | 423 | 0.0544 | 45 | 432 | 23 | 9 | 429 | 23 | 429 | 412.6364 | 19.0909 | 0 |
