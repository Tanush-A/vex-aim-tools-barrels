# Judge: C2 against C1s: NO CLEAR DIFFERENCE

```
JUDGE: C2 against C1s

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 9e7f7e07, 2026-12-13; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                        C1S                         |                         C2
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  10.6  95  0.7 (6)   9.8 (88)     5   0    1     0 |  11.0  99  0.7 (6)   9.3 (84)     5   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.0 (0)    0.8 (3)     0   1    3     0 |  14.2  57  0.0 (0)    0.8 (3)     0   1    2     0
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0 |  15.0  75  0.0 (0)    0.0 (0)     0   0    4     0
home_ottoman             4     28   60   15 |  10.0  40  0.2 (1)   4.8 (19)     0   0    1     0 |  10.8  43  0.2 (1)   4.0 (16)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    1     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  17.0  17  1.0 (1)    8.0 (8)     0   0    0     0 |  18.0  18  1.0 (1)    7.0 (7)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 184.8 402 3.9 (10) 30.3 (125)     5   1   10     0 | 187.0 410 3.9 (10) 28.1 (117)     5   1    9     0
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                       C1S                        |                        C2
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampcool3_wood            1     10   21   21 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0 |  19.0  19 0.0 (0)   2.0 (2)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  13.0  13 2.0 (2)   6.0 (6)     2   0    0     0 |  16.0  16 2.0 (2)   3.0 (3)     2   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   1    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   1    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    0     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     0
lampmid6_ottoman          1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampmid6_wood             1     10   21   21 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0 |  17.0  17 1.0 (1)   3.0 (3)     0   0    1     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  15.0  15 2.0 (2)   4.0 (4)     0   0    0     0 |  15.0  15 2.0 (2)   4.0 (4)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0 |  15.0  15 1.0 (1)   5.0 (5)     2   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  17.0  17 1.0 (1)   8.0 (8)     0   0    0     0 |  18.0  18 1.0 (1)   7.0 (7)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 8 gained, 0 lost (counted per frame)
  + 4A8B_lampcool3_wood_occl_04 #2 blue at [186, 150, 272, 243]: missed -> found
  + 4A8B_lampcool6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampcool6_wood_cluster_01 #3 blue at [218, 125, 271, 182]: missed -> found
  + 4A8B_lampcool6_wood_occl_02 #2 blue at [182, 148, 267, 244]: missed -> found
  + 4A8B_lampcool6_wood_occl_04 #2 blue at [186, 150, 271, 243]: missed -> found
  + 4A8B_lampmid6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_lampwarm6_ottoman_close_01 #1 orange at [218, 232, 470, 480]: missed -> found
  + 4A8B_window_black_occl_04 #1 orange at [267, 129, 334, 193]: missed -> found

BOXES NOT ON THEIR BARREL that changed: 1 frame(s)
  4A8B_lampmid3_bathtile_edge_01: nothing 1 -> 0

THE CLAUSES (margins: margins.json, made 2026-12-09 at git fddb412)
  [within the noise] found, the ordinary conditions together: 184.8 -> 187.0 of 219 placements (+2.2; counted per frame 402 -> 410 of 537). Better above
      +5.4, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +0.4 of 21 (margin 1.0); home_ottoman +0.8 of 15 (margin 1.0); home_black +1.0 of 26 (margin
      1.0).
  [within the noise] boxes that are not on their barrel: 3.7 -> 3.5 counted once per arrangement (-0.2; per frame: on nothing 10 -> 9, second box 1 ->
      1, wrong color 5 -> 5). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.0 -> 0.0 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
