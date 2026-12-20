# Judge: With-correction+table-far-colors against With-correction: FAIL

```
JUDGE: With-correction+table-far-colors against With-correction

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 4c8f1a45, 2026-12-20; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                  WITH-CORRECTION                   |          WITH-CORRECTION+TABLE-FAR-COLORS
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  25.0  25  0.0 (0)    4.0 (4)     4   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  34.0  34  1.0 (1)    0.0 (0)     2   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  14.0  14  2.0 (2)    0.0 (0)     5   0    3     0
home_wooddesk            9     90  189   21 |  12.1 109  0.4 (4)   8.4 (76)     1   0    1     0 |  13.3 120  0.3 (3)   7.3 (66)     5   0    5     1
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1 |  14.5  58  0.0 (0)    0.5 (2)     0   1   17     5
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1 |  14.2  71  0.6 (3)    0.2 (1)     7   0   12     5
home_ottoman             4     28   60   15 |  11.2  45  0.2 (1)   3.5 (14)     0   2    0     0 |  11.5  46  0.8 (3)   2.8 (11)     1   0    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0 |  14.0  14  0.0 (0)    1.0 (1)     2   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  0.0 (0)    5.0 (5)     0   0    2     2
home_black               1     10   26   26 |  22.0  22  2.0 (2)    2.0 (2)     0   0    0     0 |  22.0  22  3.0 (3)    1.0 (1)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 192.6 426 4.9 (10) 21.4 (101)     1   2   10     2 | 189.5 431 7.7 (15)  21.8 (91)    26   1   40    13
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                 WITH-CORRECTION                  |         WITH-CORRECTION+TABLE-FAR-COLORS
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  25.0  25 0.0 (0)   4.0 (4)     4   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  34.0  34 1.0 (1)   0.0 (0)     2   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  14.0  14 2.0 (2)   0.0 (0)     5   0    3     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   4.0   4 0.0 (0) 17.0 (17)     0   0    1     0
lampcool3_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  21.0  21 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  14.0  14 1.0 (1)   0.0 (0)     6   0    3     1
lampcool6_ottoman         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     2   0    3     1
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   2.0   2 0.0 (0) 19.0 (19)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    9     2
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     1   0    2     1
lampmid3_ottoman          1      7   15   15 |   2.0   2 1.0 (1) 12.0 (12)     0   1    0     0 |   4.0   4 1.0 (1) 10.0 (10)     0   0    0     0
lampmid3_wood             1     10   21   21 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    2     1
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampmid6_ottoman          1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0 |  14.0  14 0.0 (0)   1.0 (1)     1   0    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     1   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  16.0  16 1.0 (1)   4.0 (4)     0   0    0     0 |  18.0  18 1.0 (1)   2.0 (2)     1   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    4     1
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    3     1
lampwarm6_ottoman         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  18.0  18 0.0 (0)   3.0 (3)     1   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     2   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 0.0 (0)   5.0 (5)     0   0    2     2
window_black              1     10   26   26 |  22.0  22 2.0 (2)   2.0 (2)     0   0    0     0 |  22.0  22 3.0 (3)   1.0 (1)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    2     1
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 21 gained, 16 lost, 3 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool1_wood_cluster_01 #2 orange at [151, 129, 213, 194]: missed -> found
  + 4A8B_lampcool1_wood_cluster_01 #4 orange at [270, 125, 322, 183]: missed -> found
  + 4A8B_lampcool1_wood_touch_02 #2 orange at [230, 129, 289, 194]: missed -> found
  + 4A8B_lampcool3_wood_core_01 #4 blue at [334, 109, 368, 144]: off -> found
  + 4A8B_lampcool3_wood_occl_04 #1 orange at [181, 128, 238, 186]: missed -> found
  + 4A8B_lampmid1_wood_cluster_01 #2 orange at [151, 129, 213, 194]: missed -> found
  + 4A8B_lampmid1_wood_touch_02 #2 orange at [230, 129, 289, 194]: missed -> found
  + 4A8B_lampmid3_bathtile_clutter_01 #1 blue at [73, 133, 152, 209]: off -> found
  + 4A8B_lampmid3_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: off -> found
  + 4A8B_lampmid3_ottoman_core_01 #1 blue at [77, 133, 155, 208]: missed -> found
  + 4A8B_lampmid3_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampmid3_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_lampwarm1_wood_touch_02 #1 orange at [170, 129, 232, 196]: missed -> found
  + 4A8B_lampwarm3_wood_cluster_01 #2 orange at [151, 129, 213, 194]: missed -> found
  + 4A8B_lampwarm3_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampwarm6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_wood_cluster_01 #4 orange at [270, 125, 322, 183]: missed -> found
  + 4A8B_overheaddim_palewood_edge_01 #1 blue at [0, 131, 35, 199]: missed -> found
  + 4A8B_window_abpwhite_occlx_06 #1 orange at [133, 115, 181, 160]: off -> found
  - 4A8B_window_light_cluster_01 #1 orange at [313, 115, 356, 164]: found -> missed
  - 4A8B_window_light_occl_01 #2 blue at [386, 115, 430, 161]: found -> missed
  - 4A8B_window_light_occl_02 #2 orange at [395, 114, 441, 158]: found -> missed
  - 4A8B_campus_light_occl_02 #1 blue at [275, 123, 328, 180]: found -> off
  - 4A8B_both_abpgray_edge_01 #1 orange at [291, 127, 356, 197]: found -> off
  - 4A8B_lampcool6_glass_edge_01 #1 blue at [0, 145, 40, 237]: found -> off
  - 4A8B_lampcool6_ottoman_edge_01 #1 blue at [0, 141, 43, 229]: found -> off
  - 4A8B_lampmid3_glass_edge_01 #1 blue at [0, 145, 40, 237]: found -> off
  - 4A8B_lampmid3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> off
  - 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: found -> missed
  - 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: found -> missed
  - 4A8B_lampmid6_wood_occl_01 #1 blue at [212, 121, 256, 166]: found -> missed
  - 4A8B_lampwarm6_glass_edge_01 #1 blue at [0, 145, 40, 237]: found -> off
  - 4A8B_lampwarm6_ottoman_core_01 #1 blue at [79, 133, 155, 209]: found -> off
  - 4A8B_window_abpwhite_occlx_09 #1 blue at [106, 114, 152, 164]: found -> missed
  - 4A8B_window_glass_edge_01 #1 blue at [0, 145, 40, 237]: found -> missed
  ~ 4A8B_lampmid3_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> off
  ~ 4A8B_lampmid6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 40 frame(s)
  4A8B_window_light_cluster_01: wrong color 0 -> 3; now [('blue', (311, 105, 348, 144)), ('orange', (339, 109, 378, 153)), ('blue', (362, 103, 392, 137))]
  4A8B_window_light_occl_02: wrong color 0 -> 1; now [('blue', (399, 105, 439, 142))]
  4A8B_campus_light_top_01: wrong color 0 -> 2; now [('blue', (224, 104, 248, 480)), ('blue', (248, 104, 272, 480))]
  4A8B_both_abpgray_close_01: wrong color 0 -> 2; now [('blue', (225, 104, 248, 480)), ('blue', (246, 99, 260, 480))]
  4A8B_both_abpgray_clutter_01: wrong color 0 -> 1, nothing 0 -> 2; now [('orange', (440, 114, 478, 155)), ('orange', (496, 112, 539, 144)), ('blue', (502, 113, 549, 163))]
  4A8B_both_abpgray_core_01: wrong color 0 -> 2; now [('blue', (407, 114, 447, 165)), ('blue', (432, 116, 481, 168))]
  4A8B_both_abpgray_occl_02: nothing 0 -> 1; now [('blue', (459, 113, 508, 160))]
  4A8B_lampcool1_wood_clutter_01: nothing 0 -> 1; now [('orange', (261, 100, 293, 129))]
  4A8B_lampcool6_glass_close_01: wrong color 0 -> 4; now [('blue', (238, 125, 271, 480)), ('blue', (271, 119, 314, 480)), ('blue', (351, 112, 372, 480)), ('blue', (376, 108, 405, 480))]
  4A8B_lampcool6_glass_clutter_01: wrong color 0 -> 1, nothing 1 -> 2; now [('blue', (540, 101, 572, 136)), ('orange', (559, 117, 602, 170)), ('blue', (579, 126, 640, 191))]
  4A8B_lampcool6_glass_edge_01: wrong color 0 -> 1; now [('blue', (403, 120, 456, 158))]
  4A8B_lampcool6_wood_clutter_01: wrong color 0 -> 1, nothing 0 -> 2; now [('blue', (44, 136, 134, 219)), ('blue', (155, 103, 188, 140)), ('orange', (193, 133, 260, 211))]
  4A8B_lampcool6_wood_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (185, 132, 264, 212))]
  4A8B_lampcool6_wood_touch_02: wrong color 0 -> 1; now [('blue', (229, 117, 288, 171))]
  4A8B_lampmid3_bathtile_clutter_01: nothing 0 -> 2; now [('orange', (494, 104, 527, 140)), ('orange', (516, 102, 551, 134))]
  4A8B_lampmid3_bathtile_edge_01: nothing 0 -> 2; now [('orange', (216, 99, 243, 128)), ('orange', (296, 99, 319, 128))]
  4A8B_lampmid3_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('orange', (515, 101, 548, 133)), ('orange', (534, 114, 580, 161))]
  4A8B_lampmid3_bathtile_occl_02: nothing 0 -> 3; now [('orange', (509, 101, 544, 133)), ('orange', (535, 113, 572, 161)), ('orange', (545, 102, 580, 136))]
  4A8B_lampmid3_glass_close_01: wrong color 0 -> 1; now [('blue', (303, 144, 359, 480))]
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 116, 607, 164))]
  4A8B_lampmid3_glass_occl_02: nothing 0 -> 1; now [('blue', (573, 126, 640, 191))]
  4A8B_lampmid3_ottoman_clutter_01: second 1 -> 0
  4A8B_lampmid6_bathtile_clutter_01: second 0 -> 1; now [('blue', (91, 120, 136, 168))]
  4A8B_lampmid6_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (528, 113, 580, 161))]
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 119, 607, 167))]
  4A8B_lampmid6_ottoman_clutter_01: wrong color 0 -> 1, second 1 -> 0; now [('blue', (336, 128, 402, 199))]
  4A8B_lampmid6_wood_occl_01: wrong color 0 -> 1, nothing 0 -> 1; now [('orange', (212, 107, 252, 149)), ('orange', (238, 121, 289, 180))]
  4A8B_lampwarm3_wood_occl_02: wrong color 0 -> 1; now [('blue', (180, 107, 217, 148))]
  4A8B_lampwarm6_bathtile_close_01: nothing 0 -> 2; now [('orange', (80, 100, 112, 129)), ('orange', (176, 99, 207, 128))]
  4A8B_lampwarm6_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (528, 113, 580, 163))]
  4A8B_lampwarm6_bathtile_occl_02: nothing 0 -> 1; now [('orange', (528, 113, 580, 161))]
  4A8B_lampwarm6_bathtile_touch_01: nothing 1 -> 0
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 117, 607, 169))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1; now [('orange', (560, 116, 607, 168))]
  4A8B_lampwarm6_wood_clutter_01: nothing 1 -> 0
  4A8B_overheaddim_palewood_clutter_01: wrong color 0 -> 1; now [('blue', (137, 130, 204, 207))]
  4A8B_overheaddim_palewood_edge_01: wrong color 0 -> 1; now [('blue', (314, 115, 368, 168))]
  4A8B_overheaddim_palewood_touch_01: nothing 0 -> 1; now [('blue', (336, 109, 373, 154))]
  4A8B_window_abpwhite_occlx_15 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (293, 116, 349, 168)), ('blue', (389, 119, 451, 174))]
  4A8B_window_glass_occlx_16 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (398, 106, 436, 144))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 192.6 -> 189.5 of 219 placements (-3.1; counted per frame 426 -> 431 of 537). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: home_white -3.0 of 29 (margin 1.0, WORSE); campus_study -1.0 of 35 (margin 1.0); abp_gray -1.0 of 16 (margin 1.0);
      home_wooddesk +1.2 of 21 (margin 1.0); home_bathtile +0.2 of 15 (margin 1.0); home_glass -0.8 of 15 (margin 1.0); home_ottoman +0.2 of 15 (margin
      1.0); uc_palewood +1.0 of 15 (margin 1.0).
  [WORSE] boxes that are not on their barrel: 2.7 -> 29.5 counted once per arrangement (+26.7; per frame: on nothing 10 -> 40, second box 2 -> 1, wrong
      color 1 -> 26). Worse above +6.2, better below -1.6.
  [WORSE] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 5.2 per arrangement (margin 3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_white; boxes that are not on their barrel; boxes on empty frames.
```
