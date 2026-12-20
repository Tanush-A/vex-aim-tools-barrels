# Judge: No-correction+table-far-colors against No-correction: FAIL

```
JUDGE: No-correction+table-far-colors against No-correction

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 4c8f1a45, 2026-12-20; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                   NO-CORRECTION                    |           NO-CORRECTION+TABLE-FAR-COLORS
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  25.0  25  0.0 (0)    4.0 (4)     4   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  34.0  34  1.0 (1)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  11.0  99  0.7 (6)   9.3 (84)     5   0    1     0 |  10.1  91 1.6 (14)   9.3 (84)     7   1    3     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    2     0 |  14.0  56  0.2 (1)    0.8 (3)     2   0    6     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0 |  14.8  74  0.2 (1)    0.0 (0)     2   0    8     4
home_ottoman             4     28   60   15 |  10.8  43  0.2 (1)   4.0 (16)     0   0    1     0 |  10.8  43  1.0 (4)   3.2 (13)     0   1    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  12.0  12  0.0 (0)    3.0 (3)     1   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  26.0  26  1.0 (1)    5.0 (5)     0   0    2     2
home_black               1     10   26   26 |  18.0  18  1.0 (1)    7.0 (7)     0   0    0     0 |  21.0  21  3.0 (3)    2.0 (2)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 187.0 410 3.9 (10) 28.1 (117)     5   1    9     0 | 182.7 397 9.0 (26) 27.3 (114)    16   2   20     6
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                  NO-CORRECTION                   |          NO-CORRECTION+TABLE-FAR-COLORS
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  25.0  25 0.0 (0)   4.0 (4)     4   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  34.0  34 1.0 (1)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  19.0  19 0.0 (0)   2.0 (2)     0   0    0     0 |  17.0  17 2.0 (2)   2.0 (2)     1   0    1     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     1   0    1     0
lampcool6_ottoman         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  16.0  16 2.0 (2)   3.0 (3)     2   0    0     0 |  17.0  17 1.0 (1)   3.0 (3)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    3     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     1   0    2     2
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   2.0   2 1.0 (1) 12.0 (12)     0   0    0     0
lampmid3_wood             1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    0     0 |  13.0  13 4.0 (4)   4.0 (4)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampmid6_ottoman          1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   1    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  15.0  15 3.0 (3)   3.0 (3)     2   1    2     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  15.0  15 2.0 (2)   4.0 (4)     0   0    0     0 |  14.0  14 3.0 (3)   4.0 (4)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     2   0    2     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampwarm6_ottoman         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  12.0  12 2.0 (2)   1.0 (1)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     3   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     1   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  26.0  26 1.0 (1)   5.0 (5)     0   0    2     2
window_black              1     10   26   26 |  18.0  18 1.0 (1)   7.0 (7)     0   0    0     0 |  21.0  21 3.0 (3)   2.0 (2)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 9 gained, 22 lost, 5 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> found
  + 4A8B_window_black_cluster_01 #1 blue at [206, 122, 263, 182]: missed -> found
  + 4A8B_window_black_cluster_01 #2 orange at [256, 119, 305, 173]: missed -> found
  + 4A8B_window_black_clutter_02 #4 orange at [530, 144, 640, 247]: off -> found
  + 4A8B_window_black_occl_02 #1 blue at [269, 156, 378, 273]: missed -> found
  + 4A8B_window_black_occl_03 #2 orange at [283, 121, 338, 178]: missed -> found
  - 4A8B_window_light_cluster_01 #1 orange at [313, 115, 356, 164]: found -> missed
  - 4A8B_window_light_occl_01 #2 blue at [386, 115, 430, 161]: found -> missed
  - 4A8B_window_light_occl_02 #2 orange at [395, 114, 441, 158]: found -> missed
  - 4A8B_campus_light_occl_02 #1 blue at [275, 123, 328, 180]: found -> off
  - 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> off
  - 4A8B_lampcool3_wood_occl_04 #1 orange at [181, 128, 238, 186]: found -> off
  - 4A8B_lampmid3_glass_edge_01 #1 blue at [0, 145, 40, 237]: found -> off
  - 4A8B_lampmid3_wood_clutter_01 #1 orange at [35, 154, 144, 259]: found -> off
  - 4A8B_lampmid3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> off
  - 4A8B_lampmid3_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> off
  - 4A8B_lampmid3_wood_touch_02 #1 orange at [170, 129, 232, 196]: found -> off
  - 4A8B_lampmid6_bathtile_clutter_01 #4 orange at [495, 128, 565, 191]: found -> off
  - 4A8B_lampmid6_wood_clutter_01 #1 orange at [35, 154, 144, 259]: found -> off
  - 4A8B_lampmid6_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> off
  - 4A8B_lampwarm3_wood_close_01 #1 blue at [109, 239, 358, 480]: found -> missed
  - 4A8B_lampwarm6_ottoman_core_01 #1 blue at [79, 133, 155, 209]: found -> off
  - 4A8B_lampwarm6_ottoman_edge_01 #1 blue at [0, 141, 43, 229]: found -> off
  - 4A8B_lampwarm6_wood_occl_02 #1 orange at [175, 117, 218, 162]: found -> off
  - 4A8B_overheaddim_palewood_clutter_01 #1 blue at [136, 118, 187, 169]: found -> missed
  - 4A8B_window_abpwhite_occlx_09 #1 blue at [106, 114, 152, 164]: found -> missed
  - 4A8B_window_black_close_02 #1 orange at [0, 132, 51, 207]: found -> missed
  - 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: found -> off
  ~ 4A8B_lampcool6_wood_occl_04 #1 orange at [182, 130, 241, 186]: off -> missed
  ~ 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: missed -> off
  ~ 4A8B_lampwarm3_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> off
  ~ 4A8B_window_black_occl_02 #2 orange at [271, 122, 327, 178]: missed -> off
  ~ 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 31 frame(s)
  4A8B_window_light_cluster_01: wrong color 0 -> 2; now [('blue', (311, 105, 348, 144)), ('blue', (362, 103, 392, 137))]
  4A8B_window_light_core_02: wrong color 0 -> 1; now [('blue', (370, 109, 417, 153))]
  4A8B_window_light_occl_02: wrong color 0 -> 1; now [('blue', (399, 105, 439, 142))]
  4A8B_lampcool3_wood_occl_01: wrong color 0 -> 1; now [('orange', (213, 108, 259, 151))]
  4A8B_lampcool3_wood_touch_02: nothing 0 -> 1; now [('blue', (193, 104, 226, 140))]
  4A8B_lampcool6_glass_occl_02: nothing 0 -> 1; now [('blue', (573, 127, 640, 191))]
  4A8B_lampcool6_glass_touch_01: wrong color 0 -> 1; now [('blue', (352, 118, 401, 176))]
  4A8B_lampcool6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampcool6_wood_occl_02: wrong color 1 -> 0
  4A8B_lampmid3_bathtile_core_01: second 1 -> 0, nothing 0 -> 2; now [('orange', (290, 98, 321, 127)), ('orange', (357, 98, 384, 128))]
  4A8B_lampmid3_bathtile_touch_01: nothing 0 -> 1; now [('orange', (355, 99, 384, 128))]
  4A8B_lampmid3_glass_edge_01: wrong color 0 -> 1; now [('blue', (402, 118, 453, 157))]
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (495, 98, 520, 126)), ('orange', (560, 116, 607, 164))]
  4A8B_lampmid3_glass_occl_02: nothing 1 -> 0
  4A8B_lampmid6_bathtile_touch_01: nothing 1 -> 0
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 119, 607, 167))]
  4A8B_lampmid6_glass_occl_02: nothing 1 -> 0
  4A8B_lampmid6_ottoman_clutter_01: second 0 -> 1; now [('blue', (296, 104, 324, 136))]
  4A8B_lampmid6_wood_core_01: wrong color 0 -> 1; now [('orange', (335, 103, 368, 139))]
  4A8B_lampmid6_wood_occl_01: wrong color 0 -> 1; now [('orange', (222, 107, 259, 148))]
  4A8B_lampmid6_wood_touch_02: second 0 -> 1, nothing 0 -> 1; now [('orange', (191, 107, 225, 144)), ('orange', (203, 126, 261, 195))]
  4A8B_lampwarm6_bathtile_clutter_01: wrong color 0 -> 1; now [('orange', (289, 117, 339, 169))]
  4A8B_lampwarm6_bathtile_core_01: wrong color 0 -> 1; now [('orange', (473, 103, 509, 133))]
  4A8B_lampwarm6_bathtile_edge_01: nothing 0 -> 1; now [('orange', (0, 103, 20, 137))]
  4A8B_lampwarm6_bathtile_touch_01: nothing 0 -> 1; now [('orange', (377, 109, 424, 151))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 117, 607, 169))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1; now [('orange', (560, 116, 606, 169))]
  4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_clutter_01: wrong color 0 -> 1; now [('orange', (533, 114, 578, 164))]
  4A8B_overheaddim_palewood_clutter_01: wrong color 0 -> 1; now [('orange', (142, 105, 183, 146))]
  4A8B_window_abpwhite_occlx_15 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (330, 119, 385, 174)), ('blue', (389, 118, 449, 173))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 187.0 -> 182.7 of 219 placements (-4.3; counted per frame 410 -> 397 of 537). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: home_white -3.0 of 29 (margin 1.0, WORSE); campus_study -1.0 of 35 (margin 1.0); home_wooddesk -0.9 of 21 (margin 1.0);
      home_bathtile -0.2 of 15 (margin 1.0); home_glass -0.2 of 15 (margin 1.0); uc_palewood -1.0 of 15 (margin 1.0); abp_white -1.0 of 32 (margin 1.0);
      home_black +3.0 of 26 (margin 1.0).
  [WORSE] boxes that are not on their barrel: 3.5 -> 13.5 counted once per arrangement (+10.0; per frame: on nothing 9 -> 20, second box 1 -> 2, wrong
      color 5 -> 16). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 2.8 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_white; boxes that are not on their barrel.
```
