# C1s_px against C1s

C1s + stage 12 through the still camera, per pixel: stage 12's paint counts only where it painted the same color in each of the last 3 frames (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 184.81 -> 184.81 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | FAIL | 188.94 -> 185.69 | -3.25 | 1 / 5 | 9.58 -> 8.52 | 0 | 1.4 -> 1.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 185.61 -> 183.49 | -2.11 | 1 / 4 | 11.51 -> 9.64 | 0 | 3.4 -> 3.4 |
| noise seed 3 | FAIL | 185.63 -> 181.52 | -4.11 | 0 / 5 | 12.51 -> 7.39 | 0 | 5.4 -> 2.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 183.69 -> 182.58 | -1.11 | 0 / 2 | 11.39 -> 10.28 | 0 | 2.0 -> 2.0 |
| noise seed 5 | FAIL | 186.24 -> 182.99 | -3.25 | 0 / 4 | 10.89 -> 10.62 | 0 | 2.4 -> 2.4 |
| noise seed 6 | FAIL | 189.33 -> 185.83 | -3.50 | 0 / 5 | 12.76 -> 11.57 | 0 | 3.4 -> 2.6 |

Noise seeds: change -4.11 to -1.11, mean -2.89; verdicts ['FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'FAIL'].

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
