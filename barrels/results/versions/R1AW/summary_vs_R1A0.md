# R1AW against R1A0

R1 + add-only correction, mode W (the added pass reads the corrected picture everywhere)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 180.5 -> 184.86 | +4.36 | 19 / 2 | 6.32 -> 7.2 | 0 | 0.6 -> 1.2 |
| noise seed 1 | PASS | 179.11 -> 185.44 | +6.33 | 23 / 0 | 6.14 -> 8.72 | 0 | 0.4 -> 1.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.78 -> 182.0 | +4.22 | 21 / 1 | 8.18 -> 12.88 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 187.39 | +4.36 | 28 / 0 | 10.58 -> 9.74 | 0 | 1.6 -> 1.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 181.0 -> 185.19 | +4.19 | 23 / 2 | 7.32 -> 11.33 | 0 | 0.6 -> 2.8 |
| noise seed 5 | NO CLEAR DIFFERENCE | 177.31 -> 182.22 | +4.92 | 25 / 0 | 8.49 -> 8.37 | 0 | 2.6 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 181.25 -> 185.69 | +4.44 | 22 / 0 | 9.77 -> 11.19 | 0 | 2.6 -> 3.6 |

Noise seeds: change +4.19 to +6.33, mean +4.74; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1A0 | R1AW |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.0 | 11.11 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 14.0 | 16.0 |

Reason: no count moved by more than a change that means nothing moves it.
