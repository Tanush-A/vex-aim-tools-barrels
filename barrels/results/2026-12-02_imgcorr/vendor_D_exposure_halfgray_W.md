# report.py --vendor --places; candidate = D_exposure_halfgray_W (pipeline.detect_frame patched in-process)

                                       |          CANDIDATE           |           BASELINE           |     DELTA (cand - base)      |      score      | negF
set/scenario                  frm brls | found miss false width   bot | found miss false width   bot | found miss false width   bot | cand base delta | c/b
-----------------------------------------------------------------------------------------------------------------------------------------------------------
  close                         1    1 |     1    0     0  1.00   0.0 |     1    0     0  1.12  12.0 |     .    .     . -0.12 -12.0 |                 |
  clutter                       1    4 |     4    0     0  0.96   3.5 |     4    0     0  1.08   2.0 |     .    .     . -0.12  +1.5 |                 |
  core                          1    4 |     4    0     0  0.92   1.5 |     4    0     0  1.13   3.5 |     .    .     . -0.21  -2.0 |                 |
  edge                          1    2 |     2    0     0  0.95   5.5 |     2    0     0  0.96   4.5 |     .    .     . -0.01  +1.0 |                 |
  held                          1    1 |     1    0     0  1.01   0.0 |     1    0     0  0.91   6.0 |     .    .     . +0.10  -6.0 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     1    0     0  0.96   1.0 |     1    0     0  0.96   1.0 |     .    .     .     .     . |                 |
  touch                         1    3 |     3    0     0  1.00   2.0 |     3    0     0  1.17   5.0 |     .    .     . -0.17  -3.0 |                 |
4A8B_both_abpgray all           8   16 |    16    0     0  0.97   2.0 |    16    0     0  1.09   3.0 |     .    .     . -0.12  -1.0 | 1.00 1.00     . | 0/0

  close                         1    1 |     1    0     0  0.97   0.0 |     1    0     0  1.10  16.0 |     .    .     . -0.13 -16.0 |                 |
  clutter                       1    4 |     4    0     0  0.97   0.0 |     3    1     0  1.16   1.0 |    +1   -1     . -0.20  -1.0 |                 |
  core                          1    4 |     4    0     0  0.94   1.0 |     4    0     0  1.24   3.0 |     .    .     . -0.30  -2.0 |                 |
  edge                          1    2 |     2    0     0  0.96   0.5 |     1    1     1  1.03   0.0 |    +1   -1    -1 -0.07  +0.5 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     1    0     0  1.07   0.0 |     0    1     0     -     - |    +1   -1     .     -     - |                 |
  touch                         1    3 |     3    0     0  1.00   2.0 |     2    1     1  1.18   3.5 |    +1   -1    -1 -0.18  -1.5 |                 |
4A8B_lampcool6_bathtile all     7   15 |    15    0     0  0.97   0.0 |    11    4     2  1.14   3.0 |    +4   -4    -2 -0.17  -3.0 | 1.00 0.79 +0.21 | 0/0

  close                         1    1 |     1    0     0  0.95   0.0 |     1    0     0  0.94   8.0 |     .    .     . +0.01  -8.0 |                 |
  clutter                       1    4 |     4    0     0  1.03   1.5 |     2    2     2  1.17   2.0 |    +2   -2    -2 -0.14  -0.5 |                 |
  core                          1    4 |     4    0     0  0.94   0.5 |     4    0     0  1.20   3.0 |     .    .     . -0.25  -2.5 |                 |
  edge                          1    2 |     2    0     0  0.95   1.0 |     2    0     0  1.02   1.5 |     .    .     . -0.07  -0.5 |                 |
  neg                           1    0 |     0    0     1     -     - |     0    0     1     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     1    0     0  0.98   3.0 |     0    1     1     -     - |    +1   -1    -1     -     - |                 |
  touch                         1    3 |     3    0     0  1.00   1.0 |     3    0     0  1.14   2.0 |     .    .     . -0.14  -1.0 |                 |
