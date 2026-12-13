# Judge: N10S1_low against N10S1: FAIL

```
JUDGE: N10S1_low against N10S1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 2194f750, 2026-12-13; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                       N10S1                        |                     N10S1_LOW
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  16.0  16  0.0 (0)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  11.7 105  0.4 (4)   8.9 (80)     1   0    1     0 |  12.1 109  0.2 (2)   8.7 (78)     1   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1 |  14.2  57  0.2 (1)    0.5 (2)     0   0    3     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1 |  13.8  69  1.2 (6)    0.0 (0)     0   0    5     0
home_ottoman             4     28   60   15 |   9.2  37  0.2 (1)   5.5 (22)     0   2    0     0 |   9.5  38  0.0 (0)   5.5 (22)     0   1    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  21.0  21  2.0 (2)    3.0 (3)     0   0    0     0 |  22.0  22  2.0 (2)    2.0 (2)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 189.2 413 4.9 (10) 24.9 (114)     1   2   10     2 | 190.7 414 4.7 (12) 23.7 (111)     1   1    9     0
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      N10S1                       |                    N10S1_LOW
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  16.0  16 0.0 (0)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0
lampcool3_wood            1     10   21   21 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  14.0  14 1.0 (1)   0.0 (0)     0   0    2     0
lampcool6_ottoman         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  20.0  20 0.0 (0)   1.0 (1)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  13.0  13 2.0 (2)   0.0 (0)     0   0    0     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   1    0     0 |   2.0   2 0.0 (0) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     0
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  20.0  20 1.0 (1)   0.0 (0)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     0   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  18.0  18 0.0 (0)   3.0 (3)     1   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  21.0  21 2.0 (2)   3.0 (3)     0   0    0     0 |  22.0  22 2.0 (2)   2.0 (2)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 7 gained, 6 lost, 1 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_both_abpgray_edge_01 #2 blue at [588, 150, 640, 260]: off -> found
  + 4A8B_lampcool6_wood_core_01 #1 orange at [0, 168, 78, 309]: off -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: off -> found
  + 4A8B_lampmid6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampwarm3_wood_core_01 #1 orange at [0, 168, 78, 309]: off -> found
  + 4A8B_lampwarm6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: off -> found
  - 4A8B_lampcool6_glass_core_01 #1 orange at [143, 112, 182, 152]: found -> off
  - 4A8B_lampmid3_glass_clutter_01 #4 orange at [520, 118, 579, 169]: found -> off
  - 4A8B_lampmid3_glass_core_01 #1 orange at [143, 112, 182, 152]: found -> off
  - 4A8B_lampmid6_glass_core_01 #1 orange at [143, 112, 182, 152]: found -> off
  - 4A8B_lampwarm6_glass_core_01 #1 orange at [143, 112, 182, 152]: found -> off
  - 4A8B_window_glass_core_01 #1 orange at [143, 112, 182, 152]: found -> off
  ~ 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 4 frame(s)
  4A8B_lampcool6_bathtile_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampcool6_glass_clutter_01: nothing 1 -> 2; now [('blue', (576, 135, 640, 210)), ('orange', (576, 120, 636, 179))]
  4A8B_lampcool6_glass_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampmid3_ottoman_clutter_01: second 1 -> 0

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 189.2 -> 190.7 of 219 placements (+1.5; counted per frame 413 -> 414 of 537). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: abp_gray +1.0 of 16 (margin 1.0); home_wooddesk +0.4 of 21 (margin 1.0); home_glass -1.2 of 15 (margin 1.0, WORSE);
      home_ottoman +0.2 of 15 (margin 1.0); home_black +1.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 2.7 -> 2.2 counted once per arrangement (-0.5; per frame: on nothing 10 -> 9, second box 2 ->
      1, wrong color 1 -> 1). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 0.0 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_glass.
```
