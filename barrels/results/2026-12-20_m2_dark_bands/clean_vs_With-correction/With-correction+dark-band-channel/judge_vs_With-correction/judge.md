# Judge: With-correction+dark-band-channel against With-correction: NO CLEAR DIFFERENCE

```
JUDGE: With-correction+dark-band-channel against With-correction

baseline  =
candidate =
Frames: 261 ordinary train frames, 28 conditions at 10 places: 219 placements (physical barrels) in 111 arrangements, 537 barrels when every light is
    counted. Test frames never opened. git 22f4a08c, 2026-12-20; 0 s in the detectors.

BY PLACE (the verdict is computed on these)
                                            |                  WITH-CORRECTION                   |         WITH-CORRECTION+DARK-BAND-CHANNEL
                    lights frames brls plcm | found raw  box off     missed wrong 2nd none empty | found raw  box off     missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------
home_white               1     16   29   29 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0 |  28.0  28  0.0 (0)    1.0 (1)     0   0    0     0
campus_study             1     21   35   35 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0 |  35.0  35  0.0 (0)    0.0 (0)     0   0    0     0
abp_gray                 1      8   16   16 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0 |  15.0  15  1.0 (1)    0.0 (0)     0   0    0     0
home_wooddesk            9     90  189   21 |  12.1 109  0.4 (4)   8.4 (76)     1   0    1     0 |  12.2 110  0.4 (4)   8.3 (75)     4   0    1     0
home_bathtile            4     28   60   15 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1 |  14.2  57  0.2 (1)    0.5 (2)     0   0    4     1
home_glass               5     36   75   15 |  15.0  75  0.0 (0)    0.0 (0)     0   0    5     1 |  15.0  75  0.0 (0)    0.0 (0)     0   0   13     3
home_ottoman             4     28   60   15 |  11.2  45  0.2 (1)   3.5 (14)     0   2    0     0 |  12.8  51  0.8 (3)    1.5 (6)     0   2    0     0
uc_palewood              1      7   15   15 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0 |  13.0  13  0.0 (0)    2.0 (2)     0   0    0     0
abp_white                1     17   32   32 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0 |  27.0  27  1.0 (1)    4.0 (4)     0   0    0     0
home_black               1     10   26   26 |  22.0  22  2.0 (2)    2.0 (2)     0   0    0     0 |  22.0  22  2.0 (2)    2.0 (2)     0   0    0     0
-----------------------------------------------------------------------------------------------------------------------------------------------------
all ordinary places     28    261  537  219 | 192.6 426 4.9 (10) 21.4 (101)     1   2   10     2 | 194.2 433 5.4 (12)  19.3 (92)     4   2   18     4
-----------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each)
                                             |                 WITH-CORRECTION                  |        WITH-CORRECTION+DARK-BAND-CHANNEL
                     lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------
window_light              1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0
campus_light              1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0
both_abpgray              1      8   16   16 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0 |  15.0  15 1.0 (1)   0.0 (0)     0   0    0     0
lampcool1_wood            1     10   21   21 |   1.0   1 0.0 (0) 20.0 (20)     0   0    0     0 |   2.0   2 0.0 (0) 19.0 (19)     2   0    0     0
lampcool3_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampcool6_bathtile        1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1
lampcool6_ottoman         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0
lampcool6_wood            1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampmid1_wood             1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     1   0    0     0
lampmid3_bathtile         1      7   15   15 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
lampmid3_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     1
lampmid3_ottoman          1      7   15   15 |   2.0   2 1.0 (1) 12.0 (12)     0   1    0     0 |   7.0   7 3.0 (3)   5.0 (5)     0   1    0     0
lampmid3_wood             1     10   21   21 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0 |  18.0  18 0.0 (0)   3.0 (3)     0   0    0     0
lampmid6_bathtile         1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
lampmid6_glass            1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    3     0
lampmid6_ottoman          1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0 |  15.0  15 0.0 (0)   0.0 (0)     0   1    0     0
lampmid6_wood             1     10   21   21 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0 |  19.0  19 1.0 (1)   1.0 (1)     0   0    0     0
lampwarm1_wood            1     10   21   21 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0 |   0.0   0 0.0 (0) 21.0 (21)     0   0    0     0
lampwarm3_wood            1     10   21   21 |  16.0  16 1.0 (1)   4.0 (4)     0   0    0     0 |  16.0  16 1.0 (1)   4.0 (4)     0   0    0     0
lampwarm6_bathtile        1      7   15   15 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    1     0
lampwarm6_glass           1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    4     1
lampwarm6_ottoman         1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  14.0  14 0.0 (0)   1.0 (1)     0   0    0     0
lampwarm6_wood            1     10   21   21 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0 |  17.0  17 0.0 (0)   4.0 (4)     1   0    1     0
overheaddim_palewood      1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0
window_abpwhite           1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0
window_black              1     10   26   26 |  22.0  22 2.0 (2)   2.0 (2)     0   0    0     0 |  22.0  22 2.0 (2)   2.0 (2)     0   0    0     0
window_glass              1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0
--------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).

BARRELS THAT CHANGED on the ordinary conditions: 7 gained, 0 lost, 2 moved between 'box off' and 'missed' (counted per frame)
  + 4A8B_lampcool1_wood_occl_02 #1 orange at [175, 117, 218, 162]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #1 blue at [77, 133, 155, 208]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #2 orange at [155, 166, 280, 311]: missed -> found
  + 4A8B_lampmid3_ottoman_core_01 #3 blue at [273, 113, 316, 160]: missed -> found
  + 4A8B_lampmid3_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  + 4A8B_lampmid3_ottoman_touch_01 #2 blue at [262, 129, 325, 198]: missed -> found
  + 4A8B_lampwarm6_ottoman_touch_01 #1 blue at [198, 129, 262, 198]: missed -> found
  ~ 4A8B_lampmid3_ottoman_core_01 #4 orange at [413, 126, 479, 190]: missed -> off
  ~ 4A8B_lampmid3_ottoman_touch_01 #3 orange at [324, 128, 389, 199]: missed -> off

BOXES NOT ON THEIR BARREL that changed: 10 frame(s)
  4A8B_lampcool1_wood_clutter_01: wrong color 0 -> 1; now [('blue', (63, 122, 134, 195))]
  4A8B_lampcool1_wood_occl_02: wrong color 0 -> 1; now [('blue', (184, 104, 215, 145))]
  4A8B_lampmid1_wood_clutter_01: wrong color 0 -> 1; now [('blue', (57, 124, 132, 201))]
  4A8B_lampmid3_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('blue', (585, 108, 623, 149))]
  4A8B_lampmid3_glass_occl_02: nothing 0 -> 2; now [('orange', (567, 103, 604, 135)), ('orange', (598, 104, 626, 140))]
  4A8B_lampmid6_glass_clutter_01: nothing 1 -> 2; now [('orange', (557, 117, 604, 171)), ('orange', (587, 104, 624, 140))]
  4A8B_lampmid6_glass_occl_02: nothing 0 -> 1; now [('orange', (585, 104, 625, 140))]
  4A8B_lampwarm6_glass_clutter_01: nothing 1 -> 2; now [('orange', (558, 118, 605, 171)), ('orange', (588, 104, 625, 140))]
  4A8B_lampwarm6_glass_neg_02 [empty frame with clutter]: nothing 0 -> 1; now [('orange', (584, 102, 623, 138))]
  4A8B_lampwarm6_glass_occl_02: nothing 0 -> 1; now [('orange', (588, 104, 627, 140))]

THE CLAUSES (margins: margins.json, made 2026-12-01 at git 30ae402)
  [within the noise] found, the ordinary conditions together: 192.6 -> 194.2 of 219 placements (+1.6; counted per frame 426 -> 433 of 537). Better above
      +5.7, worse below -4.8.
  [within the noise] found, place by place: home_wooddesk +0.1 of 21 (margin 1.0); home_ottoman +1.5 of 15 (margin 1.0).
  [within the noise] boxes that are not on their barrel: 2.7 -> 4.7 counted once per arrangement (+1.9; per frame: on nothing 10 -> 18, second box 2 ->
      2, wrong color 1 -> 4). Worse above +6.2, better below -1.6.
  [within the noise] boxes on empty frames: on clean ones 0 -> 0 (margin 0: none is allowed); on ones with clutter 0.5 -> 0.9 per arrangement (margin
      3.6).

VERDICT: NO CLEAR DIFFERENCE. no count moved by more than a change that means nothing moves it.
```