4A8B_lampcool6_glass all        7   15 |    15    0     1  0.98   1.0 |    12    3     4  1.13   2.0 |    +3   -3    -3 -0.15  -1.0 | 0.97 0.77 +0.20 | 1/1

  close                         1    1 |     0    1     0     -     - |     1    0     0  1.02   0.0 |    -1   +1     .     -     - |                 |
  clutter                       1    4 |     3    1     0  0.92   1.0 |     2    2     1  1.06   1.5 |    +1   -1    -1 -0.15  -0.5 |                 |
  core                          1    4 |     4    0     0  0.91   2.0 |     4    0     0  0.98   2.5 |     .    .     . -0.07  -0.5 |                 |
  edge                          1    2 |     2    0     0  0.96   1.5 |     2    0     0  1.07   4.0 |     .    .     . -0.11  -2.5 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     1    0     0  0.72   0.0 |    -1   +1     .     -     - |                 |
  touch                         1    3 |     3    0     0  1.08   1.0 |     3    0     0  1.00   2.0 |     .    .     . +0.08  -1.0 |                 |
4A8B_lampcool6_ottoman all      7   15 |    12    3     0  0.94   1.0 |    13    2     1  1.02   2.0 |    -1   +1    -1 -0.08  -1.0 | 0.89 0.90 -0.01 | 0/0

  close                         1    1 |     1    0     0  0.89   0.0 |     1    0     0  1.15  12.0 |     .    .     . -0.26 -12.0 |                 |
  clutter                       1    4 |     2    2     2  1.01   0.5 |     2    2     0  1.11   1.0 |     .    .    +2 -0.11  -0.5 |                 |
  core                          1    4 |     4    0     0  0.96   1.0 |     2    2     0  1.11   1.5 |    +2   -2     . -0.14  -0.5 |                 |
  edge                          1    2 |     1    1     0  1.02   1.0 |     1    1     0  1.23   0.0 |     .    .     . -0.21  +1.0 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     0    1     0     -     - |     .    .     .     -     - |                 |
  touch                         1    3 |     3    0     0  0.89   2.0 |     3    0     0  1.21   3.0 |     .    .     . -0.32  -1.0 |                 |
4A8B_lampmid3_bathtile all      7   15 |    11    4     2  0.98   1.0 |     9    6     0  1.14   1.0 |    +2   -2    +2 -0.16     . | 0.77 0.75 +0.03 | 0/0

  close                         1    1 |     1    0     0  0.96   0.0 |     1    0     0  0.94  10.0 |     .    .     . +0.02 -10.0 |                 |
  clutter                       1    4 |     4    0     0  1.03   1.5 |     2    2     2  1.17   2.0 |    +2   -2    -2 -0.14  -0.5 |                 |
  core                          1    4 |     4    0     0  0.95   0.5 |     4    0     0  1.20   3.0 |     .    .     . -0.25  -2.5 |                 |
  edge                          1    2 |     2    0     0  0.95   1.0 |     2    0     0  1.02   1.5 |     .    .     . -0.07  -0.5 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     1     -     - |     .    .    -1     -     - |                 |
  occl                          1    1 |     1    0     0  0.98   2.0 |     0    1     1     -     - |    +1   -1    -1     -     - |                 |
  touch                         1    3 |     3    0     0  1.02   1.0 |     3    0     0  1.14   2.0 |     .    .     . -0.12  -1.0 |                 |
4A8B_lampmid3_glass all         7   15 |    15    0     0  0.98   1.0 |    12    3     4  1.13   2.0 |    +3   -3    -4 -0.15  -1.0 | 1.00 0.77 +0.23 | 0/1

  close                         1    1 |     0    1     0     -     - |     1    0     0  1.02  16.0 |    -1   +1     .     -     - |                 |
  clutter                       1    4 |     1    3     0  1.03   3.0 |     2    2     1  0.93   1.5 |    -1   +1    -1 +0.10  +1.5 |                 |
  core                          1    4 |     1    3     0  0.99   0.0 |     3    1     0  0.96   4.0 |    -2   +2     . +0.03  -4.0 |                 |
  edge                          1    2 |     0    2     0     -     - |     2    0     0  0.94   3.0 |    -2   +2     .     -     - |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     0    1     0     -     - |     .    .     .     -     - |                 |
  touch                         1    3 |     2    1     0  0.99   3.0 |     2    1     0  0.98   3.5 |     .    .     . +0.02  -0.5 |                 |
