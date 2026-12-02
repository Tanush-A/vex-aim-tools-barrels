# Judge: B_white_patch99:W against baseline: NO CLEAR DIFFERENCE

```
JUDGE: B_white_patch99:W against baseline

baseline  = today's default (the adopted color model, DetConfig defaults, the stripe by contrast)
candidate = B_white_patch99, mode W (whole pipeline sees the corrected picture)
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git d137a63, 2026-12-02; 72 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                      BASELINE                      |                 B_WHITE_PATCH99:W
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |   8.8  79 1.1 (10) 11.1 (100)     5   0    1     0 |   9.8  88 1.7 (15)   9.6 (86)     3   0    0     0
home_bathtile            4     28   60   15 |  13.5  54  0.0 (0)    1.5 (6)     1   1    0     0 |  13.8  55  0.2 (1)    1.0 (4)     0   0    1     0
home_glass               5     36   75   15 |  14.8  74  0.2 (1)    0.0 (0)     0   0    3     0 |  14.0  70  1.0 (5)    0.0 (0)     1   1    5     1
home_ottoman             4     28   60   15 |   8.0  32  0.5 (2)   6.5 (26)     0   0    1     0 |   8.8  35  0.5 (2)   5.8 (23)     0   0    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    2     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |   5.0   5  2.0 (2)  19.0 (19)     0   0    0     0 |   7.0   7  2.0 (2)  17.0 (17)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 168.1 362 5.8 (17) 45.1 (158)     6   1    6     0 | 171.3 373 7.4 (27) 40.3 (137)     4   1    8     1
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                     BASELINE                     |                B_WHITE_PATCH99:W
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  15.0  15 0.0 (0)   6.0 (6)     0   0    0     0 |  14.0  14 4.0 (4)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   1    1     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  18.0  18 2.0 (2)   1.0 (1)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  13.0  13 2.0 (2)   0.0 (0)     0   0    0     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   0.0   0 0.0 (0) 15.0 (15)     0   0    0     0
lampmid3_wood             1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     1   0    0     0 |  12.0  12 2.0 (2)   7.0 (7)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     1   0    0     0
lampmid6_ottoman          1      7   15   15 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampmid6_wood             1     10   21   21 |  16.0  16 2.0 (2)   3.0 (3)     0   0    1     0 |  14.0  14 5.0 (5)   2.0 (2)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     0   0    0     0 |  14.0  14 0.0 (0)   7.0 (7)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     1   0    0     0 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampwarm6_ottoman         1      7   15   15 |   9.0   9 0.0 (0)   6.0 (6)     0   0    1     0 |   9.0   9 2.0 (2)   4.0 (4)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0 |  16.0  16 2.0 (2)   3.0 (3)     3   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    2     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |   5.0   5 2.0 (2) 19.0 (19)     0   0    0     0 |   7.0   7 2.0 (2) 17.0 (17)     0   0    0     0
window_glass              1      8   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 31 gained, 20 lost, 7 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampcool3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampcool6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampcool6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: missed -> found
  + 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampcool6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampcool6_wood_occl_02 #2 blue at [182, 148, 267, 244]: missed -> found
  + 4A8B_lampcool6_wood_touch_02 #1 orange at [170, 129, 232, 196]: missed -> found
  + 4A8B_lampcool6_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> found
  + 4A8B_lampmid3_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid3_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid6_ottoman_edge_01 #1 blue at [0, 141, 43, 229]: off -> found
  + 4A8B_lampmid6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampmid6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid6_wood_touch_02 #1 orange at [170, 129, 232, 196]: off -> found
  + 4A8B_lampwarm3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampwarm3_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> found
  + 4A8B_lampwarm6_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampwarm6_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_lampwarm6_wood_cluster_01 #4 orange at [270, 125, 322, 183]: off -> found
  + 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampwarm6_wood_occl_02 #1 orange at [175, 117, 218, 162]: off -> found
  + 4A8B_window_black_cluster_01 #4 blue at [418, 129, 485, 203]: missed -> found
  + 4A8B_window_black_clutter_02 #1 blue at [0, 135, 73, 212]: missed -> found
  - 4A8B_lampcool3_wood_cluster_01 #4 orange at [270, 125, 322, 183]: found -> off
  - 4A8B_lampcool3_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> off
  - 4A8B_lampcool3_wood_touch_02 #1 orange at [170, 129, 232, 196]: found -> off
  - 4A8B_lampcool6_glass_clutter_01 #2 blue at [254, 114, 300, 163]: found -> off
  - 4A8B_lampmid3_glass_clutter_01 #2 blue at [254, 114, 300, 163]: found -> off
  - 4A8B_lampmid3_glass_occl_02 #1 blue at [254, 114, 300, 163]: found -> off
  - 4A8B_lampmid3_ottoman_close_01 #1 orange at [218, 232, 470, 480]: found -> missed
  - 4A8B_lampmid3_wood_occl_02 #1 orange at [175, 117, 218, 162]: found -> missed
  - 4A8B_lampmid3_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> off
  - 4A8B_lampmid6_glass_occl_02 #1 blue at [254, 114, 300, 163]: found -> off
  - 4A8B_lampmid6_wood_cluster_01 #1 blue at [93, 125, 145, 176]: found -> off
  - 4A8B_lampmid6_wood_cluster_01 #2 orange at [151, 129, 213, 194]: found -> off
  - 4A8B_lampmid6_wood_clutter_01 #1 orange at [35, 154, 144, 259]: found -> off
  - 4A8B_lampmid6_wood_touch_02 #2 orange at [230, 129, 289, 194]: found -> off
  - 4A8B_lampwarm6_bathtile_close_01 #1 orange at [122, 242, 395, 480]: found -> missed
  - 4A8B_lampwarm6_bathtile_clutter_01 #2 blue at [292, 111, 330, 152]: found -> missed
  - 4A8B_lampwarm6_bathtile_clutter_01 #3 orange at [410, 108, 442, 141]: found -> missed
  - 4A8B_lampwarm6_ottoman_clutter_01 #4 orange at [541, 129, 613, 202]: found -> off
  - 4A8B_lampwarm6_ottoman_edge_01 #1 blue at [0, 141, 43, 229]: found -> off
  - 4A8B_lampwarm6_wood_cluster_01 #1 blue at [93, 125, 145, 176]: found -> off
  ~ 4A8B_lampcool3_wood_occl_04 #2 blue at [186, 150, 272, 243]: missed -> off
  ~ 4A8B_lampcool6_wood_occl_04 #1 orange at [182, 130, 241, 186]: off -> missed
  ~ 4A8B_lampcool6_wood_occl_04 #2 blue at [186, 150, 271, 243]: missed -> off
  ~ 4A8B_lampmid3_ottoman_clutter_01 #1 blue at [79, 146, 177, 241]: off -> missed
  ~ 4A8B_lampwarm6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> off
  ~ 4A8B_lampwarm6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> off
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 19 frame(s)
  4A8B_lampcool6_glass_clutter_01: second 0 -> 1; now [('orange', (547, 123, 604, 165))]
  4A8B_lampcool6_glass_occl_02: nothing 0 -> 1; now [('orange', (560, 111, 607, 155))]
  4A8B_lampcool6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampcool6_wood_occl_02: wrong color 1 -> 0
  4A8B_lampmid3_bathtile_core_01: second 1 -> 0
  4A8B_lampmid3_bathtile_occl_02: nothing 0 -> 1; now [('blue', (530, 106, 572, 149))]
  4A8B_lampmid3_glass_occl_02: nothing 1 -> 0
  4A8B_lampmid3_wood_close_01: wrong color 1 -> 0
  4A8B_lampmid6_glass_clutter_01: wrong color 0 -> 1, nothing 1 -> 0; now [('blue', (541, 104, 568, 133))]
  4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
  4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
  4A8B_lampwarm6_glass_clutter_01: nothing 1 -> 2; now [('orange', (555, 118, 605, 171)), ('orange', (572, 128, 636, 168))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (562, 118, 613, 166))]
  4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_close_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_occl_01: wrong color 0 -> 1; now [('orange', (224, 107, 260, 150))]
  4A8B_lampwarm6_wood_occl_02: wrong color 0 -> 1; now [('orange', (179, 157, 286, 270))]
  4A8B_overheaddim_palewood_clutter_01: nothing 0 -> 1; now [('orange', (248, 335, 563, 480))]
  4A8B_window_glass_clutter_01: nothing 0 -> 1; now [('orange', (556, 120, 612, 171))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 168.1 -> 171.3 of 219 placements (+3.2; counted per frame 362 -> 373 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +1.0 of 21 (margin 1.0); home_bathtile +0.2 of 15 (margin 1.0); home_glass -0.8 of 15 (margin
      1.0); home_ottoman +0.8 of 15 (margin 1.0); home_black +2.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 3.0 -> 4.0 counted once per arrangement (+1.0; per frame: on nothing 6 -> 8, second box 1 -> 1,
      wrong color 6 -> 4). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 0.2 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
