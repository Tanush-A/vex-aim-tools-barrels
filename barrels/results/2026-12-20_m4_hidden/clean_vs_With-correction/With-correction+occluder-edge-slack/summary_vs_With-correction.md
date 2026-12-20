# With-correction+occluder-edge-slack against With-correction

With-correction (N2) + the same with the allowance of 0.1 px per row for a box edge that curves a little (arm slack of 2026-11-27; that number was chosen with occlx_03 in the fit: reported, in-sample) (M4, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 192.61 -> 194.86 | +2.25 | 3 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | With-correction | With-correction+occluder-edge-slack |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 12.11 | 12.11 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 11.25 | 11.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 29.0 |
| home_black | 22.0 | 22.0 |

Reason: no count moved by more than a change that means nothing moves it.