4A8B_lampmid3_ottoman all       7   15 |     4   11     0  0.99   3.0 |    10    5     1  0.97   3.0 |    -6   +6    -1 +0.02     . | 0.36 0.76 -0.40 | 0/0

  close                         1    1 |     1    0     0  0.96   0.0 |     0    1     0     -     - |    +1   -1     .     -     - |                 |
  clutter                       1    4 |     4    0     0  1.02   1.0 |     2    2     0  1.13   1.0 |    +2   -2     . -0.11     . |                 |
  core                          1    4 |     4    0     0  0.93   2.0 |     2    2     0  1.11   2.5 |    +2   -2     . -0.18  -0.5 |                 |
  edge                          1    2 |     2    0     0  0.97   3.0 |     2    0     0  1.13   2.0 |     .    .     . -0.16  +1.0 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     1    0     0  1.00   1.0 |     0    1     0     -     - |    +1   -1     .     -     - |                 |
  touch                         1    3 |     3    0     0  0.91   2.0 |     2    1     1  1.18   3.5 |    +1   -1    -1 -0.26  -1.5 |                 |
4A8B_lampmid6_bathtile all      7   15 |    15    0     0  0.98   2.0 |     8    7     1  1.13   2.5 |    +7   -7    -1 -0.15  -0.5 | 1.00 0.67 +0.33 | 0/0

  close                         1    1 |     1    0     0  0.96   0.0 |     1    0     0  0.94  10.0 |     .    .     . +0.02 -10.0 |                 |
  clutter                       1    4 |     4    0     1  1.01   1.5 |     2    2     2  1.17   2.0 |    +2   -2    -1 -0.16  -0.5 |                 |
  core                          1    4 |     4    0     0  0.93   0.5 |     4    0     0  1.20   3.0 |     .    .     . -0.26  -2.5 |                 |
  edge                          1    2 |     2    0     0  0.96   0.0 |     2    0     0  1.02   1.5 |     .    .     . -0.06  -1.5 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     1     -     - |     .    .    -1     -     - |                 |
  occl                          1    1 |     1    0     0  0.98   2.0 |     0    1     1     -     - |    +1   -1    -1     -     - |                 |
  touch                         1    3 |     3    0     0  0.98   1.0 |     3    0     0  1.14   2.0 |     .    .     . -0.16  -1.0 |                 |
4A8B_lampmid6_glass all         7   15 |    15    0     1  0.97   1.0 |    12    3     4  1.13   2.0 |    +3   -3    -3 -0.15  -1.0 | 0.97 0.77 +0.20 | 0/1

  close                         1    1 |     0    1     0     -     - |     1    0     0  1.04   2.0 |    -1   +1     .     -     - |                 |
  clutter                       1    4 |     4    0     1  0.90   2.0 |     2    2     1  1.09   1.5 |    +2   -2     . -0.19  +0.5 |                 |
  core                          1    4 |     4    0     0  0.98   2.0 |     4    0     0  1.09   3.5 |     .    .     . -0.11  -1.5 |                 |
  edge                          1    2 |     2    0     0  0.93   3.0 |     2    0     0  1.05   3.0 |     .    .     . -0.12     . |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     1    0     0  0.72   0.0 |    -1   +1     .     -     - |                 |
  touch                         1    3 |     2    1     0  1.02   1.0 |     3    0     0  1.14   2.0 |    -1   +1     . -0.12  -1.0 |                 |
