# M1a on Dave's two frames (looking only; nothing is chosen from these)

The wider window: orange hue to 20, blue hue from 95, blue S from 35. Far = at least 4 hue steps from every table color.

## What the reader says and what the per-pixel rule would paint

| frame | picture | reader | table hue / S / V | table cells | class | added by the window | far from the table | of the far ones: rows 50-75 / 76-383 / 384-479 |
|---|---|---|---|---|---|---|---|---|
| robot_snap0.png | original | ok, 1 close-up(s) masked | 0 / 0 / 41 | 26 | orange | 12149 | 12149 | 47 / 11977 / 125 |
| robot_snap0.png | original | ok, 1 close-up(s) masked | 0 / 0 / 41 | 26 | blue | 86 | 86 | 0 / 46 / 40 |
| robot_snap0.png | corrected | ok, 1 close-up(s) masked | 108 / 53 / 46 | 38 | orange | 9192 | 9192 | 2 / 8888 / 302 |
| robot_snap0.png | corrected | ok, 1 close-up(s) masked | 108 / 53 / 46 | 38 | blue | 40902 | 525 | 14 / 237 / 274 |
| robot_snap2.png | original | ok, 1 close-up(s) masked | 13 / 34 / 49 | 62 | orange | 12841 | 12841 | 870 / 11968 / 3 |
| robot_snap2.png | original | ok, 1 close-up(s) masked | 13 / 34 / 49 | 62 | blue | 10645 | 10645 | 0 / 10645 / 0 |
| robot_snap2.png | corrected | ok, 1 close-up(s) masked | 104 / 48 / 51 | 78 | orange | 17976 | 17976 | 89 / 17887 / 0 |
| robot_snap2.png | corrected | ok, 1 close-up(s) masked | 104 / 48 / 51 | 78 | blue | 90307 | 10715 | 0 / 10608 / 107 |

## The boxes of each version

| frame | version | boxes (color, box, the step that drew it) |
|---|---|---|
| robot_snap0.png | `Current` | orange (211, 248, 439, 480) det1 |
| robot_snap0.png | `No-correction` | orange (211, 248, 439, 480) det1 |
| robot_snap0.png | `No-correction+table-far-colors-in-patches` | orange (209, 225, 440, 480) contrast |
| robot_snap0.png | `No-correction+wider-colors-in-patches` | orange (209, 225, 440, 480) contrast |
| robot_snap0.png | `No-correction+table-far-colors` | orange (209, 225, 440, 480) contrast |
| robot_snap0.png | `With-correction` | orange (211, 248, 438, 480) det1 |
| robot_snap0.png | `With-correction+table-far-colors-in-patches` | orange (211, 248, 438, 480) det1 |
| robot_snap0.png | `With-correction+wider-colors-in-patches` | orange (211, 248, 438, 480) det1 |
| robot_snap0.png | `With-correction+table-far-colors` | orange (211, 248, 438, 480) det1 |
| robot_snap2.png | `Current` | orange (30, 269, 205, 480) det1 |
| robot_snap2.png | `No-correction` | orange (30, 269, 205, 480) det1 |
| robot_snap2.png | `No-correction+table-far-colors-in-patches` | blue (17, 203, 186, 359) det3; orange (30, 269, 205, 480) det1 |
| robot_snap2.png | `No-correction+wider-colors-in-patches` | blue (17, 203, 186, 359) det3; orange (30, 269, 205, 480) det1 |
| robot_snap2.png | `No-correction+table-far-colors` | blue (17, 203, 186, 359) det3; orange (30, 269, 205, 480) det1 |
| robot_snap2.png | `With-correction` | blue (0, 197, 200, 382) contrast |
| robot_snap2.png | `With-correction+table-far-colors-in-patches` | blue (16, 198, 202, 374) det2 |
| robot_snap2.png | `With-correction+wider-colors-in-patches` | blue (0, 197, 200, 382) contrast |
| robot_snap2.png | `With-correction+table-far-colors` | blue (16, 201, 198, 378) det2 |
