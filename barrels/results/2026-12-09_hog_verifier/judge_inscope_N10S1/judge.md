# Judge: hog_N10S1 against N10S1: FAIL

```
JUDGE: hog_N10S1 against N10S1

baseline  = N10S1 (stored boxes, wip/exp-r4-half @ 6339508), no verifier
candidate = N10S1 + the HOG verifier, fitted leave one place out
Frames: 231 ordinary train frames, 25 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 474 barrels when every light is
    counted. Test frames never opened. git b60eed1, 2026-12-09; 21 s in the detectors.
LEAVE ONE PLACE OUT: every place was scored by a candidate fitted on the other places only; the verdict rests on held-out results.

BY PLACE (the verdict is computed on these)
                                            |                       N10S1                       |                     HOG_N10S1
                    lights frames brls plcm | found raw  box off    missed wrong 2nd none empty | found raw  box off    missed wrong 2nd none empty
---------------------------------------------------------------------------------------------------------------------------------------------------
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)   0.0 (0)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)   0.0 (0)     0   0    0     0 |  34.0  34  0.0 (0)   1.0 (1)     0   0    0     0
home_wooddesk            6     60  126   21 |  17.3 104  0.7 (4)  3.0 (18)     1   0    1     0 |  16.2  97  0.7 (4)  4.2 (25)     0   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)   0.5 (2)     0   0    4     1 |  14.2  57  0.2 (1)   0.5 (2)     0   0    4     1
home_glass               5     36   75   15 |  15.0  75  0.0 (0)   0.0 (0)     0   0    5     1 |  15.0  75  0.0 (0)   0.0 (0)     0   0    3     1
home_ottoman             4     28   60   15 |   9.2  37  0.2 (1)  5.5 (22)     0   2    0     0 |   9.2  37  0.2 (1)  5.5 (22)     0   1    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13  0.0 (0)   2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)   4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  21.0  21  2.0 (2)   3.0 (3)     0   0    0     0 |  21.0  21  2.0 (2)   3.0 (3)     0   0    0     0
home_white               1     16   29   29 |  28.0  28  0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)   1.0 (1)     0   0    0     0
---------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     25    231  474  219 | 194.8 412 5.2 (10) 19.0 (52)     1   2   10     2 | 192.7 404 5.2 (10) 21.2 (60)     0   1    8     2
---------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                      N10S1                       |                    HOG_N10S1
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  34.0  34 0.0 (0)   1.0 (1)     0   0    0     0
lampcool3_wood            1     10   21   21 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0 |  17.0  17 1.0 (1)   3.0 (3)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_ottoman         1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampmid3_ottoman          1      7   15   15 |   1.0   1 1.0 (1) 13.0 (13)     0   1    0     0 |   1.0   1 1.0 (1) 13.0 (13)     0   0    0     0
lampmid3_wood             1     10   21   21 |  16.0  16 0.0 (0)   5.0 (5)     0   0    0     0 |  14.0  14 0.0 (0)   7.0 (7)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_ottoman          1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  15.0  15 1.0 (1)   5.0 (5)     0   0    0     0 |  14.0  14 1.0 (1)   6.0 (6)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampwarm6_ottoman         1      7   15   15 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0 |  10.0  10 0.0 (0)   5.0 (5)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  16.0  16 0.0 (0)   5.0 (5)     0   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  21.0  21 2.0 (2)   3.0 (3)     0   0    0     0 |  21.0  21 2.0 (2)   3.0 (3)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 0 gained, 8 lost (counted per frame)
  - 4A8B_campus_light_held_01 #1 blue at [97, 332, 512, 479]: found -> missed
  - 4A8B_lampcool3_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampcool6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampmid3_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampmid3_wood_touch_02 #1 orange at [170, 129, 232, 196]: found -> missed
  - 4A8B_lampmid6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampwarm3_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed
  - 4A8B_lampwarm6_wood_held_01 #1 blue at [97, 335, 514, 480]: found -> missed

BOXES NOT ON THEIR BARREL that changed: 4 frame(s)
  4A8B_lampmid3_ottoman_clutter_01: second 1 -> 0
  4A8B_lampwarm6_glass_clutter_01: nothing 1 -> 0
  4A8B_lampwarm6_wood_occl_01: wrong color 1 -> 0
  4A8B_window_glass_clutter_01: nothing 1 -> 0

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 194.8 -> 192.7 of 219 placements (-2.2; counted per frame 412 -> 404 of 474). Better above
      +5.7, worse below -4.8.
  [WORSE] found, place by place: campus_study -1.0 of 35 (margin 1.0); home_wooddesk -1.2 of 21 (margin 1.0, WORSE).
  [within the noise] boxes that are not on their barrel: 2.8 -> 2.0 counted once per arrangement (-0.8; per frame: on nothing 10 -> 8, second box 2 ->
      1, wrong color 1 -> 0). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 0.5 per arrangement (margin
      3.6).

VERDICT: FAIL. worse than the baseline by more than the noise in: found at home_wooddesk.
```
