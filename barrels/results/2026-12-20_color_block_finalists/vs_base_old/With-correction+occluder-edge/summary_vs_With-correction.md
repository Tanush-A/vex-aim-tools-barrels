# With-correction+occluder-edge against With-correction

With-correction (N2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 192.61 -> 193.86 | +1.25 | 2 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 188.72 -> 189.72 | +1.00 | 1 / 0 | 5.08 -> 5.08 | 0 | 0.6 -> 0.6 |
| noise seed 2 | NO CLEAR DIFFERENCE | 189.94 -> 190.94 | +1.00 | 1 / 0 | 5.36 -> 5.47 | 0 | 0.8 -> 0.8 |
| noise seed 3 | NO CLEAR DIFFERENCE | 191.0 -> 192.0 | +1.00 | 1 / 0 | 6.23 -> 6.34 | 0 | 1.85 -> 1.85 |
| noise seed 4 | NO CLEAR DIFFERENCE | 192.06 -> 193.06 | +1.00 | 1 / 0 | 5.27 -> 5.49 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 189.28 -> 190.28 | +1.00 | 1 / 0 | 4.38 -> 4.58 | 0 | 0.6 -> 0.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 191.64 -> 192.64 | +1.00 | 1 / 0 | 4.51 -> 4.51 | 0 | 0.2 -> 0.2 |

Noise seeds: change +1.00 to +1.00, mean +1.00; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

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
