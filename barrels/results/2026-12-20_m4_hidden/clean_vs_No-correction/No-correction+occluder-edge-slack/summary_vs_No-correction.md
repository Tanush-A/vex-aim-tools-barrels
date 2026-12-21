# No-correction+occluder-edge-slack against No-correction

No-correction (C2) + the same with the allowance of 0.1 px per row for a box edge that curves a little (arm slack of 2026-11-27; that number was chosen with occlx_03 in the fit: reported, in-sample) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 187.0 -> 189.0 | +2.00 | 2 / 0 | 3.47 -> 3.47 | 0 | 0.0 -> 0.0 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | No-correction | No-correction+occluder-edge-slack |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.0 | 11.0 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 10.75 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 29.0 |
| home_black | 18.0 | 18.0 |

Reason: no count moved by more than a change that means nothing moves it.
