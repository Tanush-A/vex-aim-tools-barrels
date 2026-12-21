# No-correction+occluder-edge against No-correction

No-correction (C2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 187.0 -> 188.0 | +1.00 | 1 / 0 | 3.47 -> 3.47 | 0 | 0.0 -> 0.0 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | No-correction | No-correction+occluder-edge |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.0 | 11.0 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 10.75 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 18.0 | 18.0 |

Reason: no count moved by more than a change that means nothing moves it.
