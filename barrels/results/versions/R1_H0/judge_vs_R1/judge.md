# Judge: R1_H0 against R1: NO CLEAR DIFFERENCE

```
JUDGE: R1_H0 against R1

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git b0b146b, 2026-12-09; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                         R1                         |                       R1_H0
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    1     1
home_wooddesk            9     90  189   21 |   9.7  87  0.8 (7)  10.6 (95)     5   0    1     0 |  10.1  91  0.9 (8)  10.0 (90)     5   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0 |  14.8  59  0.2 (1)    0.0 (0)     0   1    3     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0 |  15.0  75  0.0 (0)    0.0 (0)     0   0    8     3
home_ottoman             4     28   60   15 |   8.8  35  0.2 (1)   6.0 (24)     0   0    1     0 |  10.2  41  0.2 (1)   4.5 (18)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  12.0  12  1.0 (1)  13.0 (13)     0   0    0     0 |  14.0  14  1.0 (1)  11.0 (11)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 177.7 384 4.0 (11) 37.3 (142)     5   1   10     0 | 182.1 398 4.4 (13) 32.5 (126)     5   1   15     4
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                        R1                        |                      R1_H0
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    1     1
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    1     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   2.0   2 1.0 (1) 12.0 (12)     0   0    0     0
lampmid3_wood             1     10   21   21 |  14.0  14 0.0 (0)   7.0 (7)     1   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  17.0  17 2.0 (2)   2.0 (2)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  13.0  13 2.0 (2)   6.0 (6)     0   0    0     0 |  14.0  14 2.0 (2)   5.0 (5)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  12.0  12 1.0 (1) 13.0 (13)     0   0    0     0 |  14.0  14 1.0 (1) 11.0 (11)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     1
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 14 gained, 0 lost, 2 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampmid3_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: missed -> found
  + 4A8B_lampmid6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampwarm3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampwarm6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampwarm6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_window_black_cluster_01 #3 orange at [350, 128, 418, 199]: missed -> found
  + 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: missed -> found
  ~ 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> off
  ~ 4A8B_lampmid6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 5 frame(s)
  4A8B_both_abpgray_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (437, 102, 474, 141))]
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (548, 105, 582, 142))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (550, 106, 580, 146))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1; now [('blue', (541, 105, 575, 143))]
  4A8B_window_glass_occlx_16 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (331, 103, 369, 138))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 177.7 -> 182.1 of 219 placements (+4.4; counted per frame 384 -> 398 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +0.4 of 21 (margin 1.0); home_bathtile +0.5 of 15 (margin 1.0); home_ottoman +1.5 of 15
      (margin 1.0); home_black +2.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 3.7 -> 6.3 counted once per arrangement (+2.6; per frame: on nothing 10 -> 15, second box 1 ->
      1, wrong color 5 -> 5). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 2.4 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
