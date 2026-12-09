# Judge: hog_today_H0 against today_H0: NO CLEAR DIFFERENCE

```
JUDGE: hog_today_H0 against today_H0

baseline  = today_H0 (stored boxes, wip/exp-r4-half @ 6339508), no verifier
candidate = today_H0 + the HOG verifier, fitted leave one place out
Frames: 231 ordinary train frames, 25 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 474 barrels when every light is
    counted. Test frames never opened. git b60eed1, 2026-12-09; 19 s in the detectors.
LEAVE ONE PLACE OUT: every place was scored by a candidate fitted on the other places only; the verdict rests on held-out results.

BY PLACE (the verdict is computed on these)
                                            |                     TODAY_H0                      |                   HOG_TODAY_H0
                    lights frames brls plcm | found raw  box off    missed wrong 2nd none empty | found raw  box off    missed wrong 2nd none empty
---------------------------------------------------------------------------------------------------------------------------------------------------
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)   0.0 (0)     0   0    1     1 |  15.0  15  1.0 (1)   0.0 (0)     0   0    1     1
campus_study             1     21   35   35 |  35.0  35  0.0 (0)   0.0 (0)     0   0    0     0 |  34.0  34  0.0 (0)   1.0 (1)     0   0    0     0
home_wooddesk            6     60  126   21 |  14.3  86 1.8 (11)  4.8 (29)     5   0    1     0 |  13.8  83 1.8 (11)  5.3 (32)     3   0    0     0
home_bathtile            4     28   60   15 |  14.8  59  0.2 (1)   0.0 (0)     1   1    0     0 |  14.8  59  0.2 (1)   0.0 (0)     1   1    0     0
home_glass               5     36   75   15 |  14.8  74  0.2 (1)   0.0 (0)     0   0    8     3 |  14.8  74  0.0 (0)   0.2 (1)     0   0    5     2
home_ottoman             4     28   60   15 |   9.5  38  0.5 (2)  5.0 (20)     0   0    1     0 |   9.2  37  0.5 (2)  5.2 (21)     0   0    1     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13  0.0 (0)   2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)   4.0 (4)     0   0    0     0
home_black               1     10   26   26 |   7.0   7  2.0 (2) 17.0 (17)     0   0    0     0 |   7.0   7  2.0 (2) 17.0 (17)     0   0    0     0
home_white               1     16   29   29 |  28.0  28  0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)   1.0 (1)     0   0    0     0
---------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     25    231  474  219 | 178.4 382 6.8 (19) 33.8 (73)     6   1   12     4 | 176.6 377 6.6 (18) 35.8 (79)     4   1    7     3
---------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                     TODAY_H0                     |                   HOG_TODAY_H0
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    1     1 |  15.0  15 1.0 (1)   0.0 (0)     0   0    1     1
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  34.0  34 0.0 (0)   1.0 (1)     0   0    0     0
lampcool3_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     0   0    0     0 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0
lampcool6_wood            1     10   21   21 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0 |  11.0  11 3.0 (3)   7.0 (7)     2   0    0     0
lampmid3_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid3_ottoman          1      7   15   15 |   2.0   2 1.0 (1) 12.0 (12)     0   0    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     1   0    0     0 |  14.0  14 1.0 (1)   6.0 (6)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0 |  14.0  14 1.0 (1)   0.0 (0)     0   0    0     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampmid6_ottoman          1      7   15   15 |  12.0  12 1.0 (1)   2.0 (2)     0   0    0     0 |  12.0  12 1.0 (1)   2.0 (2)     0   0    0     0
lampmid6_wood             1     10   21   21 |  16.0  16 3.0 (3)   2.0 (2)     0   0    1     0 |  16.0  16 3.0 (3)   2.0 (2)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  14.0  14 1.0 (1)   6.0 (6)     0   0    0     0 |  13.0  13 1.0 (1)   7.0 (7)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     1   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     1   0    0     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampwarm6_ottoman         1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    1     0 |  12.0  12 0.0 (0)   3.0 (3)     0   0    1     0
lampwarm6_wood            1     10   21   21 |  13.0  13 3.0 (3)   5.0 (5)     2   0    0     0 |  13.0  13 3.0 (3)   5.0 (5)     1   0    0     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    1     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |   7.0   7 2.0 (2) 17.0 (17)     0   0    0     0 |   7.0   7 2.0 (2) 17.0 (17)     0   0    0     0
window_glass              1      8   15   15 |  14.0  14 1.0 (1)   0.0 (0)     0   0    1     1 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     1
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 0 gained, 5 lost, 1 moved between 'box off' and 'missed' (counted per frame)
  - 4A8B_campus_light_held_01 #1 blue at [97, 332, 512, 479]: found -> missed
  - 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> missed
  - 4A8B_lampmid3_ottoman_close_01 #1 orange at [218, 232, 470, 480]: found -> missed
  - 4A8B_lampmid3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> missed
  - 4A8B_lampwarm3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> missed
  ~ 4A8B_window_glass_occl_02 #1 blue at [254, 114, 300, 163]: off -> missed

BOXES NOT ON THEIR BARREL that changed: 7 frame(s)
  4A8B_lampmid3_wood_close_01: wrong color 1 -> 0
  4A8B_lampmid6_wood_cluster_01: nothing 1 -> 0
  4A8B_lampwarm6_glass_clutter_01: nothing 1 -> 0
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 1 -> 0
  4A8B_lampwarm6_glass_occl_02: nothing 1 -> 0
  4A8B_lampwarm6_wood_cluster_01: wrong color 1 -> 0
  4A8B_overheaddim_palewood_core_01: nothing 1 -> 0

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 178.4 -> 176.6 of 219 placements (-1.8; counted per frame 382 -> 377 of 474). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: campus_study -1.0 of 35 (margin 1.0); home_wooddesk -0.5 of 21 (margin 1.0); home_ottoman -0.2 of 15 (margin
      1.0).
  [BETTER] boxes that are not on their barrel: 6.2 -> 4.1 counted once per arrangement (-2.1; per frame: on nothing 12 -> 7, second box 1 -> 1, wrong
      color 6 -> 4). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 2.4 -> 2.2 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
