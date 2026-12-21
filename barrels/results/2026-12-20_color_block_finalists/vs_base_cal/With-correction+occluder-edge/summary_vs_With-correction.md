# With-correction+occluder-edge against With-correction

With-correction (N2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 192.61 -> 193.86 | +1.25 | 2 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 192.83 -> 193.83 | +1.00 | 1 / 0 | 10.33 -> 10.44 | 0 | 3.65 -> 3.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 191.44 -> 192.44 | +1.00 | 1 / 0 | 7.94 -> 8.06 | 0 | 2.85 -> 2.85 |
| noise seed 3 | NO CLEAR DIFFERENCE | 191.44 -> 192.44 | +1.00 | 1 / 0 | 7.76 -> 7.87 | 0 | 3.65 -> 3.65 |
| noise seed 4 | NO CLEAR DIFFERENCE | 193.63 -> 193.63 | +0.00 | 1 / 1 | 9.89 -> 10.23 | 0 | 5.51 -> 5.51 |
| noise seed 5 | NO CLEAR DIFFERENCE | 196.19 -> 197.19 | +1.00 | 1 / 0 | 9.96 -> 10.07 | 0 | 4.4 -> 4.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 193.61 -> 194.61 | +1.00 | 1 / 0 | 11.29 -> 11.29 | 0 | 2.85 -> 2.85 |

Noise seeds: change +0.00 to +1.00, mean +0.83; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | With-correction | With-correction+occluder-edge |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 12.11 | 12.11 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 11.25 | 11.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 22.0 | 22.0 |

Reason: no count moved by more than a change that means nothing moves it.
