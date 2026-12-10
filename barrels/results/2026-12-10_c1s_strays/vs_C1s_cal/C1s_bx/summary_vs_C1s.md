# C1s_bx against C1s

C1s + stage 12 through the still camera, per box: a box stage 12 adds is kept only when a box of its color was proposed on it in each of the 2 frames before (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 184.81 -> 184.81 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | FAIL | 188.94 -> 185.94 | -3.00 | 0 / 3 | 9.58 -> 7.41 | 0 | 1.4 -> 1.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 185.61 -> 184.49 | -1.11 | 1 / 3 | 11.51 -> 9.28 | 0 | 3.4 -> 3.4 |
| noise seed 3 | FAIL | 185.63 -> 181.63 | -4.00 | 0 / 4 | 12.51 -> 7.53 | 0 | 5.4 -> 2.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 183.69 -> 183.19 | -0.50 | 0 / 2 | 11.39 -> 10.28 | 0 | 2.0 -> 2.0 |
| noise seed 5 | FAIL | 186.24 -> 184.24 | -2.00 | 0 / 2 | 10.89 -> 9.53 | 0 | 2.4 -> 2.4 |
| noise seed 6 | FAIL | 189.33 -> 187.33 | -2.00 | 0 / 2 | 12.76 -> 10.89 | 0 | 3.4 -> 2.4 |

Noise seeds: change -4.00 to -0.50, mean -2.10; verdicts ['FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'FAIL'].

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
