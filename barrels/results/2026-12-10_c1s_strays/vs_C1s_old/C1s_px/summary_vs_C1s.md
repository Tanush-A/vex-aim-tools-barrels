# C1s_px against C1s

C1s + stage 12 through the still camera, per pixel: stage 12's paint counts only where it painted the same color in each of the last 3 frames (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 184.81 -> 184.81 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 185.72 -> 184.72 | -1.00 | 0 / 1 | 6.28 -> 5.33 | 0 | 0.4 -> 0.4 |
| noise seed 2 | FAIL | 183.36 -> 180.88 | -2.47 | 0 / 5 | 6.53 -> 5.78 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 186.56 -> 183.56 | -3.00 | 0 / 3 | 5.98 -> 5.84 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 185.69 -> 183.19 | -2.50 | 0 / 4 | 7.11 -> 6.61 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.17 -> 183.06 | -1.11 | 0 / 2 | 7.84 -> 7.59 | 0 | 2.6 -> 2.6 |
| noise seed 6 | FAIL | 185.31 -> 182.83 | -2.47 | 0 / 5 | 9.41 -> 7.79 | 0 | 2.4 -> 1.4 |

Noise seeds: change -3.00 to -1.00, mean -2.09; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'FAIL', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL'].

| place | C1s | C1s_px |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.56 | 10.56 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 10.0 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 17.0 | 17.0 |

Reason: no count moved by more than a change that means nothing moves it.
