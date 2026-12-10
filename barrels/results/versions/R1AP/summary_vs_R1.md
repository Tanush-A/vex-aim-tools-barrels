# R1AP against R1

R1 + add-only correction (mode K) + add-only color patches (C10) on the original picture: R1's boxes kept, each pass only adds; the safest patch form of R5 (= R1AP_b0)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 186.64 | +8.97 | 21 / 0 | 3.72 -> 5.09 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 178.89 -> 189.94 | +11.06 | 25 / 0 | 4.94 -> 6.81 | 0 | 0.2 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 182.25 | +4.69 | 17 / 0 | 7.37 -> 11.74 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 187.11 | +4.08 | 25 / 0 | 5.14 -> 7.72 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 179.53 -> 189.69 | +10.17 | 25 / 0 | 6.76 -> 10.31 | 0 | 0.6 -> 2.8 |
| noise seed 5 | PASS | 173.31 -> 183.72 | +10.42 | 26 / 0 | 5.23 -> 7.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 180.03 -> 187.19 | +7.17 | 22 / 0 | 7.82 -> 9.97 | 0 | 2.4 -> 3.6 |

Noise seeds: change +4.08 to +11.06, mean +7.93; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'PASS'].

| place | R1 | R1AP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.89 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 19.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
