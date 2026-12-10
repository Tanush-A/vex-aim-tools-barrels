# Judge: R1_hystB against R1: PASS

```
JUDGE: R1_hystB against R1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 4e9854a, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                         R1                         |                      R1_HYSTB
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  1.0 (1)    0.0 (0)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  16.0  16  0.0 (0)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |   9.7  87  0.8 (7)  10.6 (95)     5   0    1     0 |   9.9  89  0.8 (7)  10.3 (93)     3   0    2     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0 |  13.8  55  0.0 (0)    1.2 (5)     3   0    2     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0 |  15.0  75  0.0 (0)    0.0 (0)     1   0    8     4
home_ottoman             4     28   60   15 |   8.8  35  0.2 (1)   6.0 (24)     0   0    1     0 |   9.0  36  0.5 (2)   5.5 (22)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  12.0  12  0.0 (0)    3.0 (3)     0   0    3     1
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  28.0  28  0.0 (0)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  12.0  12  1.0 (1)  13.0 (13)     0   0    0     0 |  20.0  20  1.0 (1)    5.0 (5)     0   1    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 177.7 384 4.0 (11) 37.3 (142)     5   1   10     0 | 186.6 394 3.3 (11) 29.1 (132)     7   1   16     5
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                        R1                        |                     R1_HYSTB
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 1.0 (1)   0.0 (0)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  16.0  16 0.0 (0)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     1
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  11.0  11 4.0 (4)   6.0 (6)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     1   0    3     2
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   2.0   2 1.0 (1) 12.0 (12)     0   0    0     0
lampmid3_wood             1     10   21   21 |  14.0  14 0.0 (0)   7.0 (7)     1   0    0     0 |  14.0  14 1.0 (1)   6.0 (6)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     2   0    0     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  17.0  17 1.0 (1)   3.0 (3)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0 |  13.0  13 1.0 (1)   7.0 (7)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     1   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0 |   9.0   9 1.0 (1)   5.0 (5)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     1   0    2     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    3     1
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  28.0  28 0.0 (0)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  12.0  12 1.0 (1) 13.0 (13)     0   0    0     0 |  20.0  20 1.0 (1)   5.0 (5)     0   1    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 18 gained, 8 lost, 7 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_both_abpgray_edge_01 #2 blue at [588, 150, 640, 260]: off -> found
  + 4A8B_lampcool3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: missed -> found
  + 4A8B_lampwarm3_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_lampwarm6_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_window_abpwhite_occlx_06 #1 orange at [133, 115, 181, 160]: off -> found
  + 4A8B_window_black_close_02 #2 blue at [5, 127, 74, 186]: missed -> found
  + 4A8B_window_black_cluster_01 #1 blue at [206, 122, 263, 182]: missed -> found
  + 4A8B_window_black_cluster_01 #2 orange at [256, 119, 305, 173]: missed -> found
  + 4A8B_window_black_cluster_01 #3 orange at [350, 128, 418, 199]: missed -> found
  + 4A8B_window_black_clutter_02 #4 orange at [530, 144, 640, 247]: off -> found
  + 4A8B_window_black_held_01 #2 blue at [3, 127, 73, 189]: missed -> found
  + 4A8B_window_black_occl_02 #1 blue at [269, 156, 378, 273]: missed -> found
  + 4A8B_window_black_occl_02 #2 orange at [271, 122, 327, 178]: missed -> found
  + 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: missed -> found
  + 4A8B_window_black_occl_03 #2 orange at [283, 121, 338, 178]: missed -> found
  - 4A8B_lampcool6_wood_clutter_01 #4 blue at [529, 123, 594, 184]: found -> off
  - 4A8B_lampmid6_bathtile_touch_01 #2 blue at [337, 123, 390, 180]: found -> missed
  - 4A8B_lampmid6_bathtile_touch_01 #3 blue at [390, 124, 446, 183]: found -> missed
  - 4A8B_lampwarm3_wood_cluster_01 #4 orange at [270, 125, 322, 183]: found -> missed
  - 4A8B_lampwarm6_ottoman_core_01 #2 orange at [155, 166, 280, 311]: found -> missed
  - 4A8B_overheaddim_palewood_close_01 #1 orange at [291, 243, 566, 480]: found -> missed
  - 4A8B_window_black_touch_02 #1 orange at [237, 135, 307, 213]: found -> off
  - 4A8B_window_black_touch_02 #2 orange at [304, 136, 384, 219]: found -> missed
  ~ 4A8B_window_light_cluster_01 #3 orange at [361, 117, 400, 163]: missed -> off
  ~ 4A8B_lampcool6_wood_touch_02 #1 orange at [170, 129, 232, 196]: missed -> off
  ~ 4A8B_lampcool6_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> missed
  ~ 4A8B_lampmid3_wood_occl_04 #1 orange at [178, 128, 238, 186]: missed -> off
  ~ 4A8B_lampwarm3_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_lampwarm6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> off
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 15 frame(s)
  4A8B_lampcool6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (561, 117, 610, 166))]
  4A8B_lampmid3_bathtile_core_01: second 1 -> 0
  4A8B_lampmid3_glass_clutter_01: wrong color 0 -> 1; now [('blue', (541, 104, 569, 135))]
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('orange', (560, 117, 606, 167)), ('orange', (575, 99, 602, 133))]
  4A8B_lampmid3_wood_close_01: wrong color 1 -> 0
  4A8B_lampmid6_bathtile_touch_01: wrong color 0 -> 2, nothing 1 -> 0; now [('orange', (356, 112, 399, 160)), ('orange', (389, 110, 436, 153))]
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (562, 117, 612, 168))]
  4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
  4A8B_lampwarm6_bathtile_clutter_01: wrong color 0 -> 1; now [('orange', (289, 117, 339, 163))]
  4A8B_lampwarm6_wood_close_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_cluster_01: nothing 0 -> 1; now [('orange', (209, 129, 269, 198)), ('orange', (333, 98, 358, 127))]
  4A8B_lampwarm6_wood_occl_02: nothing 0 -> 1; now [('orange', (321, 96, 351, 127))]
  4A8B_overheaddim_palewood_clutter_01: nothing 0 -> 1; now [('orange', (214, 328, 574, 480))]
  4A8B_overheaddim_palewood_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (320, 324, 544, 480))]
  4A8B_window_black_clutter_02: second 0 -> 1; now [('orange', (549, 130, 615, 201))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [BETTER] found, the ordinary conditions together: 177.7 -> 186.6 of 219 placements (+9.0; counted per frame 384 -> 394 of 537). Better above +5.7,
      worse below -4.8.
  [within the noise] found, place by place: abp_gray +1.0 of 16 (margin 1.0); home_wooddesk +0.2 of 21 (margin 1.0); home_bathtile -0.5 of 15 (margin
      1.0); home_ottoman +0.2 of 15 (margin 1.0); uc_palewood -1.0 of 15 (margin 1.0); abp_white +1.0 of 32 (margin 1.0); home_black +8.0 of 26 (margin
      1.0).
  [within the noise] boxes that are not on their barrel: 3.7 -> 7.9 counted once per arrangement (+4.1; per frame: on nothing 10 -> 16, second box 1 ->
      1, wrong color 5 -> 7). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 1.8 per arrangement (margin
      3.6).

VERDICT: PASS. found is up by more than the noise, and nothing is worse by more than the noise.
```
