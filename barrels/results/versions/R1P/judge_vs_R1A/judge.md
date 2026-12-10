# Judge: R1P against R1A: NO CLEAR DIFFERENCE

```
JUDGE: R1P against R1A

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 7a461be, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                        R1A                         |                        R1P
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  10.9  98  0.8 (7)   9.3 (84)     7   0    1     0 |  10.4  94  0.7 (6)   9.9 (89)     4   0    1     0
home_bathtile            4     28   60   15 |  14.5  58  0.0 (0)    0.5 (2)     0   1    5     0 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    6     1 |  15.0  75  0.0 (0)    0.0 (0)     0   0    3     0
home_ottoman             4     28   60   15 |   9.0  36  0.2 (1)   5.8 (23)     0   1    1     0 |   8.5  34  0.5 (2)   6.0 (24)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  16.0  16  1.0 (1)    9.0 (9)     0   0    0     0 |  17.0  17  3.0 (3)    6.0 (6)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 183.4 401 4.0 (11) 31.6 (125)     7   2   14     1 | 183.2 395 6.2 (13) 29.6 (129)     4   1    9     0
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                       R1A                        |                       R1P
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_wood            1     10   21   21 |  14.0  14 3.0 (3)   4.0 (4)     2   0    0     0 |  14.0  14 3.0 (3)   4.0 (4)     1   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    0     0 |  15.0  15 0.0 (0)   6.0 (6)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_ottoman          1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0 |  11.0  11 1.0 (1)   3.0 (3)     0   0    0     0
lampmid6_wood             1     10   21   21 |  18.0  18 1.0 (1)   2.0 (2)     1   0    1     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  14.0  14 2.0 (2)   5.0 (5)     0   0    0     0 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  16.0  16 1.0 (1)   4.0 (4)     3   0    0     0 |  16.0  16 1.0 (1)   4.0 (4)     2   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  16.0  16 1.0 (1)   9.0 (9)     0   0    0     0 |  17.0  17 3.0 (3)   6.0 (6)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 9 gained, 15 lost, 1 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_occl_04 #2 blue at [186, 150, 272, 243]: missed -> found
  + 4A8B_lampcool6_wood_occl_02 #2 blue at [182, 148, 267, 244]: missed -> found
  + 4A8B_lampcool6_wood_occl_04 #2 blue at [186, 150, 271, 243]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: missed -> found
  + 4A8B_lampmid6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> found
  + 4A8B_lampwarm6_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_window_black_close_02 #1 orange at [0, 132, 51, 207]: missed -> found
  + 4A8B_window_black_close_02 #2 blue at [5, 127, 74, 186]: missed -> found
  + 4A8B_window_black_held_01 #2 blue at [3, 127, 73, 189]: missed -> found
  - 4A8B_lampcool1_wood_close_01 #1 blue at [109, 239, 358, 480]: found -> missed
  - 4A8B_lampcool3_wood_occl_04 #1 orange at [181, 128, 238, 186]: found -> missed
  - 4A8B_lampcool6_wood_core_01 #4 blue at [334, 109, 368, 144]: found -> off
  - 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: found -> missed
  - 4A8B_lampmid3_ottoman_close_01 #1 orange at [218, 232, 470, 480]: found -> missed
  - 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: found -> missed
  - 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: found -> missed
  - 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: found -> missed
  - 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: found -> missed
  - 4A8B_lampmid6_ottoman_edge_01 #1 blue at [0, 141, 43, 229]: found -> off
  - 4A8B_lampmid6_wood_occl_04 #2 blue at [180, 150, 267, 243]: found -> missed
  - 4A8B_lampwarm3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: found -> missed
  - 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_window_black_occl_02 #2 orange at [271, 122, 327, 178]: found -> off
  - 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: found -> off
  ~ 4A8B_lampcool6_wood_occl_04 #1 orange at [182, 130, 241, 186]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 9 frame(s)
  4A8B_lampcool6_glass_clutter_01: nothing 1 -> 0
  4A8B_lampcool6_glass_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampcool6_wood_occl_02: wrong color 1 -> 0
  4A8B_lampmid6_bathtile_occl_02: nothing 1 -> 0
  4A8B_lampmid6_glass_occl_02: nothing 1 -> 0
  4A8B_lampmid6_ottoman_clutter_01: second 1 -> 0
  4A8B_lampmid6_wood_occl_01: wrong color 1 -> 0
  4A8B_lampwarm6_bathtile_touch_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_occl_01: wrong color 1 -> 0

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 183.4 -> 183.2 of 219 placements (-0.2; counted per frame 401 -> 395 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk -0.4 of 21 (margin 1.0); home_bathtile -0.2 of 15 (margin 1.0); home_ottoman -0.5 of 15
      (margin 1.0); home_black +1.0 of 26 (margin 1.0).
  [BETTER] boxes that are not on their barrel: 5.1 -> 3.4 counted once per arrangement (-1.7; per frame: on nothing 14 -> 9, second box 2 -> 1, wrong
      color 7 -> 4). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.2 -> 0.0 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
