# L-g use 1: is there a table rule that picks the safe frames of a place it has not seen? (Amendment 1)

From `danger.json` only. Gain of a frame = barrels found minus boxes off a barrel, of the 'on' side against the 'off' side.
`N_patch`: N10S1's patches against fixed colors. `C_patch`: the same patches on C1 against C1. `N_wide`: the wide
windows frame-wide against N10S1's patches. Held out = each place judged with the limit fitted on the other nine.
GO needs the held-out total at least 3 above 'always' and at least 3 above 'never' (0).

## N_patch

231 frames. Always on: gain +14 (barrels +14, boxes off a barrel +0). Never: 0.
Frames where 'on' adds a box off a barrel: 2; where it finds a barrel more: 12; where it loses one: 2.

| measure | limit fitted on all 10 places | its gain in-sample (frames safe) | held-out total: gain (barrels, boxes; frames safe) | against always | against never | the ten held-out limits | verdict |
|---|---|---|---|---|---|---|---|
| in_wide | at most 0.623 | +14 (223) | +14 (+14, +0; 224) | +0 | +14 | always safe; at most 0.623 | stop |
| S | always safe | +14 (224) | +12 (+12, +0; 223) | -2 | +12 | always safe; at most 157.000 | stop |
| V | at most 170.500 | +14 (199) | +6 (+7, +1; 146) | -8 | +6 | at most 118.500; at most 170.500 | stop |
| hue_gap | always safe | +14 (224) | +14 (+14, +0; 224) | +0 | +14 | always safe | stop |

**N_patch: best measure held out `in_wide` (+14; always +14, never 0): STOP.**

Per place, the best measure (held-out limit; frames safe / frames; gain with the switch; gain always on):

| place | held-out limit | safe / frames | gain with the switch (barrels, boxes) | gain always on (barrels, boxes) |
|---|---|---|---|---|
| abp_gray | at most 0.623 | 7 / 8 | +0 (+0, +0) | +0 (+0, +0) |
| abp_white | at most 0.623 | 17 / 17 | +0 (+0, +0) | +0 (+0, +0) |
| campus_study | at most 0.623 | 20 / 21 | +0 (+0, +0) | +0 (+0, +0) |
| home_bathtile | at most 0.623 | 28 / 28 | -1 (+0, +1) | -1 (+0, +1) |
| home_black | at most 0.623 | 10 / 10 | +5 (+5, +0) | +5 (+5, +0) |
| home_glass | at most 0.623 | 36 / 36 | +1 (+0, -1) | +1 (+0, -1) |
| home_ottoman | at most 0.623 | 28 / 28 | +1 (+2, +1) | +1 (+2, +1) |
| home_white | at most 0.623 | 16 / 16 | +0 (+0, +0) | +0 (+0, +0) |
| home_wooddesk | always safe | 55 / 60 | +8 (+7, -1) | +8 (+7, -1) |
| uc_palewood | at most 0.623 | 7 / 7 | +0 (+0, +0) | +0 (+0, +0) |

## C_patch

231 frames. Always on: gain +9 (barrels +7, boxes off a barrel -2). Never: 0.
Frames where 'on' adds a box off a barrel: 0; where it finds a barrel more: 11; where it loses one: 4.

| measure | limit fitted on all 10 places | its gain in-sample (frames safe) | held-out total: gain (barrels, boxes; frames safe) | against always | against never | the ten held-out limits | verdict |
|---|---|---|---|---|---|---|---|
| in_wide | at most 0.786 | +8 (202) | +1 (+0, -1; 165) | -8 | +1 | at most 0.000; at most 0.786; at most 0.798 | stop |
| S | at most 176.500 | +8 (196) | +1 (+0, -1; 161) | -8 | +1 | at most 12.500; at most 176.500 | stop |
| V | at most 184.500 | +8 (187) | +1 (+0, -1; 146) | -8 | +1 | at most 184.500; at most 185.000; at most 21.000 | stop |
| hue_gap | always safe | +8 (227) | +8 (+6, -2; 227) | -1 | +8 | always safe | stop |

