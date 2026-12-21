# M1b: Dave's two frames, looking only

Made by `experiments/2026-12-20_m1b_warm_color/dave.py` after every number was fixed. Nothing here chose a number, a rule or a version.

## robot_snap0.png

- Light: above row 50 reads 0.075, the whole picture 0.202; the reading is 0.075. Rule 1 starts at 0.1 and is fully on at 0.15; rule 2 is on from 0.15.
- Rule 1's blue limits here: hue from 103, saturation from 113 (fixed: 103, 113).
- Fixed colors: 22650 px orange, 0 px blue.
- rule 1, no guard: 0 px of new blue paint on the fixed colors' mask (0 before the guard).
- rule 1, with the size guard: 0 px of new blue paint on the fixed colors' mask (0 before the guard).
- rules 1 and 2, with the size guard: 0 px of new blue paint on the fixed colors' mask (0 before the guard).
- rule 2 alone, no guard: 0 px of new blue paint on the fixed colors' mask (0 before the guard).
- For looking only: the full lamp limits (hue from 80, saturation from 25), if the light had read as a lamp, would paint 156 px.

| version | boxes (color, box, the step that drew it) |
|---|---|
| Current | orange (211, 248, 439, 480) det1 |
| No-correction | orange (211, 248, 439, 480) det1 |
| No-correction+light-following-blue | orange (211, 248, 439, 480) det1 |
| No-correction+light-following-blue-no-size-guard | orange (211, 248, 439, 480) det1 |
| No-correction+light-following-blue-in-color-step | orange (211, 248, 439, 480) det1 |
| No-correction+light-following-blue+bluer-than-sides | orange (211, 248, 439, 480) det1 |
| With-correction | orange (211, 248, 438, 480) det1 |
| With-correction+light-following-blue | orange (211, 248, 438, 480) det1 |
| With-correction+light-following-blue-no-size-guard | orange (211, 248, 438, 480) det1 |
| With-correction+light-following-blue-in-color-step | orange (211, 248, 438, 480) det1 |
| With-correction+light-following-blue+bluer-than-sides | orange (211, 248, 438, 480) det1 |

## robot_snap2.png

- Light: above row 50 reads 0.212, the whole picture 0.441; the reading is 0.212. Rule 1 starts at 0.1 and is fully on at 0.15; rule 2 is on from 0.15.
- Rule 1's blue limits here: hue from 80, saturation from 25 (fixed: 103, 113).
- Fixed colors: 66808 px orange, 0 px blue.
- rule 1, no guard: 12733 px of new blue paint on the fixed colors' mask (12733 before the guard).
- rule 1, with the size guard: 44 px of new blue paint on the fixed colors' mask (12733 before the guard).
- rules 1 and 2, with the size guard: 44 px of new blue paint on the fixed colors' mask (12733 before the guard).
- rule 2 alone, no guard: 0 px of new blue paint on the fixed colors' mask (0 before the guard).
- For looking only: the full lamp limits (hue from 80, saturation from 25), if the light had read as a lamp, would paint 12733 px.

| version | boxes (color, box, the step that drew it) |
|---|---|
| Current | orange (30, 269, 205, 480) det1 |
| No-correction | orange (30, 269, 205, 480) det1 |
| No-correction+light-following-blue | orange (30, 269, 205, 480) det1 |
| No-correction+light-following-blue-no-size-guard | orange (30, 269, 205, 480) det1 |
| No-correction+light-following-blue-in-color-step | orange (30, 269, 205, 480) det1 |
| No-correction+light-following-blue+bluer-than-sides | orange (30, 269, 205, 480) det1 |
| With-correction | blue (0, 197, 200, 382) contrast |
| With-correction+light-following-blue | blue (0, 197, 200, 382) contrast |
| With-correction+light-following-blue-no-size-guard | blue (0, 197, 200, 382) contrast |
| With-correction+light-following-blue-in-color-step | blue (17, 202, 190, 360) det3; orange (33, 273, 202, 480) det1 |
| With-correction+light-following-blue+bluer-than-sides | blue (0, 197, 200, 382) contrast |

