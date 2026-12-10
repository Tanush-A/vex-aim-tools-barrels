# Judge: N10S1_hystB against N10S1: FAIL

```
JUDGE: N10S1_hystB against N10S1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 5ee9aaf, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                       N10S1                        |                    N10S1_HYSTB
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  1.0 (1)    0.0 (0)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    1     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     1   0    0     0
home_wooddesk            9     90  189   21 |  11.7 105  0.4 (4)   8.9 (80)     1   0    1     0 |  11.6 104  0.4 (4)   9.0 (81)     3   0    2     0
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1 |  14.8  59  0.0 (0)    0.2 (1)     1   0    4     1
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1 |  14.8  74  0.2 (1)    0.0 (0)     0   0   14     4
home_ottoman             4     28   60   15 |   9.2  37  0.2 (1)   5.5 (22)     0   2    0     0 |  10.2  41  0.5 (2)   4.2 (17)     0   1    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  21.0  21  2.0 (2)    3.0 (3)     0   0    0     0 |  19.0  19  3.0 (3)    4.0 (4)     0   1    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 189.2 413 4.9 (10) 24.9 (114)     1   2   10     2 | 188.4 415 7.1 (13) 23.5 (109)     5   2   21     5
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      N10S1                       |                   N10S1_HYSTB
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 1.0 (1)   0.0 (0)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    1     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     1   0    0     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0
lampcool3_wood            1     10   21   21 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0 |  17.0  17 1.0 (1)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  14.0  14 1.0 (1)   0.0 (0)     0   0    4     1
lampcool6_ottoman         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   1    0     0 |   5.0   5 1.0 (1)   9.0 (9)     0   1    0     0
lampmid3_wood             1     10   21   21 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     1   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     0   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     1   0    1     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     1   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0 |   9.0   9 1.0 (1)   5.0 (5)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  21.0  21 2.0 (2)   3.0 (3)     0   0    0     0 |  19.0  19 3.0 (3)   4.0 (4)     0   1    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 11 gained, 9 lost, 2 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_core_01 #4 blue at [334, 109, 368, 144]: off -> found
  + 4A8B_lampcool6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampmid3_bathtile_clutter_01 #1 blue at [73, 133, 152, 209]: off -> found
  + 4A8B_lampmid3_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: off -> found
  + 4A8B_lampmid3_ottoman_core_01 #1 blue at [77, 133, 155, 208]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #3 blue at [273, 113, 316, 160]: missed -> found
  + 4A8B_lampmid6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampwarm3_wood_cluster_01 #2 orange at [151, 129, 213, 194]: missed -> found
  + 4A8B_lampwarm6_wood_cluster_01 #4 orange at [270, 125, 322, 183]: missed -> found
  - 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> off
  - 4A8B_lampcool3_wood_occl_01 #1 blue at [212, 121, 256, 166]: found -> missed
  - 4A8B_lampcool6_glass_edge_01 #1 blue at [0, 145, 40, 237]: found -> off
  - 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: found -> missed
  - 4A8B_lampwarm3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: found -> missed
  - 4A8B_lampwarm6_ottoman_core_01 #2 orange at [155, 166, 280, 311]: found -> off
  - 4A8B_lampwarm6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: found -> missed
  - 4A8B_window_black_touch_02 #1 orange at [237, 135, 307, 213]: found -> off
  - 4A8B_window_black_touch_02 #2 orange at [304, 136, 384, 219]: found -> missed
  ~ 4A8B_window_light_cluster_01 #3 orange at [361, 117, 400, 163]: missed -> off
  ~ 4A8B_lampmid3_ottoman_core_01 #4 orange at [413, 126, 479, 190]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 17 frame(s)
  4A8B_campus_light_held_01: nothing 0 -> 1; now [('orange', (239, 132, 271, 480))]
  4A8B_both_abpgray_close_01: wrong color 0 -> 1; now [('blue', (231, 99, 246, 480))]
  4A8B_lampcool6_glass_occl_02: nothing 0 -> 2; now [('blue', (542, 105, 570, 141)), ('orange', (578, 120, 637, 173))]
  4A8B_lampmid3_glass_clutter_01: nothing 0 -> 1; now [('orange', (558, 117, 605, 171))]
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 119, 606, 168))]
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (562, 117, 612, 168))]
  4A8B_lampmid6_ottoman_clutter_01: second 1 -> 0
  4A8B_lampmid6_wood_close_01: wrong color 0 -> 1; now [('orange', (216, 212, 420, 324))]
  4A8B_lampwarm3_wood_cluster_01: nothing 0 -> 1; now [('blue', (66, 120, 118, 174))]
  4A8B_lampwarm3_wood_occl_02: wrong color 0 -> 1; now [('blue', (180, 108, 217, 149))]
  4A8B_lampwarm6_bathtile_touch_01: wrong color 0 -> 1; now [('orange', (201, 99, 227, 128)), ('orange', (393, 112, 443, 159))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (560, 118, 606, 167))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1; now [('orange', (560, 118, 606, 166))]
  4A8B_lampwarm6_wood_cluster_01: wrong color 0 -> 1; now [('orange', (207, 128, 272, 196))]
  4A8B_lampwarm6_wood_occl_01: wrong color 1 -> 0
  4A8B_window_black_clutter_02: second 0 -> 1; now [('orange', (549, 130, 615, 201))]
  4A8B_window_glass_occl_02: nothing 0 -> 2; now [('blue', (0, 336, 278, 480)), ('blue', (448, 312, 640, 480))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 189.2 -> 188.4 of 219 placements (-0.8; counted per frame 413 -> 415 of 537). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: home_wooddesk -0.1 of 21 (margin 1.0); home_bathtile +0.5 of 15 (margin 1.0); home_glass -0.2 of 15 (margin 1.0);
      home_ottoman +1.0 of 15 (margin 1.0); home_black -2.0 of 26 (margin 1.0, WORSE).
  [within the noise] boxes that are not on their barrel: 2.7 -> 7.9 counted once per arrangement (+5.1; per frame: on nothing 10 -> 21, second box 2 ->
      2, wrong color 1 -> 5). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 1.1 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_black.
```
