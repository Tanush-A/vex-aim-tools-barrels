# Judge: arm_A against today: FAIL

```
JUDGE: arm_A against today

baseline  = arm today: ContrastConfig defaults
candidate = arm A: ContrastConfig {'weak_min': 0.75}
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git d57d58a, 2026-12-02; 51 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                       TODAY                        |                       ARM_A
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    2     1
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    5     3
home_wooddesk            9     90  189   21 |   8.8  79 1.1 (10) 11.1 (100)     5   0    1     0 |   9.9  89 1.2 (11)   9.9 (89)     7   0    2     0
home_bathtile            4     28   60   15 |  13.5  54  0.0 (0)    1.5 (6)     1   1    0     0 |  14.8  59  0.2 (1)    0.0 (0)     1   1   14     4
home_glass               5     36   75   15 |  14.8  74  0.2 (1)    0.0 (0)     0   0    3     0 |  14.8  74  0.2 (1)    0.0 (0)     0   0   10     5
home_ottoman             4     28   60   15 |   8.0  32  0.5 (2)   6.5 (26)     0   0    1     0 |   9.5  38  0.5 (2)   5.0 (20)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    1     1
home_black               1     10   26   26 |   5.0   5  2.0 (2)  19.0 (19)     0   0    0     0 |   9.0   9  3.0 (3)  14.0 (14)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 168.1 362 5.8 (17) 45.1 (158)     6   1    6     0 | 175.9 387 7.2 (20) 35.9 (130)     8   1   36    14
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      TODAY                       |                      ARM_A
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    2     1
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    5     3
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  15.0  15 0.0 (0)   6.0 (6)     0   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    5     2
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  11.0  11 3.0 (3)   7.0 (7)     3   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    4     1
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     1   0    0     0 |  17.0  17 1.0 (1)   3.0 (3)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    3     1
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampmid6_ottoman          1      7   15   15 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0 |  12.0  12 1.0 (1)   2.0 (2)     0   0    0     0
lampmid6_wood             1     10   21   21 |  16.0  16 2.0 (2)   3.0 (3)     0   0    1     0 |  16.0  16 3.0 (3)   2.0 (2)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     1   0    0     0
lampwarm3_wood            1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     0   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     0   0    1     0
lampwarm6_bathtile        1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     1   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     1   0    2     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    5     2
lampwarm6_ottoman         1      7   15   15 |   9.0   9 0.0 (0)   6.0 (6)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    1     1
window_black              1     10   26   26 |   5.0   5 2.0 (2) 19.0 (19)     0   0    0     0 |   9.0   9 3.0 (3) 14.0 (14)     0   0    0     0
window_glass              1      8   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     1
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 25 gained, 0 lost, 3 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampcool6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampmid3_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid3_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: missed -> found
  + 4A8B_lampmid6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampwarm3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampwarm3_wood_clutter_01 #4 blue at [529, 123, 594, 184]: missed -> found
  + 4A8B_lampwarm3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampwarm6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampwarm6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampwarm6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_window_black_close_02 #1 orange at [0, 132, 51, 207]: missed -> found
  + 4A8B_window_black_cluster_01 #3 orange at [350, 128, 418, 199]: missed -> found
  + 4A8B_window_black_held_01 #1 orange at [0, 132, 48, 208]: missed -> found
  + 4A8B_window_black_held_01 #2 blue at [3, 127, 73, 189]: missed -> found
  ~ 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> off
  ~ 4A8B_lampmid6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> off
  ~ 4A8B_window_black_close_02 #2 blue at [5, 127, 74, 186]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 22 frame(s)
  4A8B_campus_light_clutter_02: nothing 0 -> 1; now [('blue', (394, 115, 437, 169))]
  4A8B_campus_light_neg_04 [empty frame, clean]: nothing 0 -> 1; now [('blue', (227, 112, 279, 164))]
  4A8B_both_abpgray_clutter_01: nothing 0 -> 1; now [('orange', (437, 114, 477, 156))]
  4A8B_both_abpgray_neg_02 [empty frame with clutter]: nothing 0 -> 3; now [('orange', (439, 114, 480, 156)), ('blue', (441, 101, 478, 143)), ('blue', (488, 103, 525, 140))]
  4A8B_both_abpgray_occl_02: nothing 0 -> 1; now [('blue', (498, 120, 562, 183))]
  4A8B_lampcool6_bathtile_clutter_01: nothing 0 -> 3; now [('blue', (216, 119, 285, 193)), ('orange', (226, 113, 270, 166)), ('orange', (531, 99, 565, 134))]
  4A8B_lampcool6_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (217, 119, 284, 192)), ('orange', (225, 112, 272, 167))]
  4A8B_lampcool6_wood_occl_04: wrong color 0 -> 1; now [('blue', (193, 108, 229, 160))]
  4A8B_lampmid3_bathtile_clutter_01: nothing 0 -> 2; now [('orange', (511, 101, 539, 133)), ('orange', (539, 99, 571, 136))]
  4A8B_lampmid3_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (533, 102, 569, 131))]
  4A8B_lampmid3_bathtile_occl_02: nothing 0 -> 1; now [('orange', (511, 99, 546, 133))]
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (600, 100, 635, 133))]
  4A8B_lampmid6_bathtile_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (528, 111, 581, 162))]
  4A8B_lampmid6_bathtile_occl_02: nothing 0 -> 2; now [('orange', (369, 102, 399, 132)), ('orange', (528, 109, 580, 161))]
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (626, 108, 640, 149))]
  4A8B_lampwarm1_wood_core_01: wrong color 0 -> 1; now [('blue', (0, 130, 76, 224))]
  4A8B_lampwarm3_wood_occl_01: nothing 0 -> 1; now [('orange', (112, 141, 209, 235))]
  4A8B_lampwarm6_bathtile_occl_02: nothing 0 -> 2; now [('orange', (301, 101, 330, 133)), ('orange', (326, 98, 346, 120))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (556, 112, 598, 145)), ('orange', (587, 124, 636, 167))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 2; now [('orange', (566, 101, 595, 133)), ('orange', (572, 94, 594, 118))]
  4A8B_window_abpwhite_occlx_15 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (377, 113, 438, 172))]
  4A8B_window_glass_occlx_16 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (338, 103, 373, 138))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [BETTER] found, the ordinary conditions together: 168.1 -> 175.9 of 219 placements (+7.9; counted per frame 362 -> 387 of 537). Better above +5.7,
      worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +1.1 of 21 (margin 1.0); home_bathtile +1.2 of 15 (margin 1.0); home_ottoman +1.5 of 15
      (margin 1.0); home_black +4.0 of 26 (margin 1.0).
  [WORSE] boxes that are not on their barrel: 3.0 -> 17.0 counted once per arrangement (+14.0; per frame: on nothing 6 -> 36, second box 1 -> 1, wrong
      color 6 -> 8). Worse above +6.2, better below -1.6.
  [WORSE] boxes on empty frames: on clean ones 0 -> 1 (margin 0: none is allowed); on ones with clutter 0.0 -> 6.8 per arrangement (margin 3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: boxes that are not on their barrel; boxes on empty frames.
```
