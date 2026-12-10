# R1AP_b0 against R1A

R1 + add-only pass 1: corrected picture (K), no patches; + add-only pass 2: the color patches on the original picture

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 183.39 -> 186.64 | +3.25 | 4 / 0 | 5.09 -> 5.09 | 0 | 0.2 -> 0.2 |
| noise seed 1 | NO CLEAR DIFFERENCE | 184.94 -> 189.94 | +5.00 | 5 / 0 | 6.49 -> 6.81 | 0 | 0.85 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 180.25 -> 182.25 | +2.00 | 2 / 0 | 11.74 -> 11.74 | 0 | 2.6 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 186.11 -> 187.11 | +1.00 | 1 / 0 | 7.72 -> 7.72 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 183.69 -> 189.69 | +6.00 | 6 / 0 | 10.11 -> 10.31 | 0 | 2.8 -> 2.8 |
| noise seed 5 | NO CLEAR DIFFERENCE | 180.72 -> 183.72 | +3.00 | 3 / 0 | 7.23 -> 7.23 | 0 | 1.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 184.19 -> 187.19 | +3.00 | 3 / 0 | 9.97 -> 9.97 | 0 | 3.6 -> 3.6 |

Noise seeds: change +1.00 to +6.00, mean +3.33; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1A | R1AP_b0 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.89 | 10.89 |
| home_bathtile | 14.5 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.0 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 16.0 | 19.0 |

Reason: no count moved by more than a change that means nothing moves it.
