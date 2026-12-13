# Judge: C1s_O against N10S1: FAIL

```
JUDGE: C1s_O against N10S1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 98ee13c1, 2026-12-13; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                       N10S1                        |                       C1S_O
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  11.7 105  0.4 (4)   8.9 (80)     1   0    1     0 |  10.6  95  0.7 (6)   9.8 (88)     5   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0
home_ottoman             4     28   60   15 |   9.2  37  0.2 (1)   5.5 (22)     0   2    0     0 |  10.8  43  0.2 (1)   4.0 (16)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  21.0  21  2.0 (2)    3.0 (3)     0   0    0     0 |  17.0  17  1.0 (1)    8.0 (8)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 189.2 413 4.9 (10) 24.9 (114)     1   2   10     2 | 185.6 405 3.9 (10) 29.5 (122)     5   1   10     0
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      N10S1                       |                      C1S_O
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  13.0  13 2.0 (2)   6.0 (6)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   1    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     0   0    0     0 |  15.0  15 2.0 (2)   4.0 (4)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  21.0  21 2.0 (2)   3.0 (3)     0   0    0     0 |  17.0  17 1.0 (1)   8.0 (8)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 18 gained, 26 lost, 6 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampcool3_wood_core_01 #4 blue at [334, 109, 368, 144]: off -> found
  + 4A8B_lampcool3_wood_occl_04 #1 orange at [181, 128, 238, 186]: missed -> found
  + 4A8B_lampcool6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampmid3_bathtile_clutter_01 #1 blue at [73, 133, 152, 209]: off -> found
  + 4A8B_lampmid3_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: missed -> found
  + 4A8B_lampmid3_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_lampmid6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampmid6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampmid6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampwarm6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampwarm6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampwarm6_wood_cluster_01 #4 orange at [270, 125, 322, 183]: missed -> found
  + 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: missed -> found
  - 4A8B_lampcool1_wood_close_01 #1 blue at [109, 239, 358, 480]: found -> missed
  - 4A8B_lampcool3_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampcool3_wood_occl_01 #1 blue at [212, 121, 256, 166]: found -> missed
  - 4A8B_lampcool3_wood_occl_04 #2 blue at [186, 150, 272, 243]: found -> missed
  - 4A8B_lampcool6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: found -> missed
  - 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: found -> missed
  - 4A8B_lampcool6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: found -> missed
  - 4A8B_lampcool6_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> missed
  - 4A8B_lampcool6_wood_occl_04 #2 blue at [186, 150, 271, 243]: found -> missed
  - 4A8B_lampmid3_ottoman_clutter_01 #1 blue at [79, 146, 177, 241]: found -> off
  - 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: found -> missed
  - 4A8B_lampmid3_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: found -> missed
  - 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: found -> missed
  - 4A8B_lampmid6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampmid6_wood_occl_01 #1 blue at [212, 121, 256, 166]: found -> missed
  - 4A8B_lampwarm3_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampwarm6_wood_close_01 #1 blue at [109, 239, 358, 480]: found -> missed
  - 4A8B_lampwarm6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: found -> missed
  - 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_window_black_cluster_01 #1 blue at [206, 122, 263, 182]: found -> missed
  - 4A8B_window_black_cluster_01 #2 orange at [256, 119, 305, 173]: found -> missed
  - 4A8B_window_black_clutter_02 #4 orange at [530, 144, 640, 247]: found -> off
  - 4A8B_window_black_occl_02 #1 blue at [269, 156, 378, 273]: found -> missed
  - 4A8B_window_black_occl_03 #2 orange at [283, 121, 338, 178]: found -> missed
  ~ 4A8B_lampcool6_wood_occl_04 #1 orange at [182, 130, 241, 186]: missed -> off
  ~ 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: off -> missed
  ~ 4A8B_lampwarm3_wood_occl_04 #1 orange at [178, 128, 238, 186]: missed -> off
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: missed -> off
  ~ 4A8B_window_black_occl_02 #2 orange at [271, 122, 327, 178]: off -> missed
  ~ 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 23 frame(s)
  4A8B_lampcool6_bathtile_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampcool6_glass_clutter_01: nothing 1 -> 0
  4A8B_lampcool6_glass_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampcool6_wood_cluster_01: wrong color 0 -> 1; now [('orange', (220, 115, 268, 163))]
  4A8B_lampcool6_wood_occl_02: wrong color 0 -> 1; now [('orange', (186, 131, 261, 208))]
  4A8B_lampmid3_bathtile_core_01: second 0 -> 1; now [('orange', (218, 104, 256, 145))]
  4A8B_lampmid3_bathtile_edge_01: nothing 0 -> 1; now [('orange', (245, 99, 267, 127))]
  4A8B_lampmid3_glass_occl_02: nothing 0 -> 1; now [('orange', (577, 117, 636, 168))]
  4A8B_lampmid3_ottoman_clutter_01: second 1 -> 0
  4A8B_lampmid3_wood_close_01: wrong color 0 -> 1; now [('orange', (214, 231, 458, 469))]
  4A8B_lampmid6_bathtile_occl_02: nothing 1 -> 0
  4A8B_lampmid6_bathtile_touch_01: nothing 0 -> 1; now [('orange', (220, 104, 248, 132))]
  4A8B_lampmid6_glass_occl_02: nothing 0 -> 1; now [('orange', (560, 120, 610, 172))]
  4A8B_lampmid6_ottoman_clutter_01: second 1 -> 0
  4A8B_lampmid6_wood_cluster_01: nothing 0 -> 1; now [('orange', (190, 112, 233, 159))]
  4A8B_lampwarm6_bathtile_touch_01: nothing 1 -> 0
  4A8B_lampwarm6_ottoman_core_01: nothing 0 -> 1; now [('orange', (166, 248, 282, 480))]
  4A8B_lampwarm6_wood_close_01: wrong color 0 -> 1; now [('orange', (102, 265, 512, 480))]
  4A8B_lampwarm6_wood_cluster_01: wrong color 0 -> 1; now [('orange', (209, 129, 269, 198))]
  4A8B_lampwarm6_wood_clutter_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_occl_01: wrong color 1 -> 0
  4A8B_overheaddim_palewood_core_01: nothing 0 -> 1; now [('orange', (235, 273, 564, 480))]
  4A8B_window_glass_clutter_01: nothing 1 -> 0

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 189.2 -> 185.6 of 219 placements (-3.6; counted per frame 413 -> 405 of 537). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: home_wooddesk -1.1 of 21 (margin 1.0, WORSE); home_ottoman +1.5 of 15 (margin 1.0); home_black -4.0 of 26 (margin 1.0,
      WORSE).
  [within the noise] boxes that are not on their barrel: 2.7 -> 3.7 counted once per arrangement (+1.0; per frame: on nothing 10 -> 10, second box 2 ->
      1, wrong color 1 -> 5). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 0.0 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_wooddesk, home_black.
```