**C_patch: best measure held out `hue_gap` (+8; always +9, never 0): STOP.**

Per place, the best measure (held-out limit; frames safe / frames; gain with the switch; gain always on):

| place | held-out limit | safe / frames | gain with the switch (barrels, boxes) | gain always on (barrels, boxes) |
|---|---|---|---|---|
| abp_gray | always safe | 7 / 8 | +0 (+0, +0) | +0 (+0, +0) |
| abp_white | always safe | 17 / 17 | +0 (+0, +0) | +0 (+0, +0) |
| campus_study | always safe | 20 / 21 | +0 (+0, +0) | +0 (+0, +0) |
| home_bathtile | always safe | 28 / 28 | +0 (+0, +0) | +0 (+0, +0) |
| home_black | always safe | 10 / 10 | +1 (+1, +0) | +1 (+1, +0) |
| home_glass | always safe | 36 / 36 | +1 (+0, -1) | +1 (+0, -1) |
| home_ottoman | always safe | 28 / 28 | -1 (-1, +0) | -1 (-1, +0) |
| home_white | always safe | 16 / 16 | +0 (+0, +0) | +0 (+0, +0) |
| home_wooddesk | always safe | 59 / 60 | +7 (+6, -1) | +8 (+7, -1) |
| uc_palewood | always safe | 6 / 7 | +0 (+0, +0) | +0 (+0, +0) |

## N_wide

231 frames. Always on: gain -54 (barrels +2, boxes off a barrel +56). Never: 0.
Frames where 'on' adds a box off a barrel: 38; where it finds a barrel more: 20; where it loses one: 20.

| measure | limit fitted on all 10 places | its gain in-sample (frames safe) | held-out total: gain (barrels, boxes; frames safe) | against always | against never | the ten held-out limits | verdict |
|---|---|---|---|---|---|---|---|
| in_wide | never safe | +0 (0) | +0 (+0, +0; 0) | +54 | +0 | never safe | stop |
| S | at most 3.500 | +1 (9) | -9 (-2, +7; 31) | +45 | -9 | at most 3.500; at most 40.500; never safe | stop |
| V | at most 32.500 | +5 (22) | +0 (+0, +0; 8) | +54 | +0 | at most 32.500; never safe | stop |
| hue_gap | never safe | +0 (0) | +0 (+0, +0; 0) | +54 | +0 | never safe | stop |

**N_wide: best measure held out `in_wide` (+0; always -54, never 0): STOP.**

Per place, the best measure (held-out limit; frames safe / frames; gain with the switch; gain always on):

| place | held-out limit | safe / frames | gain with the switch (barrels, boxes) | gain always on (barrels, boxes) |
|---|---|---|---|---|
| abp_gray | never safe | 0 / 8 | +0 (+0, +0) | -2 (+0, +2) |
| abp_white | never safe | 0 / 17 | +0 (+0, +0) | -4 (-2, +2) |
| campus_study | never safe | 0 / 21 | +0 (+0, +0) | -1 (+0, +1) |
| home_bathtile | never safe | 0 / 28 | +0 (+0, +0) | -19 (+1, +20) |
| home_black | never safe | 0 / 10 | +0 (+0, +0) | -1 (-1, +0) |
| home_glass | never safe | 0 / 36 | +0 (+0, +0) | -21 (-3, +18) |
| home_ottoman | never safe | 0 / 28 | +0 (+0, +0) | +4 (+8, +4) |
| home_white | never safe | 0 / 16 | +0 (+0, +0) | -7 (-3, +4) |
| home_wooddesk | never safe | 0 / 60 | +0 (+0, +0) | -3 (+2, +5) |
| uc_palewood | never safe | 0 / 7 | +0 (+0, +0) | +0 (+0, +0) |
