# R1A0 against R1

CONTROL: R1 + add-only pass of R1 itself on the same picture shot again with camera-like noise. No correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 180.5 | +2.83 | 7 / 0 | 3.72 -> 6.32 | 0 | 0.0 -> 0.6 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 179.11 | +0.22 | 2 / 0 | 4.94 -> 6.14 | 0 | 0.2 -> 0.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 177.78 | +0.22 | 2 / 0 | 7.37 -> 8.18 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 183.03 | +0.00 | 0 / 0 | 5.14 -> 10.58 | 0 | 0.4 -> 1.6 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 181.0 | +1.47 | 4 / 0 | 6.76 -> 7.32 | 0 | 0.6 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 177.31 | +4.00 | 4 / 0 | 5.23 -> 8.49 | 0 | 0.4 -> 2.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 181.25 | +1.22 | 3 / 0 | 7.82 -> 9.77 | 0 | 2.4 -> 2.6 |

Noise seeds: change +0.00 to +4.00, mean +1.19; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1A0 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.0 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 14.0 |

Reason: no count moved by more than a change that means nothing moves it.