4A8B_lampmid6_ottoman all       7   15 |    12    3     1  0.95   1.0 |    13    2     1  1.06   2.0 |    -1   +1     . -0.10  -1.0 | 0.86 0.90 -0.04 | 0/0

  close                         1    1 |     1    0     0  0.97   0.0 |     0    1     0     -     - |    +1   -1     .     -     - |                 |
  clutter                       1    4 |     4    0     0  1.00   2.5 |     0    4     0     -     - |    +4   -4     .     -     - |                 |
  core                          1    4 |     3    1     1  0.84   4.0 |     0    4     0     -     - |    +3   -3    +1     -     - |                 |
  edge                          1    2 |     2    0     0  1.03   4.0 |     0    2     0     -     - |    +2   -2     .     -     - |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     0    1     0     -     - |     .    .     .     -     - |                 |
  touch                         1    3 |     2    1     2  0.88   1.0 |     0    3     0     -     - |    +2   -2    +2     -     - |                 |
4A8B_lampwarm6_bathtile all     7   15 |    12    3     3  0.93   2.0 |     0   15     0     -     - |   +12  -12    +3     -     - | 0.81 0.00 +0.81 | 0/0

  close                         1    1 |     1    0     0  0.97   0.0 |     1    0     0  0.94   6.0 |     .    .     . +0.03  -6.0 |                 |
  clutter                       1    4 |     4    0     1  1.01   1.0 |     2    2     1  1.10   2.0 |    +2   -2     . -0.09  -1.0 |                 |
  core                          1    4 |     4    0     0  0.92   1.0 |     4    0     0  1.20   3.0 |     .    .     . -0.27  -2.0 |                 |
  edge                          1    2 |     2    0     0  0.95   0.0 |     2    0     0  1.02   1.5 |     .    .     . -0.07  -1.5 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     1    0     0  0.98   2.0 |     0    1     1     -     - |    +1   -1    -1     -     - |                 |
  touch                         1    3 |     3    0     0  0.98   1.0 |     3    0     0  1.14   2.0 |     .    .     . -0.16  -1.0 |                 |
4A8B_lampwarm6_glass all        7   15 |    15    0     1  0.97   1.0 |    12    3     2  1.12   2.0 |    +3   -3    -1 -0.15  -1.0 | 0.97 0.82 +0.15 | 0/0

  close                         1    1 |     0    1     0     -     - |     1    0     0  1.16  24.0 |    -1   +1     .     -     - |                 |
  clutter                       1    4 |     2    2     1  1.01   3.0 |     2    2     0  1.09   1.5 |     .    .    +1 -0.09  +1.5 |                 |
  core                          1    4 |     4    0     0  0.99   1.5 |     3    1     0  1.03   3.0 |    +1   -1     . -0.04  -1.5 |                 |
  edge                          1    2 |     2    0     0  1.28   2.5 |     2    0     0  1.02   3.0 |     .    .     . +0.26  -0.5 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     0    1     0     -     - |     .    .     .     -     - |                 |
  touch                         1    3 |     3    0     0  1.02   2.0 |     3    0     0  1.17   2.0 |     .    .     . -0.16     . |                 |
4A8B_lampwarm6_ottoman all      7   15 |    11    4     1  1.02   2.0 |    11    4     0  1.14   3.0 |     .    .    +1 -0.12  -1.0 | 0.82 0.85 -0.03 | 0/0

  close                         1    1 |     1    0     0  0.99   0.0 |     0    1     0     -     - |    +1   -1     .     -     - |                 |
  clutter                       1    4 |     4    0     0  0.94   4.0 |     3    1     0  1.11   2.0 |    +1   -1     . -0.17  +2.0 |                 |
  core                          1    4 |     4    0     0  0.92   2.0 |     4    0     0  1.19   2.5 |     .    .     . -0.27  -0.5 |                 |
  edge                          1    2 |     1    1     0  1.05   3.0 |     2    0     0  1.08   1.0 |    -1   +1     . -0.03  +2.0 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     0     -     - |     .    .     .     -     - |                 |
  occl                          1    1 |     0    1     0     -     - |     1    0     0  0.77   4.0 |    -1   +1     .     -     - |                 |
  touch                         1    3 |     3    0     0  1.02   2.0 |     2    1     1  1.16   0.5 |    +1   -1    -1 -0.14  +1.5 |                 |
