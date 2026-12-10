# todayAP_c against todayA

today with the color patches in the BASE pass (not add-only) + add-only pass: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 173.33 -> 174.27 | +0.94 | 11 / 5 | 3.69 -> 3.72 | 0 | 0.2 -> 0.45 |
| noise seed 1 | FAIL | 176.16 -> 174.65 | -1.51 | 8 / 6 | 5.09 -> 5.21 | 0 | 0.85 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 174.52 -> 174.99 | +0.47 | 7 / 4 | 9.77 -> 9.54 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 176.88 -> 176.6 | -0.28 | 9 / 6 | 5.59 -> 5.68 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 175.97 -> 174.55 | -1.42 | 8 / 6 | 8.79 -> 8.68 | 0 | 2.6 -> 2.6 |
| noise seed 5 | FAIL | 172.96 -> 170.96 | -2.00 | 4 / 6 | 6.23 -> 6.12 | 0 | 1.4 -> 1.4 |
| noise seed 6 | FAIL | 177.86 -> 176.27 | -1.59 | 8 / 8 | 8.51 -> 8.84 | 0 | 2.6 -> 2.6 |

Noise seeds: change -2.00 to +0.47, mean -1.05; verdicts ['FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL', 'FAIL', 'FAIL'].

| place | todayA | todayAP_c |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.78 | 10.22 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.5 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 8.0 | 8.0 |

Reason: no count moved by more than a change that means nothing moves it.
