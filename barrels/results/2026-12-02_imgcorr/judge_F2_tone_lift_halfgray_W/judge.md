# Judge: F2_tone_lift_halfgray:W against baseline: FAIL

```
JUDGE: F2_tone_lift_halfgray:W against baseline

baseline  = today's default (the adopted color model, DetConfig defaults, the stripe by contrast)
candidate = F2_tone_lift_halfgray, mode W (whole pipeline sees the corrected picture)
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git d137a63, 2026-12-02; 76 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                      BASELINE                      |              F2_TONE_LIFT_HALFGRAY:W
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  14.0  14  2.0 (2)    0.0 (0)     0   0    3     2
home_wooddesk            9     90  189   21 |   8.8  79 1.1 (10) 11.1 (100)     5   0    1     0 |  10.3  93  0.6 (5)  10.1 (91)     2   0    2     0
home_bathtile            4     28   60   15 |  13.5  54  0.0 (0)    1.5 (6)     1   1    0     0 |  12.8  51  1.5 (6)    0.8 (3)     1   1    1     0
home_glass               5     36   75   15 |  14.8  74  0.2 (1)    0.0 (0)     0   0    3     0 |  15.0  75  0.0 (0)    0.0 (0)     0   0   18    10
home_ottoman             4     28   60   15 |   8.0  32  0.5 (2)   6.5 (26)     0   0    1     0 |   9.0  36  1.0 (4)   5.0 (20)     0   0    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  14.0  14  1.0 (1)    0.0 (0)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |   5.0   5  2.0 (2)  19.0 (19)     0   0    0     0 |   7.0   7  2.0 (2)  17.0 (17)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 168.1 362 5.8 (17) 45.1 (158)     6   1    6     0 | 172.1 380 9.1 (21) 37.9 (136)     3   1   24    12
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                     BASELINE                     |             F2_TONE_LIFT_HALFGRAY:W
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  14.0  14 2.0 (2)   0.0 (0)     0   0    3     2
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0
lampcool3_wood            1     10   21   21 |  15.0  15 0.0 (0)   6.0 (6)     0   0    0     0 |  15.0  15 2.0 (2)   4.0 (4)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     2
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     2   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0 |  11.0  11 2.0 (2)   2.0 (2)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     2
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   2.0   2 0.0 (0) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     1   0    0     0 |  14.0  14 1.0 (1)   6.0 (6)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    4     2
lampmid6_ottoman          1      7   15   15 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0 |  11.0  11 2.0 (2)   2.0 (2)     0   0    0     0
lampmid6_wood             1     10   21   21 |  16.0  16 2.0 (2)   3.0 (3)     0   0    1     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     0   0    0     0 |  12.0  12 0.0 (0)   9.0 (9)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     1   0    0     0 |  10.0  10 4.0 (4)   1.0 (1)     1   1    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    5     3
lampwarm6_ottoman         1      7   15   15 |   9.0   9 0.0 (0)   6.0 (6)     0   0    1     0 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     0   0    2     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |   5.0   5 2.0 (2) 19.0 (19)     0   0    0     0 |   7.0   7 2.0 (2) 17.0 (17)     0   0    0     0
window_glass              1      8   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 41 gained, 23 lost, 6 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool1_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_lampcool3_wood_clutter_01 #3 blue at [377, 111, 410, 146]: missed -> found
  + 4A8B_lampcool3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool3_wood_occl_04 #2 blue at [186, 150, 272, 243]: missed -> found
  + 4A8B_lampcool6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampcool6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampcool6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: missed -> found
  + 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampcool6_wood_core_01 #1 orange at [0, 168, 78, 309]: off -> found
  + 4A8B_lampcool6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampcool6_wood_occl_02 #2 blue at [182, 148, 267, 244]: missed -> found
  + 4A8B_lampcool6_wood_occl_04 #2 blue at [186, 150, 271, 243]: missed -> found
  + 4A8B_lampcool6_wood_touch_02 #1 orange at [170, 129, 232, 196]: missed -> found
  + 4A8B_lampcool6_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #1 blue at [79, 146, 177, 241]: off -> found
  + 4A8B_lampmid3_ottoman_core_01 #1 blue at [77, 133, 155, 208]: missed -> found
  + 4A8B_lampmid3_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid3_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid3_wood_touch_02 #1 orange at [170, 129, 232, 196]: off -> found
  + 4A8B_lampmid6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid6_bathtile_occl_02 #1 orange at [346, 107, 376, 137]: missed -> found
  + 4A8B_lampmid6_ottoman_occl_02 #1 orange at [225, 125, 286, 192]: missed -> found
  + 4A8B_lampmid6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampmid6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampmid6_wood_touch_02 #1 orange at [170, 129, 232, 196]: off -> found
  + 4A8B_lampwarm3_wood_occl_04 #1 orange at [178, 128, 238, 186]: missed -> found
  + 4A8B_lampwarm3_wood_touch_02 #2 orange at [230, 129, 289, 194]: off -> found
  + 4A8B_lampwarm6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampwarm6_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampwarm6_wood_close_01 #1 blue at [109, 239, 358, 480]: missed -> found
  + 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: missed -> found
  + 4A8B_lampwarm6_wood_occl_02 #1 orange at [175, 117, 218, 162]: off -> found
  + 4A8B_overheaddim_palewood_occl_02 #1 orange at [344, 115, 388, 162]: missed -> found
  + 4A8B_window_black_cluster_01 #4 blue at [418, 129, 485, 203]: missed -> found
  + 4A8B_window_black_clutter_02 #4 orange at [530, 144, 640, 247]: off -> found
  + 4A8B_window_black_occl_02 #1 blue at [269, 156, 378, 273]: missed -> found
  + 4A8B_window_black_occl_03 #1 blue at [270, 157, 376, 275]: missed -> found
  + 4A8B_window_glass_occl_02 #1 blue at [254, 114, 300, 163]: off -> found
  - 4A8B_both_abpgray_touch_01 #1 orange at [193, 124, 247, 181]: found -> off
  - 4A8B_lampcool3_wood_core_01 #4 blue at [334, 109, 368, 144]: found -> off
  - 4A8B_lampcool3_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> off
  - 4A8B_lampcool3_wood_occl_04 #1 orange at [181, 128, 238, 186]: found -> missed
  - 4A8B_lampcool6_ottoman_clutter_01 #2 blue at [288, 116, 333, 163]: found -> off
  - 4A8B_lampcool6_wood_occl_02 #1 orange at [175, 117, 218, 162]: found -> missed
  - 4A8B_lampmid3_bathtile_clutter_01 #1 blue at [73, 133, 152, 209]: found -> off
  - 4A8B_lampmid3_bathtile_clutter_01 #2 blue at [292, 111, 330, 152]: found -> off
  - 4A8B_lampmid3_ottoman_close_01 #1 orange at [218, 232, 470, 480]: found -> missed
  - 4A8B_lampmid3_wood_occl_02 #1 orange at [175, 117, 218, 162]: found -> missed
  - 4A8B_lampmid3_wood_occl_02 #2 blue at [182, 148, 267, 244]: found -> off
  - 4A8B_lampmid6_ottoman_clutter_01 #4 orange at [541, 129, 613, 202]: found -> off
  - 4A8B_lampwarm3_wood_occl_04 #2 blue at [180, 150, 267, 243]: found -> missed
  - 4A8B_lampwarm3_wood_touch_02 #1 orange at [170, 129, 232, 196]: found -> missed
  - 4A8B_lampwarm6_bathtile_clutter_01 #1 blue at [73, 133, 152, 209]: found -> off
  - 4A8B_lampwarm6_bathtile_clutter_01 #2 blue at [292, 111, 330, 152]: found -> off
  - 4A8B_lampwarm6_bathtile_core_01 #2 orange at [328, 106, 358, 138]: found -> off
  - 4A8B_lampwarm6_bathtile_touch_01 #1 orange at [285, 121, 337, 177]: found -> off
  - 4A8B_lampwarm6_ottoman_clutter_01 #4 orange at [541, 129, 613, 202]: found -> off
  - 4A8B_lampwarm6_ottoman_core_01 #3 blue at [273, 113, 316, 160]: found -> missed
  - 4A8B_lampwarm6_wood_core_01 #2 blue at [180, 130, 239, 195]: found -> missed
  - 4A8B_window_black_held_01 #3 orange at [90, 327, 521, 480]: found -> missed
  - 4A8B_window_black_touch_02 #1 orange at [237, 135, 307, 213]: found -> missed
  ~ 4A8B_lampcool6_wood_occl_01 #1 blue at [212, 121, 256, 166]: missed -> off
  ~ 4A8B_lampcool6_wood_occl_04 #1 orange at [182, 130, 241, 186]: off -> missed
  ~ 4A8B_lampmid6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_lampwarm6_wood_occl_04 #1 orange at [178, 128, 238, 186]: off -> missed
  ~ 4A8B_overheaddim_palewood_edge_01 #1 blue at [0, 131, 35, 199]: missed -> off
  ~ 4A8B_window_black_touch_02 #2 orange at [304, 136, 384, 219]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 28 frame(s)
  4A8B_both_abpgray_clutter_01: nothing 0 -> 1; now [('blue', (51, 107, 85, 144))]
  4A8B_both_abpgray_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('orange', (438, 114, 479, 156)), ('blue', (441, 101, 478, 143))]
  4A8B_lampcool6_bathtile_occl_02: nothing 0 -> 1; now [('orange', (531, 111, 576, 154))]
  4A8B_lampcool6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (540, 113, 584, 144)), ('orange', (560, 118, 611, 165))]
  4A8B_lampcool6_glass_occl_02: nothing 0 -> 1; now [('blue', (556, 112, 599, 145))]
  4A8B_lampcool6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampcool6_wood_occl_02: wrong color 1 -> 0
  4A8B_lampmid1_wood_cluster_01: wrong color 0 -> 1; now [('blue', (162, 110, 215, 167))]
  4A8B_lampmid1_wood_occl_02: wrong color 0 -> 1; now [('blue', (177, 102, 216, 145))]
  4A8B_lampmid3_bathtile_core_01: second 1 -> 0
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (488, 96, 518, 127)), ('blue', (556, 104, 598, 145))]
  4A8B_lampmid3_wood_close_01: wrong color 1 -> 0
  4A8B_lampmid6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 2; now [('blue', (508, 97, 534, 127)), ('blue', (558, 104, 598, 144))]
  4A8B_lampmid6_glass_occl_02: nothing 0 -> 1; now [('blue', (555, 111, 596, 145))]
  4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
  4A8B_lampwarm6_bathtile_clutter_01: second 0 -> 1; now [('blue', (48, 136, 123, 177))]
  4A8B_lampwarm6_bathtile_core_01: wrong color 1 -> 0
  4A8B_lampwarm6_bathtile_touch_01: wrong color 0 -> 1; now [('orange', (393, 111, 434, 155))]
  4A8B_lampwarm6_glass_clutter_01: nothing 1 -> 2; now [('blue', (496, 96, 517, 125)), ('orange', (555, 118, 605, 171))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 3; now [('blue', (487, 96, 512, 125)), ('blue', (512, 96, 537, 130)), ('orange', (580, 100, 619, 138))]
  4A8B_lampwarm6_ottoman_core_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_close_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0
  4A8B_lampwarm6_wood_clutter_01: nothing 0 -> 1; now [('blue', (369, 98, 392, 124))]
  4A8B_lampwarm6_wood_core_01: nothing 0 -> 1; now [('orange', (208, 117, 257, 173))]
  4A8B_overheaddim_palewood_core_01: nothing 1 -> 0
  4A8B_window_glass_clutter_01: nothing 0 -> 2; now [('orange', (555, 118, 605, 171)), ('orange', (568, 128, 632, 168))]
  4A8B_window_glass_occlx_16 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (370, 107, 414, 146))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 168.1 -> 172.1 of 219 placements (+4.0; counted per frame 362 -> 380 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: abp_gray -1.0 of 16 (margin 1.0); home_wooddesk +1.6 of 21 (margin 1.0); home_bathtile -0.8 of 15 (margin
      1.0); home_glass +0.2 of 15 (margin 1.0); home_ottoman +1.0 of 15 (margin 1.0); uc_palewood +1.0 of 15 (margin 1.0); home_black +2.0 of 26 (margin
      1.0).
  [within the noise] boxes that are not on their barrel: 3.0 -> 8.6 counted once per arrangement (+5.6; per frame: on nothing 6 -> 24, second box 1 ->
      1, wrong color 6 -> 3). Worse above +6.2, better below -1.6.
  [WORSE] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 4.8 per arrangement (margin 3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: boxes on empty frames.
```