4A8B_overheaddim_palewood all   7   15 |    13    2     0  0.96   2.0 |    12    3     1  1.14   2.0 |    +1   -1    -1 -0.19     . | 0.93 0.87 +0.06 | 0/0

  occlx                        17   32 |    27    5     1  0.94   1.0 |    24    8     4  1.05   2.0 |    +3   -3    -3 -0.10  -1.0 |                 |
4A8B_window_abpwhite all       17   32 |    27    5     1  0.94   1.0 |    24    8     4  1.05   2.0 |    +3   -3    -3 -0.10  -1.0 | 0.88 0.77 +0.12 | 0/1

  close                         1    1 |     1    0     0  0.95   0.0 |     1    0     0  0.96   6.0 |     .    .     . -0.01  -6.0 |                 |
  clutter                       1    4 |     4    0     1  0.99   2.0 |     2    2     2  1.08   2.0 |    +2   -2    -1 -0.10     . |                 |
  core                          1    4 |     4    0     0  0.95   0.5 |     4    0     0  1.20   3.0 |     .    .     . -0.25  -2.5 |                 |
  edge                          1    2 |     2    0     0  0.96   1.5 |     2    0     0  1.04   3.5 |     .    .     . -0.08  -2.0 |                 |
  neg                           1    0 |     0    0     0     -     - |     0    0     2     -     - |     .    .    -2     -     - |                 |
  occl                          1    1 |     1    0     0  0.98   3.0 |     0    1     1     -     - |    +1   -1    -1     -     - |                 |
  occlx                         1    0 |     0    0     1     -     - |     0    0     1     -     - |     .    .     .     -     - |                 |
  touch                         1    3 |     3    0     0  0.95   1.0 |     3    0     0  1.14   2.0 |     .    .     . -0.20  -1.0 |                 |
4A8B_window_glass all           8   15 |    15    0     2  0.95   1.0 |    12    3     6  1.10   2.5 |    +3   -3    -4 -0.15  -1.5 | 0.94 0.73 +0.21 | 1/3

-----------------------------------------------------------------------------------------------------------------------------------------------------------
ALL all                       124  258 |   223   35    13  0.97   1.0 |   187   71    31  1.09   2.0 |   +36  -36   -18 -0.12  -1.0 |                 | 2/7
-----------------------------------------------------------------------------------------------------------------------------------------------------------
candidate = 2026-11-09_hs_candidate/config.json; DetConfig defaults
baseline  = the robot's built-in detector (vendor), its boxes as saved with each frame in data/vendor/<stem>_vendor.json
delta = candidate - baseline ('.' = no change). Frames: train split only, test frames never opened; 4A8B_both_abpgray 8,
    4A8B_lampcool6_bathtile 7, 4A8B_lampcool6_glass 7, 4A8B_lampcool6_ottoman 7, 4A8B_lampmid3_bathtile 7,
    4A8B_lampmid3_glass 7, 4A8B_lampmid3_ottoman 7, 4A8B_lampmid6_bathtile 7, 4A8B_lampmid6_glass 7,
    4A8B_lampmid6_ottoman 7, 4A8B_lampwarm6_bathtile 7, 4A8B_lampwarm6_glass 7, 4A8B_lampwarm6_ottoman 7,
    4A8B_overheaddim_palewood 7, 4A8B_window_abpwhite 17, 4A8B_window_glass 8. git 85579bd; 22.6 s.
Rule: EVAL.md v2, as eval_det implements it — a box is right when same color, IoU >= 0.5 and bottom edge within max(3
    px, 10 % of the true height).
