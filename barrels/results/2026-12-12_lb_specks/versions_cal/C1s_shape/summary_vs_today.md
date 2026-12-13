# C1s_shape against today

C1s + stage 12 paints only clumps that fit one barrel: a clump wider than 1.2 x or taller than 1.15 x the largest barrel that can hold it (lid at the clump's top row) loses its paint (L-b, 2026-12-12)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 184.81 | +16.73 | 41 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 188.94 | +22.07 | 48 / 7 | 7.19 -> 9.22 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 185.61 | +14.91 | 44 / 9 | 5.82 -> 9.03 | 0 | 0.2 -> 2.4 |
| noise seed 3 | PASS | 169.9 -> 185.63 | +15.73 | 45 / 11 | 7.48 -> 9.89 | 0 | 1.2 -> 3.4 |
| noise seed 4 | FAIL | 164.71 -> 183.69 | +18.99 | 52 / 8 | 8.54 -> 9.28 | 0 | 0.45 -> 1.0 |
| noise seed 5 | PASS | 168.71 -> 186.24 | +17.53 | 43 / 8 | 7.94 -> 10.03 | 0 | 2.2 -> 2.4 |
| noise seed 6 | PASS | 168.84 -> 189.58 | +20.74 | 53 / 7 | 6.81 -> 10.89 | 0 | 0.4 -> 2.4 |

Noise seeds: change +14.91 to +22.07, mean +18.33; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | C1s_shape |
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

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1s_shape | 368 | 54 | 422 | 0.128 | 74 | 432 | 42 | 21 | 429 | 37 | 425 | 400.8182 | 24.5455 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1s_shape | 368 | 54 | 422 | 0.128 | 74 | 432 | 42 | 21 | 429 | 37 | 425 | 400.8182 | 24.5455 | 0 |
