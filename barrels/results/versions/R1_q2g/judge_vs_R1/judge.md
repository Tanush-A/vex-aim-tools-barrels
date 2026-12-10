# Judge: R1_q2g against R1: FAIL

```
JUDGE: R1_q2g against R1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 81f81f4, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                         R1                         |                       R1_Q2G
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |   9.7  87  0.8 (7)  10.6 (95)     5   0    1     0 |   7.8  70  0.6 (5) 12.7 (114)     4   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0 |  12.0  48  0.0 (0)   3.0 (12)     0   1    3     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1
home_ottoman             4     28   60   15 |   8.8  35  0.2 (1)   6.0 (24)     0   0    1     0 |   8.8  35  0.2 (1)   6.0 (24)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  12.0  12  1.0 (1)  13.0 (13)     0   0    0     0 |  13.0  13  1.0 (1)  12.0 (12)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 177.7 384 4.0 (11) 37.3 (142)     5   1   10     0 | 174.5 359  3.8 (9) 40.7 (169)     4   1   11     1
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                        R1                        |                      R1_Q2G
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  14.0  14 0.0 (0)   7.0 (7)     1   0    0     0 |  12.0  12 0.0 (0)   9.0 (9)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  16.0  16 1.0 (1)   4.0 (4)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0 |  10.0  10 1.0 (1) 10.0 (10)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |   5.0   5 0.0 (0) 10.0 (10)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |   4.0   4 0.0 (0) 17.0 (17)     1   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  12.0  12 1.0 (1) 13.0 (13)     0   0    0     0 |  13.0  13 1.0 (1) 12.0 (12)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     1
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 1 gained, 26 lost, 2 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: missed -> found
  - 4A8B_lampmid3_wood_cluster_01 #3 blue at [218, 125, 271, 182]: found -> missed
  - 4A8B_lampmid3_wood_touch_02 #2 orange at [230, 129, 289, 194]: found -> missed
  - 4A8B_lampmid6_wood_clutter_01 #1 orange at [35, 154, 144, 259]: found -> missed
  - 4A8B_lampwarm3_wood_cluster_01 #3 blue at [218, 125, 271, 182]: found -> missed
  - 4A8B_lampwarm3_wood_clutter_01 #1 orange at [35, 154, 144, 259]: found -> missed
  - 4A8B_lampwarm3_wood_touch_02 #2 orange at [230, 129, 289, 194]: found -> missed
  - 4A8B_lampwarm6_bathtile_clutter_01 #2 blue at [292, 111, 330, 152]: found -> missed
  - 4A8B_lampwarm6_bathtile_clutter_01 #3 orange at [410, 108, 442, 141]: found -> missed
  - 4A8B_lampwarm6_bathtile_clutter_01 #4 orange at [495, 128, 565, 191]: found -> missed
  - 4A8B_lampwarm6_bathtile_core_01 #1 orange at [223, 115, 270, 165]: found -> missed
  - 4A8B_lampwarm6_bathtile_core_01 #2 orange at [328, 106, 358, 138]: found -> missed
  - 4A8B_lampwarm6_bathtile_core_01 #3 blue at [374, 140, 457, 226]: found -> missed
  - 4A8B_lampwarm6_bathtile_core_01 #4 blue at [475, 110, 513, 147]: found -> missed
  - 4A8B_lampwarm6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: found -> missed
  - 4A8B_lampwarm6_bathtile_edge_01 #2 orange at [279, 122, 331, 178]: found -> missed
  - 4A8B_lampwarm6_wood_cluster_01 #1 blue at [93, 125, 145, 176]: found -> missed
  - 4A8B_lampwarm6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: found -> missed
  - 4A8B_lampwarm6_wood_clutter_01 #1 orange at [35, 154, 144, 259]: found -> missed
  - 4A8B_lampwarm6_wood_clutter_01 #4 blue at [529, 123, 594, 184]: found -> missed
  - 4A8B_lampwarm6_wood_core_01 #2 blue at [180, 130, 239, 195]: found -> missed
  - 4A8B_lampwarm6_wood_core_01 #4 blue at [334, 109, 368, 144]: found -> missed
  - 4A8B_lampwarm6_wood_occl_02 #1 orange at [175, 117, 218, 162]: found -> missed
  - 4A8B_lampwarm6_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> missed
  - 4A8B_lampwarm6_wood_occl_04 #2 blue at [180, 150, 267, 243]: found -> missed
  - 4A8B_lampwarm6_wood_touch_02 #1 orange at [170, 129, 232, 196]: found -> missed
  - 4A8B_lampwarm6_wood_touch_02 #2 orange at [230, 129, 289, 194]: found -> missed
  ~ 4A8B_lampwarm3_wood_core_01 #1 orange at [0, 168, 78, 309]: off -> missed
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 2 frame(s)
  4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0
  4A8B_window_glass_occlx_16 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (386, 106, 428, 145))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 177.7 -> 174.5 of 219 placements (-3.1; counted per frame 384 -> 359 of 537). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: home_wooddesk -1.9 of 21 (margin 1.0, WORSE); home_bathtile -2.2 of 15 (margin 1.0, WORSE); home_black +1.0 of 26
      (margin 1.0).
  [within the noise] boxes that are not on their barrel: 3.7 -> 4.6 counted once per arrangement (+0.9; per frame: on nothing 10 -> 11, second box 1 ->
      1, wrong color 5 -> 4). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 1.0 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_wooddesk, home_bathtile.
```
