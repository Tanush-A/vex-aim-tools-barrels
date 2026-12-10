# Judge: R1_rb50 against R1: FAIL

```
JUDGE: R1_rb50 against R1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git a10636e, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                         R1                         |                      R1_RB50
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  26.0  26  0.0 (0)    3.0 (3)     1   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |   9.7  87  0.8 (7)  10.6 (95)     5   0    1     0 |  10.1  91  0.3 (3)  10.6 (95)     3   0    3     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0 |  14.0  56  0.0 (0)    1.0 (4)     0   2    1     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0 |  15.0  75  0.0 (0)    0.0 (0)     0   3    4     0
home_ottoman             4     28   60   15 |   8.8  35  0.2 (1)   6.0 (24)     0   0    1     0 |   8.0  32  0.2 (1)   6.8 (27)     0   1    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  12.0  12  0.0 (0)    3.0 (3)     1   0    2     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  28.0  28  1.0 (1)    3.0 (3)     0   0    0     0
home_black               1     10   26   26 |  12.0  12  1.0 (1)  13.0 (13)     0   0    0     0 |   9.0   9  1.0 (1)  16.0 (16)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 177.7 384 4.0 (11) 37.3 (142)     5   1   10     0 | 172.1 379  3.6 (7) 43.3 (151)     5   6   10     0
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                        R1                        |                     R1_RB50
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  26.0  26 0.0 (0)   3.0 (3)     1   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  13.0  13 2.0 (2)   6.0 (6)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   0.0   0 0.0 (0) 15.0 (15)     0   0    0     0
lampmid3_wood             1     10   21   21 |  14.0  14 0.0 (0)   7.0 (7)     1   0    0     0 |  14.0  14 0.0 (0)   7.0 (7)     0   0    1     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    0     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    1     0
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0 |  14.0  14 0.0 (0)   7.0 (7)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     1   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     1   0    2     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  28.0  28 1.0 (1)   3.0 (3)     0   0    0     0
window_black              1     10   26   26 |  12.0  12 1.0 (1) 13.0 (13)     0   0    0     0 |   9.0   9 1.0 (1) 16.0 (16)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 5 gained, 10 lost, 5 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampcool6_wood_core_01 #1 orange at [0, 168, 78, 309]: off -> found
  + 4A8B_lampmid6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampwarm3_wood_core_01 #1 orange at [0, 168, 78, 309]: off -> found
  + 4A8B_window_abpwhite_occlx_10 #1 orange at [99, 118, 148, 168]: missed -> found
  - 4A8B_window_light_cluster_01 #1 orange at [313, 115, 356, 164]: found -> missed
  - 4A8B_window_light_occl_02 #2 orange at [395, 114, 441, 158]: found -> missed
  - 4A8B_lampmid3_bathtile_close_01 #1 orange at [122, 242, 395, 480]: found -> missed
  - 4A8B_lampmid3_ottoman_close_01 #1 orange at [218, 232, 470, 480]: found -> missed
  - 4A8B_lampmid6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: found -> missed
  - 4A8B_lampmid6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: found -> off
  - 4A8B_overheaddim_palewood_clutter_01 #1 blue at [136, 118, 187, 169]: found -> missed
  - 4A8B_window_black_close_02 #3 orange at [154, 245, 426, 480]: found -> missed
  - 4A8B_window_black_cluster_01 #4 blue at [418, 129, 485, 203]: found -> missed
  - 4A8B_window_black_occl_04 #2 blue at [269, 156, 377, 273]: found -> missed
  ~ 4A8B_lampmid3_ottoman_clutter_01 #1 blue at [79, 146, 177, 241]: off -> missed
  ~ 4A8B_lampmid6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_lampwarm3_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_lampwarm6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> off
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 17 frame(s)
  4A8B_window_light_cluster_01: wrong color 0 -> 1; now [('orange', (344, 109, 383, 152))]
  4A8B_lampcool6_glass_occl_02: nothing 0 -> 1; now [('orange', (564, 100, 592, 133))]
  4A8B_lampcool6_ottoman_clutter_01: second 0 -> 1; now [('blue', (288, 104, 324, 143))]
  4A8B_lampmid3_bathtile_edge_01: nothing 1 -> 0
  4A8B_lampmid3_glass_clutter_01: second 0 -> 1; now [('orange', (534, 119, 583, 170))]
  4A8B_lampmid3_wood_close_01: wrong color 1 -> 0, nothing 0 -> 1; now [('orange', (320, 234, 445, 480))]
  4A8B_lampmid6_bathtile_edge_01: second 0 -> 1; now [('orange', (282, 104, 320, 147))]
  4A8B_lampmid6_bathtile_touch_01: nothing 1 -> 0
  4A8B_lampmid6_glass_clutter_01: second 0 -> 1, nothing 1 -> 0; now [('orange', (556, 118, 599, 169))]
  4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
  4A8B_lampmid6_wood_touch_02: nothing 0 -> 1; now [('orange', (193, 109, 225, 144))]
  4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_occl_02: nothing 0 -> 1; now [('blue', (325, 104, 360, 137))]
  4A8B_overheaddim_palewood_clutter_01: wrong color 0 -> 1; now [('orange', (139, 106, 183, 148))]
  4A8B_overheaddim_palewood_edge_01: nothing 0 -> 1; now [('orange', (341, 222, 545, 480))]
  4A8B_window_glass_clutter_01: second 0 -> 1; now [('orange', (548, 120, 597, 170))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [WORSE] found, the ordinary conditions together: 177.7 -> 172.1 of 219 placements (-5.6; counted per frame 384 -> 379 of 537). Better above +5.7,
      worse below -4.8.
  [WORSE] found, place by place: home_white -2.0 of 29 (margin 1.0, WORSE); home_wooddesk +0.4 of 21 (margin 1.0); home_bathtile -0.2 of 15 (margin
      1.0); home_ottoman -0.8 of 15 (margin 1.0); uc_palewood -1.0 of 15 (margin 1.0); abp_white +1.0 of 32 (margin 1.0); home_black -3.0 of 26 (margin
      1.0, WORSE).
  [within the noise] boxes that are not on their barrel: 3.7 -> 7.1 counted once per arrangement (+3.4; per frame: on nothing 10 -> 10, second box 1 ->
      6, wrong color 5 -> 5). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 0.0 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found over all places; found at home_white, home_black.
```
