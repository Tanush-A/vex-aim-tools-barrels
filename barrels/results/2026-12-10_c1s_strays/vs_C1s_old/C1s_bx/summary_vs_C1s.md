# C1s_bx against C1s

C1s + stage 12 through the still camera, per box: a box stage 12 adds is kept only when a box of its color was proposed on it in each of the 2 frames before (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 184.81 -> 184.81 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 185.72 -> 184.47 | -1.25 | 0 / 2 | 6.28 -> 5.03 | 0 | 0.4 -> 0.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 183.36 -> 182.13 | -1.22 | 0 / 3 | 6.53 -> 5.53 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 186.56 -> 184.56 | -2.00 | 0 / 2 | 5.98 -> 4.98 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 185.69 -> 184.69 | -1.00 | 0 / 1 | 7.11 -> 6.36 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 184.17 -> 183.17 | -1.00 | 0 / 1 | 7.84 -> 7.59 | 0 | 2.6 -> 2.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 185.31 -> 184.19 | -1.11 | 0 / 2 | 9.41 -> 7.54 | 0 | 2.4 -> 1.4 |

Noise seeds: change -2.00 to -1.00, mean -1.26; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | C1s | C1s_bx |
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