found / miss = true barrels with / without a right box; false = boxes that match no barrel; width = median box width /
    true width over the found;
bot = median |bottom-edge error| in px over the found; score = mean of the orange and blue F1 (pooled over the set's
    frames), on the set rows only.
negF c/b = false boxes on empty (negative) frames, candidate/baseline; DQ:c / DQ:b = that arm drew a box on a CLEAN
    empty frame, which disqualifies it.
VENDOR COMPARISON: both arms are scored on the frames that have a vendor file, and only on those (124 of 273 frames):
    HOME 0 of 16, CAMPUS 0 of 21, 4A8B_both_abpgray 8 of 8, 4A8B_lampcool1_wood 0 of 10, 4A8B_lampcool3_wood 0 of 10,
    4A8B_lampcool6_bathtile 7 of 7, 4A8B_lampcool6_glass 7 of 7, 4A8B_lampcool6_ottoman 7 of 7, 4A8B_lampcool6_wood 0 of
    10, 4A8B_lampmid1_wood 0 of 10, 4A8B_lampmid3_bathtile 7 of 7, 4A8B_lampmid3_glass 7 of 7, 4A8B_lampmid3_ottoman 7
    of 7, 4A8B_lampmid3_wood 0 of 10, 4A8B_lampmid6_bathtile 7 of 7, 4A8B_lampmid6_glass 7 of 7, 4A8B_lampmid6_ottoman 7
    of 7, 4A8B_lampmid6_wood 0 of 10, 4A8B_lampwarm1_wood 0 of 10, 4A8B_lampwarm3_wood 0 of 10, 4A8B_lampwarm6_bathtile
    7 of 7, 4A8B_lampwarm6_glass 7 of 7, 4A8B_lampwarm6_ottoman 7 of 7, 4A8B_lampwarm6_wood 0 of 10,
    4A8B_overheaddim_palewood 7 of 7, 4A8B_window_abpwhite 17 of 17, 4A8B_window_black 0 of 10, 4A8B_window_glass 8 of
    8, DAVE* 0 of 12.
Left out, for both arms: 149 with no vendor file.
Vendor objects that are not barrels (ball, robot, tag) are ignored: 1. Vendor barrels without a usable box, ignored: 0.
Caveat: the vendor may not draw its boxes the way our labels are drawn (how tight, whether the whole barrel is covered),
    so the v2 rule may be harsh on it. Read the looser counts below next to the strict ones; the score is the strict
    one.

LOOSER COUNTS per set, candidate/baseline (reporting only: the table and the score above are the v2 rule, unchanged)
set                           brls | strict c/b | overlap c/b false c/b | place c/b false c/b
---------------------------------------------------------------------------------------------
4A8B_both_abpgray all           16 |      16/16 |       16/16       0/0 |     16/16       0/0
4A8B_lampcool6_bathtile all     15 |      15/11 |       15/13       0/0 |     15/13       0/0
4A8B_lampcool6_glass all        15 |      15/12 |       15/14       1/2 |     15/15       1/1
4A8B_lampcool6_ottoman all      15 |      12/13 |       12/14       0/0 |     12/14       0/0
4A8B_lampmid3_bathtile all      15 |       11/9 |        13/9       0/0 |      13/9       0/0
4A8B_lampmid3_glass all         15 |      15/12 |       15/14       0/2 |     15/15       0/1
4A8B_lampmid3_ottoman all       15 |       4/10 |        4/11       0/0 |      4/11       0/0
4A8B_lampmid6_bathtile all      15 |       15/8 |        15/9       0/0 |      15/9       0/0
4A8B_lampmid6_glass all         15 |      15/12 |       15/14       1/2 |     15/15       1/1
4A8B_lampmid6_ottoman all       15 |      12/13 |       12/14       1/0 |     12/14       1/0
4A8B_lampwarm6_bathtile all     15 |       12/0 |        14/0       1/0 |      14/0       1/0
4A8B_lampwarm6_glass all        15 |      15/12 |       15/14       1/0 |     15/14       1/0
4A8B_lampwarm6_ottoman all      15 |      11/11 |       12/11       0/0 |     12/11       0/0
4A8B_overheaddim_palewood all   15 |      13/12 |       13/13       0/0 |     13/13       0/0
4A8B_window_abpwhite all        32 |      27/24 |       28/26       0/2 |     28/27       0/1
4A8B_window_glass all           15 |      15/12 |       15/14       2/4 |     15/15       2/3
ALL all                        258 |    223/187 |     229/206      7/12 |   229/211       7/7
---------------------------------------------------------------------------------------------
strict = barrels found under the v2 rule (the table above). overlap = same color and IoU >= 0.5, the bottom edge not
    checked. place = same color and the two box centers at most half the true box's width apart (it does not depend on
    how tight a box is). false = boxes left without a barrel under that count.

