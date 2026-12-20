# Judge: With-correction+table-far-colors-in-patches against With-correction: NO CLEAR DIFFERENCE

```
JUDGE: With-correction+table-far-colors-in-patches against With-correction

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 4c8f1a45, 2026-12-20; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                  WITH-CORRECTION                   |    WITH-CORRECTION+TABLE-FAR-COLORS-IN-PATCHES
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  12.1 109  0.4 (4)   8.4 (76)     1   0    1     0 |  12.1 109  0.6 (5)   8.3 (75)     1   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1
home_ottoman             4     28   60   15 |  11.2  45  0.2 (1)   3.5 (14)     0   2    0     0 |  11.2  45  0.2 (1)   3.5 (14)     0   2    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  28.0  28  0.0 (0)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  22.0  22  2.0 (2)    2.0 (2)     0   0    0     0 |  21.0  21  2.0 (2)    3.0 (3)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 192.6 426 4.9 (10) 21.4 (101)     1   2   10     2 | 192.6 426 4.1 (10) 22.3 (101)     1   2   10     2
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                 WITH-CORRECTION                  |   WITH-CORRECTION+TABLE-FAR-COLORS-IN-PATCHES
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0
lampcool3_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_ottoman         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampmid3_ottoman          1      7   15   15 |   2.0   2 1.0 (1) 12.0 (12)     0   1    0     0 |   2.0   2 1.0 (1) 12.0 (12)     0   1    0     0
lampmid3_wood             1     10   21   21 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0 |  18.0  18 1.0 (1)   2.0 (2)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_ottoman          1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  16.0  16 1.0 (1)   4.0 (4)     0   0    0     0 |  16.0  16 1.0 (1)   4.0 (4)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampwarm6_ottoman         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  28.0  28 0.0 (0)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  22.0  22 2.0 (2)   2.0 (2)     0   0    0     0 |  21.0  21 2.0 (2)   3.0 (3)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 3 gained, 3 lost (counted per frame)
  + 4A8B_lampcool3_wood_core_01 #4 blue at [334, 109, 368, 144]: off -> found
  + 4A8B_lampmid3_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_window_abpwhite_occlx_06 #1 orange at [133, 115, 181, 160]: off -> found
  - 4A8B_lampcool3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> off
  - 4A8B_lampmid3_wood_core_01 #1 orange at [0, 168, 78, 309]: found -> off
  - 4A8B_window_black_occl_04 #1 orange at [267, 129, 334, 193]: found -> missed

BOXES NOT ON THEIR BARREL that changed: 0 frame(s)

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 192.6 -> 192.6 of 219 placements (+0.0; counted per frame 426 -> 426 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: abp_white +1.0 of 32 (margin 1.0); home_black -1.0 of 26 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 2.7 -> 2.7 counted once per arrangement (+0.0; per frame: on nothing 10 -> 10, second box 2 ->
      2, wrong color 1 -> 1). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 0.5 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
