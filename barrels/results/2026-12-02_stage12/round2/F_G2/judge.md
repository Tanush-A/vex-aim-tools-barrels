# Judge: F_G2 against today: NO CLEAR DIFFERENCE

```
JUDGE: F_G2 against today

baseline  = today's default (the adopted color model, DetConfig defaults, the stripe by contrast)
candidate = today + stage 12 Stage12Config(method='feat', region='all', v_min=25, clip=250, top_row=50, feat_offset=8.0, bright=0.5, min_ref_px=40,
    grid=(8, 4), min_cell_px=50, distinct=0.35, match=0.5, box_grow=0.1, flood_max=0.03, near_w=1.0, near_h=(0.5, 0.25), min_new_px=20,
    g_extent=False, extent=0.15, size_ratio=(0.7, 1.3), g_table=True, min_width_px=16.0, stripe_px=10, stripe_rows=(0.3, 0.7), g_trust=False,
    trust_px=150, hs_pct=(5.0, 95.0), hue_margin=3.0, s_margin=20.0, hue_move_max=10.0, s_floor_min=60.0)
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 52decd2, 2026-12-02; 48 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                       TODAY                        |                        F_G2
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |   8.8  79 1.1 (10) 11.1 (100)     5   0    1     0 |   9.2  83 1.2 (11)  10.6 (95)     7   0    2     0
home_bathtile            4     28   60   15 |  13.5  54  0.0 (0)    1.5 (6)     1   1    0     0 |  14.2  57  0.0 (0)    0.8 (3)     1   1    6     0
home_glass               5     36   75   15 |  14.8  74  0.2 (1)    0.0 (0)     0   0    3     0 |  14.8  74  0.2 (1)    0.0 (0)     0   0    4     0
home_ottoman             4     28   60   15 |   8.0  32  0.5 (2)   6.5 (26)     0   0    1     0 |   8.5  34  0.5 (2)   6.0 (24)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |   5.0   5  2.0 (2)  19.0 (19)     0   0    0     0 |   9.0   9  3.0 (3)  14.0 (14)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 168.1 362 5.8 (17) 45.1 (158)     6   1    6     0 | 173.8 375 6.9 (19) 38.3 (143)     8   1   14     0
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      TODAY                       |                       F_G2
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  15.0  15 0.0 (0)   6.0 (6)     0   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     1   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  12.0  12 3.0 (3)   6.0 (6)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   1    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    3     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   2.0   2 1.0 (1) 12.0 (12)     0   0    0     0
lampmid3_wood             1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     1   0    0     0 |  13.0  13 1.0 (1)   7.0 (7)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampmid6_ottoman          1      7   15   15 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0
lampmid6_wood             1     10   21   21 |  16.0  16 2.0 (2)   3.0 (3)     0   0    1     0 |  16.0  16 3.0 (3)   2.0 (2)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  12.0  12 1.0 (1)   8.0 (8)     0   0    0     0 |  13.0  13 1.0 (1)   7.0 (7)     1   0    0     0
lampwarm6_bathtile        1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     1   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     1   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |   9.0   9 0.0 (0)   6.0 (6)     0   0    1     0 |  10.0  10 0.0 (0)   5.0 (5)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0 |  13.0  13 3.0 (3)   5.0 (5)     2   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |   5.0   5 2.0 (2) 19.0 (19)     0   0    0     0 |   9.0   9 3.0 (3) 14.0 (14)     0   0    0     0
window_glass              1      8   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 13 gained, 0 lost, 2 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> found
  + 4A8B_lampcool6_wood_clutter_01 #2 orange at [236, 118, 280, 166]: missed -> found
  + 4A8B_lampmid3_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampmid3_ottoman_clutter_01 #3 orange at [313, 141, 401, 236]: missed -> found
  + 4A8B_lampmid3_wood_core_01 #4 blue at [334, 109, 368, 144]: missed -> found
  + 4A8B_lampmid6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampwarm3_wood_cluster_01 #2 orange at [151, 129, 213, 194]: missed -> found
  + 4A8B_lampwarm6_bathtile_edge_01 #1 blue at [0, 127, 31, 196]: missed -> found
  + 4A8B_lampwarm6_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_window_black_clutter_02 #1 blue at [0, 135, 73, 212]: missed -> found
  + 4A8B_window_black_far_01 #1 blue at [194, 115, 239, 160]: missed -> found
  + 4A8B_window_black_far_01 #4 blue at [508, 116, 565, 166]: missed -> found
  + 4A8B_window_black_touch_02 #2 orange at [304, 136, 384, 219]: missed -> found
  ~ 4A8B_lampmid6_wood_core_01 #1 orange at [0, 168, 78, 309]: missed -> off
  ~ 4A8B_window_black_far_01 #2 orange at [279, 112, 323, 157]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 8 frame(s)
  4A8B_lampcool3_wood_occl_02: wrong color 0 -> 1; now [('blue', (185, 103, 217, 138))]
  4A8B_lampcool6_bathtile_occl_02: nothing 0 -> 2; now [('orange', (522, 101, 551, 132)), ('orange', (535, 120, 576, 155))]
  4A8B_lampmid3_bathtile_edge_01: nothing 0 -> 2; now [('orange', (280, 98, 305, 127)), ('orange', (305, 99, 335, 128))]
  4A8B_lampmid3_bathtile_touch_01: nothing 0 -> 1; now [('orange', (292, 102, 320, 128))]
  4A8B_lampmid6_bathtile_touch_01: nothing 0 -> 1; now [('orange', (220, 104, 248, 132))]
  4A8B_lampmid6_glass_occl_02: nothing 0 -> 1; now [('orange', (560, 120, 610, 166))]
  4A8B_lampwarm3_wood_occl_02: wrong color 0 -> 1; now [('blue', (189, 106, 220, 146))]
  4A8B_lampwarm6_wood_occl_02: nothing 0 -> 1; now [('orange', (360, 94, 377, 113))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 168.1 -> 173.8 of 219 placements (+5.7; counted per frame 362 -> 375 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +0.4 of 21 (margin 1.0); home_bathtile +0.8 of 15 (margin 1.0); home_ottoman +0.5 of 15
      (margin 1.0); home_black +4.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 3.0 -> 5.1 counted once per arrangement (+2.0; per frame: on nothing 6 -> 14, second box 1 ->
      1, wrong color 6 -> 8). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 0.0 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
