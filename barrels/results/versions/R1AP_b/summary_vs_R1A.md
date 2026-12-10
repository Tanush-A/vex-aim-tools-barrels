# R1AP_b against R1A

R1 + add-only pass 1: the color patches on the original picture; + add-only pass 2: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 183.39 -> 188.33 | +4.94 | 12 / 2 | 5.09 -> 5.23 | 0 | 0.2 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 184.94 -> 190.17 | +5.22 | 8 / 1 | 6.49 -> 6.61 | 0 | 0.85 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.25 -> 182.47 | +2.22 | 4 / 0 | 11.74 -> 11.63 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 186.11 -> 187.03 | +0.92 | 2 / 3 | 7.72 -> 7.52 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 183.69 -> 188.92 | +5.22 | 8 / 1 | 10.11 -> 10.31 | 0 | 2.8 -> 2.8 |
| noise seed 5 | NO CLEAR DIFFERENCE | 180.72 -> 182.83 | +2.11 | 4 / 1 | 7.23 -> 7.09 | 0 | 1.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.19 -> 188.67 | +4.47 | 7 / 0 | 9.97 -> 10.17 | 0 | 3.6 -> 3.6 |

Noise seeds: change +0.92 to +5.22, mean +3.36; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1A | R1AP_b |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.89 | 11.33 |
| home_bathtile | 14.5 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.0 | 9.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 16.0 | 20.0 |

Reason: no count moved by more than a change that means nothing moves it.