BY PLACE (each placement once; strict = the v2 rule, unchanged; a misplaced box counted once)
                                                      |                      CANDIDATE                      |                  BASELINE = VENDOR
                              lights frames brls plcm |  found  raw  box off    missed wrong 2nd none empty |  found  raw  box off    missed wrong 2nd none empty
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
abp_gray                           1      8   16   16 |   16.0   16  0.0 (0)   0.0 (0)     0   0    0     0 |   16.0   16  0.0 (0)   0.0 (0)     0   0    0     0
home_bathtile                      4     28   60   15 |   13.2   53  1.0 (4)   0.8 (3)     1   0    0     0 |    7.0   28  0.8 (3)  7.2 (29)     0   0    0     0
home_glass                         5     36   75   15 |   15.0   75  0.0 (0)   0.0 (0)     0   0    5     2 |   12.0   60 2.8 (14)   0.2 (1)     0   0    6     6
home_ottoman                       4     28   60   15 |    9.8   39  0.2 (1)  5.0 (20)     0   1    0     0 |   11.8   47  0.8 (3)  2.5 (10)     0   0    0     0
uc_palewood                        1      7   15   15 |   13.0   13  0.0 (0)   2.0 (2)     0   0    0     0 |   12.0   12  1.0 (1)   2.0 (2)     0   0    0     0
abp_white                          1     17   32   32 |   27.0   27  1.0 (1)   4.0 (4)     0   0    0     0 |   24.0   24  3.0 (3)   5.0 (5)     0   0    1     1
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
measured, all places              16    124  258  108 |   94.0  223  2.2 (6) 11.8 (29)     1   1    5     2 |   82.8  187 8.3 (24) 16.9 (47)     0   0    7     7
campus_study (vendor ASSUMED)      1     21   35   35 |   35.0   35  0.0 (0)   0.0 (0)     0   0    0     0 |  35.0*  35*        -         -     -   -    -     -
home_white (vendor ASSUMED)        1     16   29   29 |   28.0   28  0.0 (0)   1.0 (1)     0   0    0     0 |  29.0*  29*        -         -     -   -    -     -
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
measured + ASSUMED                18    161  322  172 |  157.0  286  2.2 (6) 12.8 (30)     1   1    5     2 | 146.8* 251* 8.3 (24) 16.9 (47)     0   0    7     7
-----------------------------------------------------------------------------------------------------------------------------------------------------------------

