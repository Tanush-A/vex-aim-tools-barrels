# Judge: With-correction+dark-band-channel against today: PASS

```
JUDGE: With-correction+dark-band-channel against today

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 22f4a08c, 2026-12-20; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                       TODAY                        |         WITH-CORRECTION+DARK-BAND-CHANNEL
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |   8.8  79 1.1 (10) 11.1 (100)     5   0    1     0 |  12.2 110  0.4 (4)   8.3 (75)     4   0    1     0
home_bathtile            4     28   60   15 |  13.5  54  0.0 (0)    1.5 (6)     1   1    0     0 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1
home_glass               5     36   75   15 |  14.8  74  0.2 (1)    0.0 (0)     0   0    3     0 |  15.0  75  0.0 (0)    0.0 (0)     0   0   13     3
home_ottoman             4     28   60   15 |   8.0  32  0.5 (2)   6.5 (26)     0   0    1     0 |  12.8  51  0.8 (3)    1.5 (6)     0   2    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |   5.0   5  2.0 (2)  19.0 (19)     0   0    0     0 |  22.0  22  2.0 (2)    2.0 (2)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 168.1 362 5.8 (17) 45.1 (158)     6   1    6     0 | 194.2 433 5.4 (12)  19.3 (92)     4   2   18     4
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      TODAY                       |        WITH-CORRECTION+DARK-BAND-CHANNEL
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   2.0   2 0.0 (0) 19.0 (19)     2   0    0     0
lampcool3_wood            1     10   21   21 |  15.0  15 0.0 (0)   6.0 (6)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     1   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   7.0   7 3.0 (3)   5.0 (5)     0   1    0     0
lampmid3_wood             1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     1   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     0
lampmid6_ottoman          1      7   15   15 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0
lampmid6_wood             1     10   21   21 |  16.0  16 2.0 (2)   3.0 (3)     0   0    1     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     0   0    0     0 |  16.0  16 1.0 (1)   4.0 (4)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     1   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    4     1
lampwarm6_ottoman         1      7   15   15 |   9.0   9 0.0 (0)   6.0 (6)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |   5.0   5 2.0 (2) 19.0 (19)     0   0    0     0 |  22.0  22 2.0 (2)   2.0 (2)     0   0    0     0
window_glass              1      8   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 76 gained, 5 lost, 9 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_both_abpgray_clutter_01 #2 orange at [205, 114, 246, 158]: off -> found
  + 4A8B_lampcool1_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_lampcool1_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_lampcool3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampcool3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool3_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampcool3_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_lampcool3_wood_occl_04 #2 blue at [186, 150, 272, 243]: missed -> found
  + 4A8B_lampcool6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampcool6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampcool6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampcool6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: missed -> found
  + 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampcool6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampcool6_wood_occl_02 #2 blue at [182, 148, 267, 244]: missed -> found
  + 4A8B_lampcool6_wood_occl_04 #2 blue at [186, 150, 271, 243]: missed -> found
  + 4A8B_lampcool6_wood_touch_02 #1 orange at [170, 129, 232, 196]: missed -> found
  + 4A8B_lampcool6_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> found
  + 4A8B_lampmid3_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #1 blue at [79, 146, 177, 241]: off -> found
  + 4A8B_lampmid3_ottoman_core_01 #1 blue at [77, 133, 155, 208]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #3 blue at [273, 113, 316, 160]: missed -> found
  + 4A8B_lampmid3_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampmid3_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid3_wood_touch_02 #1 orange at [170, 129, 232, 196]: off -> found
  + 4A8B_lampmid6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: missed -> found
  + 4A8B_lampmid6_ottoman_edge_01 #1 blue at [0, 141, 43, 229]: off -> found
  + 4A8B_lampmid6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampmid6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampmid6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid6_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampmid6_wood_touch_02 #1 orange at [170, 129, 232, 196]: off -> found
  + 4A8B_lampwarm3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampwarm3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: missed -> found
  + 4A8B_lampwarm3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampwarm3_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> found
  + 4A8B_lampwarm6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampwarm6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampwarm6_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_lampwarm6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampwarm6_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_lampwarm6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampwarm6_wood_occl_02 #1 orange at [175, 117, 218, 162]: off -> found
  + 4A8B_window_black_close_02 #1 orange at [0, 132, 51, 207]: missed -> found
  + 4A8B_window_black_close_02 #2 blue at [5, 127, 74, 186]: missed -> found
  + 4A8B_window_black_cluster_01 #1 blue at [206, 122, 263, 182]: missed -> found
  + 4A8B_window_black_cluster_01 #2 orange at [256, 119, 305, 173]: missed -> found
  + 4A8B_window_black_cluster_01 #3 orange at [350, 128, 418, 199]: missed -> found
  + 4A8B_window_black_cluster_01 #4 blue at [418, 129, 485, 203]: missed -> found
  + 4A8B_window_black_clutter_02 #1 blue at [0, 135, 73, 212]: missed -> found
  + 4A8B_window_black_clutter_02 #4 orange at [530, 144, 640, 247]: off -> found
  + 4A8B_window_black_far_01 #1 blue at [194, 115, 239, 160]: missed -> found
  + 4A8B_window_black_far_01 #2 orange at [279, 112, 323, 157]: missed -> found
  + 4A8B_window_black_far_01 #3 orange at [366, 114, 412, 158]: off -> found
  + 4A8B_window_black_far_01 #4 blue at [508, 116, 565, 166]: missed -> found
  + 4A8B_window_black_held_01 #2 blue at [3, 127, 73, 189]: missed -> found
  + 4A8B_window_black_occl_02 #1 blue at [269, 156, 378, 273]: missed -> found
  + 4A8B_window_black_occl_03 #2 orange at [283, 121, 338, 178]: missed -> found
  + 4A8B_window_black_occl_04 #1 orange at [267, 129, 334, 193]: missed -> found
  + 4A8B_window_black_touch_02 #2 orange at [304, 136, 384, 219]: missed -> found
  + 4A8B_window_glass_occl_02 #1 blue at [254, 114, 300, 163]: off -> found
  - 4A8B_both_abpgray_edge_01 #2 blue at [588, 150, 640, 260]: found -> off
  - 4A8B_lampcool3_wood_core_01 #4 blue at [334, 109, 368, 144]: found -> off
  - 4A8B_lampcool3_wood_occl_04 #1 orange at [181, 128, 238, 186]: found -> missed
  - 4A8B_lampmid3_bathtile_clutter_01 #1 blue at [73, 133, 152, 209]: found -> off
  - 4A8B_lampmid3_wood_occl_02 #1 orange at [175, 117, 218, 162]: found -> missed
  ~ 4A8B_lampcool6_wood_occl_04 #1 orange at [182, 130, 241, 186]: off -> missed
  ~ 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: missed -> off
  ~ 4A8B_lampmid3_ottoman_core_01 #4 orange at [413, 126, 479, 190]: missed -> off
  ~ 4A8B_lampmid3_ottoman_touch_01 #3 orange at [324, 128, 389, 199]: missed -> off
  ~ 4A8B_lampwarm3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> off
  ~ 4A8B_lampwarm6_wood_cluster_01 #4 orange at [270, 125, 322, 183]: off -> missed
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_window_black_occl_02 #2 orange at [271, 122, 327, 178]: missed -> off
  ~ 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 31 frame(s)
  4A8B_lampcool1_wood_clutter_01: wrong color 0 -> 1; now [('blue', (63, 122, 134, 195))]
  4A8B_lampcool1_wood_occl_02: wrong color 0 -> 1; now [('blue', (184, 104, 215, 145))]
  4A8B_lampcool6_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (533, 113, 577, 159))]
  4A8B_lampcool6_bathtile_occl_02: nothing 0 -> 1; now [('orange', (530, 114, 577, 162))]
  4A8B_lampcool6_glass_clutter_01: nothing 0 -> 1; now [('orange', (576, 119, 634, 168))]
  4A8B_lampcool6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 117, 606, 168))]
  4A8B_lampcool6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampcool6_wood_occl_02: wrong color 1 -> 0
  4A8B_lampmid1_wood_clutter_01: wrong color 0 -> 1; now [('blue', (57, 124, 132, 201))]
  4A8B_lampmid3_bathtile_core_01: second 1 -> 0
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (585, 108, 623, 149))]
  4A8B_lampmid3_glass_occl_02: nothing 1 -> 2; now [('orange', (567, 103, 604, 135)), ('orange', (598, 104, 626, 140))]
  4A8B_lampmid3_ottoman_clutter_01: second 0 -> 1; now [('orange', (301, 136, 376, 176))]
  4A8B_lampmid3_wood_close_01: wrong color 1 -> 0
  4A8B_lampmid6_bathtile_occl_02: nothing 0 -> 1; now [('orange', (529, 114, 579, 160))]
  4A8B_lampmid6_glass_clutter_01: nothing 1 -> 2; now [('orange', (557, 117, 604, 171)), ('orange', (587, 104, 624, 140))]
  4A8B_lampmid6_glass_occl_02: nothing 0 -> 1; now [('orange', (585, 104, 625, 140))]
  4A8B_lampmid6_ottoman_clutter_01: second 0 -> 1; now [('blue', (294, 104, 321, 135))]
  4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
  4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
  4A8B_lampwarm6_bathtile_touch_01: nothing 0 -> 1; now [('orange', (193, 99, 224, 128))]
  4A8B_lampwarm6_glass_clutter_01: nothing 1 -> 2; now [('orange', (558, 118, 605, 171)), ('orange', (588, 104, 625, 140))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (584, 102, 623, 138))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1; now [('orange', (588, 104, 627, 140))]
  4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_close_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_clutter_01: nothing 0 -> 1; now [('blue', (369, 98, 392, 124))]
  4A8B_lampwarm6_wood_occl_01: wrong color 0 -> 1; now [('orange', (217, 111, 264, 156))]
  4A8B_overheaddim_palewood_core_01: nothing 1 -> 0
  4A8B_window_glass_clutter_01: nothing 0 -> 1; now [('orange', (561, 118, 609, 171))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [BETTER] found, the ordinary conditions together: 168.1 -> 194.2 of 219 placements (+26.1; counted per frame 362 -> 433 of 537). Better above +5.7,
      worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +3.4 of 21 (margin 1.0); home_bathtile +0.8 of 15 (margin 1.0); home_glass +0.2 of 15 (margin
      1.0); home_ottoman +4.8 of 15 (margin 1.0); home_black +17.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 3.0 -> 4.7 counted once per arrangement (+1.6; per frame: on nothing 6 -> 18, second box 1 ->
      2, wrong color 6 -> 4). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 0.9 per arrangement (margin
      3.6).

VERDICT: PASS. found is up by more than the noise, and nothing is worse by more than the noise.
```
