# Judge: R1AW against R1A0: NO CLEAR DIFFERENCE

```
JUDGE: R1AW against R1A0

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 7a461be, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                        R1A0                        |                        R1AW
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  10.0  90  0.8 (7)  10.2 (92)     5   0    1     0 |  11.1 100  0.8 (7)   9.1 (82)    15   0    3     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    7     0 |  14.5  58  0.0 (0)    0.5 (2)     0   1    5     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    7     3 |  15.0  75  0.0 (0)    0.0 (0)     0   0    7     2
home_ottoman             4     28   60   15 |   9.2  37  0.2 (1)   5.5 (22)     0   0    1     0 |  10.2  41  0.2 (1)   4.5 (18)     0   1    1     0
uc_palewood              1      7   15   15 |  13.0  13  1.0 (1)    1.0 (1)     0   0    2     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  14.0  14  1.0 (1)  11.0 (11)     0   0    0     0 |  16.0  16  1.0 (1)    9.0 (9)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 180.5 391 5.0 (12) 33.5 (134)     5   1   18     3 | 184.9 408 4.0 (11) 30.1 (118)    15   2   17     2
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                       R1A0                       |                       R1AW
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     3   0    2     0
lampcool3_wood            1     10   21   21 |  19.0  19 0.0 (0)   2.0 (2)     0   0    0     0 |  19.0  19 0.0 (0)   2.0 (2)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_ottoman         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_wood            1     10   21   21 |  12.0  12 3.0 (3)   6.0 (6)     2   0    0     0 |  14.0  14 3.0 (3)   4.0 (4)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     2   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    4     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   2.0   2 1.0 (1) 12.0 (12)     0   0    0     0 |   4.0   4 1.0 (1) 10.0 (10)     0   0    0     0
lampmid3_wood             1     10   21   21 |  14.0  14 0.0 (0)   7.0 (7)     1   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  18.0  18 1.0 (1)   2.0 (2)     1   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     3   0    0     0
lampwarm3_wood            1     10   21   21 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |  17.0  17 1.0 (1)   3.0 (3)     3   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    2     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  14.0  14 1.0 (1) 11.0 (11)     0   0    0     0 |  16.0  16 1.0 (1)   9.0 (9)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     1
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 19 gained, 2 lost, 1 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool1_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_lampcool6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> found
  + 4A8B_lampmid1_wood_cluster_01 #4 orange at [270, 125, 322, 183]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #1 blue at [77, 133, 155, 208]: missed -> found
  + 4A8B_lampmid3_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampmid3_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: missed -> found
  + 4A8B_lampmid6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampwarm6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_window_black_occl_02 #1 blue at [269, 156, 378, 273]: missed -> found
  + 4A8B_window_black_occl_02 #2 orange at [271, 122, 327, 178]: missed -> found
  - 4A8B_lampcool6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: found -> missed
  - 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: found -> missed
  ~ 4A8B_overheaddim_palewood_edge_01 #1 blue at [0, 131, 35, 199]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 21 frame(s)
  4A8B_lampcool1_wood_clutter_01: wrong color 0 -> 2, nothing 0 -> 2; now [('blue', (58, 123, 131, 197)), ('blue', (247, 105, 286, 141)), ('orange', (251, 98, 277, 128)), ('blue', (260, 99, 287, 128))]
  4A8B_lampcool1_wood_occl_02: wrong color 0 -> 1; now [('blue', (177, 104, 216, 144))]
  4A8B_lampcool6_glass_clutter_01: nothing 0 -> 1; now [('orange', (564, 119, 612, 167))]
  4A8B_lampmid1_wood_cluster_01: wrong color 0 -> 1; now [('blue', (160, 112, 200, 162))]
  4A8B_lampmid1_wood_clutter_01: wrong color 0 -> 1; now [('blue', (59, 124, 134, 199))]
  4A8B_lampmid3_bathtile_core_01: nothing 1 -> 0; now [('orange', (218, 104, 256, 145))]
  4A8B_lampmid3_bathtile_edge_01: nothing 2 -> 1; now [('orange', (245, 99, 267, 127))]
  4A8B_lampmid3_bathtile_touch_01: nothing 1 -> 0
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampmid6_bathtile_occl_02: nothing 0 -> 1; now [('orange', (529, 114, 579, 160))]
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampmid6_ottoman_clutter_01: second 0 -> 1; now [('blue', (294, 104, 321, 135))]
  4A8B_lampmid6_wood_occl_01: wrong color 0 -> 1; now [('orange', (219, 106, 250, 144))]
  4A8B_lampwarm1_wood_clutter_01: wrong color 0 -> 1; now [('blue', (63, 124, 138, 202))]
  4A8B_lampwarm1_wood_core_01: wrong color 0 -> 1; now [('blue', (0, 133, 60, 225))]
  4A8B_lampwarm1_wood_occl_02: wrong color 0 -> 1; now [('blue', (177, 104, 216, 145))]
  4A8B_lampwarm6_bathtile_core_01: nothing 1 -> 0
  4A8B_lampwarm6_bathtile_touch_01: nothing 0 -> 1; now [('orange', (193, 99, 224, 128))]
  4A8B_lampwarm6_wood_occl_01: wrong color 0 -> 1; now [('orange', (217, 111, 264, 156))]
  4A8B_overheaddim_palewood_clutter_01: nothing 1 -> 0
  4A8B_window_glass_occlx_16 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (388, 106, 431, 145))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 180.5 -> 184.9 of 219 placements (+4.4; counted per frame 391 -> 408 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +1.1 of 21 (margin 1.0); home_bathtile +0.2 of 15 (margin 1.0); home_ottoman +1.0 of 15
      (margin 1.0); home_black +2.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 6.3 -> 7.2 counted once per arrangement (+0.9; per frame: on nothing 18 -> 17, second box 1 ->
      2, wrong color 5 -> 15). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.6 -> 1.2 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