BY CONDITION (one light each, so found = raw; every class)
                                                                     |                    CANDIDATE                     |                BASELINE = VENDOR
                                             lights frames brls plcm | found raw box off    missed wrong 2nd none empty | found raw box off    missed wrong 2nd none empty
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------
abp_gray / both_abpgray                           1      8   16   16 |  16.0  16 0.0 (0)   0.0 (0)     0   0    0     0 |  16.0  16 0.0 (0)   0.0 (0)     0   0    0     0
home_bathtile / lampcool6_bathtile                1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  11.0  11 2.0 (2)   2.0 (2)     0   0    0     0
home_glass / lampcool6_glass                      1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     1 |  12.0  12 3.0 (3)   0.0 (0)     0   0    1     1
home_ottoman / lampcool6_ottoman                  1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   0    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
home_bathtile / lampmid3_bathtile                 1      7   15   15 |  11.0  11 2.0 (2)   2.0 (2)     0   0    0     0 |   9.0   9 0.0 (0)   6.0 (6)     0   0    0     0
home_glass / lampmid3_glass                       1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |  12.0  12 3.0 (3)   0.0 (0)     0   0    1     1
home_ottoman / lampmid3_ottoman                   1      7   15   15 |   4.0   4 0.0 (0) 11.0 (11)     0   0    0     0 |  10.0  10 1.0 (1)   4.0 (4)     0   0    0     0
home_bathtile / lampmid6_bathtile                 1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    0     0 |   8.0   8 1.0 (1)   6.0 (6)     0   0    0     0
home_glass / lampmid6_glass                       1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  12.0  12 3.0 (3)   0.0 (0)     0   0    1     1
home_ottoman / lampmid6_ottoman                   1      7   15   15 |  12.0  12 0.0 (0)   3.0 (3)     0   1    0     0 |  13.0  13 1.0 (1)   1.0 (1)     0   0    0     0
home_bathtile / lampwarm6_bathtile                1      7   15   15 |  12.0  12 2.0 (2)   1.0 (1)     1   0    0     0 |   0.0   0 0.0 (0) 15.0 (15)     0   0    0     0
home_glass / lampwarm6_glass                      1      7   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    1     0 |  12.0  12 2.0 (2)   1.0 (1)     0   0    0     0
home_ottoman / lampwarm6_ottoman                  1      7   15   15 |  11.0  11 1.0 (1)   3.0 (3)     0   0    0     0 |  11.0  11 0.0 (0)   4.0 (4)     0   0    0     0
uc_palewood / overheaddim_palewood                1      7   15   15 |  13.0  13 0.0 (0)   2.0 (2)     0   0    0     0 |  12.0  12 1.0 (1)   2.0 (2)     0   0    0     0
abp_white / window_abpwhite                       1     17   32   32 |  27.0  27 1.0 (1)   4.0 (4)     0   0    0     0 |  24.0  24 3.0 (3)   5.0 (5)     0   0    1     1
home_glass / window_glass                         1      8   15   15 |  15.0  15 0.0 (0)   0.0 (0)     0   0    2     1 |  12.0  12 3.0 (3)   0.0 (0)     0   0    3     3
campus_study / campus_light (vendor ASSUMED)      1     21   35   35 |  35.0  35 0.0 (0)   0.0 (0)     0   0    0     0 | 35.0* 35*       -         -     -   -    -     -
home_white / window_light (vendor ASSUMED)        1     16   29   29 |  28.0  28 0.0 (0)   1.0 (1)     0   0    0     0 | 29.0* 29*       -         -     -   -    -     -
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------

found = strict hits (the v2 rule), each placement once: a placement shot under several lights counts the share of its lights in which it is found; raw
    = strict hits counted per frame (the old number, out of brls). box off = a same-color box is on the barrel but fails the strict rule, placements
    (frames); missed = no box of its color on it. Boxes: wrong = on a barrel of the other color, 2nd = a second box on a barrel, none = on no barrel,
    empty = on empty frames (part of none). On a barrel = at least half of the smaller of the two boxes lies inside the other. plcm = placements
    (physical barrels), brls = label boxes (a placement once per light). * = ASSUMED, not measured (on a total: it holds assumed frames).
The measured ordinary conditions rest on 108 placements (physical barrels) in 54 arrangements at 6 places, shot under 16 lights in all: 258 barrels
    when every light is counted.
ASSUMED, NOT MEASURED: the vendor has no file on 37 frames (campus_light, window_light). On a white table under window or overhead light it counts as
    finding every barrel (Tanush, 2026-11-26). That is an assumption: it says nothing about the vendor's boxes there, its rows are starred, and no
    measured total holds it.
