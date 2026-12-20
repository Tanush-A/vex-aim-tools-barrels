# M5a census: what the still camera does to the paint, and what each rule would do

Train frames, the fixed colors on the original picture. Part A seeds [1, 2, 3] (three copies each, as check.py plays a noise copy); part B the photo and ten copies in order (frames 4 to 11 read). Brightness 1 left out. Pixels per frame (a mean over the frames and seeds), unless said.

## the judge's noise, every place (231 frames)

Part A, one noise copy. Dropped and added are against the newest copy alone; false and missing against the clean photo's paint.

| rule | painted | dropped: thin, on a barrel | thin, off | solid, on a barrel | solid, off | added: on a barrel | off | false paint: on a barrel | off | missing paint: on a barrel | off | false + missing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 11944 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 210.8 | 625.9 | 244.3 | 585.9 | 1667.0 |
| still camera today (median + memory) | 12808 | 118.4 | 411.7 | 23.9 | 40.1 | 395.8 | 1062.9 | 300.1 | 871.2 | 80.0 | 220.1 | 1471.5 |
| median only (no memory) | 11887 | 150.0 | 494.7 | 39.3 | 61.3 | 203.8 | 484.7 | 156.1 | 415.1 | 175.0 | 446.4 | 1192.6 |
| memory only where it touches | 12643 | 120.4 | 421.0 | 23.9 | 40.1 | 371.7 | 933.1 | 274.6 | 736.9 | 80.6 | 224.9 | 1316.9 |
| today + newest copy's paint where it touches | 13250 | 24.4 | 127.5 | 0.3 | 0.6 | 395.8 | 1062.9 | 378.0 | 1094.7 | 40.5 | 119.9 | 1633.1 |
| memory where it touches + newest where it touches | 13084 | 26.4 | 136.7 | 0.3 | 0.6 | 371.7 | 933.1 | 352.5 | 960.3 | 41.0 | 124.6 | 1478.5 |
| today + newest copy's thin paint | 13315 | 4.4 | 19.3 | 23.9 | 40.1 | 395.8 | 1062.9 | 389.3 | 1184.7 | 55.3 | 141.2 | 1770.5 |
| today + all of the newest copy's paint | 13378 | 4.4 | 19.3 | 0.3 | 0.6 | 395.8 | 1062.9 | 397.8 | 1200.6 | 40.2 | 117.6 | 1756.2 |
| vote of the three copies + memory | 12710 | 126.5 | 435.4 | 26.1 | 43.6 | 380.1 | 1018.3 | 283.2 | 822.9 | 89.2 | 243.7 | 1438.9 |
| vote with 1 px tolerance + memory | 13663 | 7.7 | 52.6 | 0.0 | 0.0 | 473.0 | 1306.8 | 459.0 | 1377.5 | 27.2 | 83.4 | 1947.2 |
| vote + memory where it touches | 12521 | 126.7 | 437.0 | 26.1 | 43.6 | 351.5 | 859.4 | 255.1 | 669.8 | 89.8 | 251.1 | 1265.9 |

Part B, a long still scene. Paint that changes from one frame to the next; "given back" = the share of the flicker the still camera removes today that the rule brings back.

| rule | paint that changes per frame: on a barrel | off | all | given back | false paint: on a barrel | off | missing paint: on a barrel | off |
|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 756.6 | 1580.7 | 2337.4 |  | 211.8 | 626.7 | 243.8 | 588.1 |
| still camera today (median + memory) | 59.8 | 151.4 | 211.2 | +0 % | 360.2 | 1022.7 | 1.4 | 3.1 |
| median only (no memory) | 344.9 | 705.2 | 1050.1 | +39 % | 156.1 | 417.0 | 175.4 | 447.9 |
| memory only where it touches | 79.5 | 230.8 | 310.2 | +5 % | 318.4 | 820.6 | 3.5 | 21.1 |
| today + newest copy's paint where it touches | 83.3 | 222.8 | 306.0 | +4 % | 517.6 | 1528.0 | 0.9 | 2.1 |
| memory where it touches + newest where it touches | 115.6 | 349.0 | 464.6 | +12 % | 461.3 | 1253.7 | 2.6 | 17.3 |
| today + newest copy's thin paint | 95.9 | 288.9 | 384.9 | +8 % | 560.3 | 1811.0 | 1.0 | 2.3 |
| today + all of the newest copy's paint | 97.1 | 290.4 | 387.5 | +8 % | 573.2 | 1835.7 | 0.9 | 2.1 |
| vote of the three copies + memory | 49.2 | 116.9 | 166.1 | -2 % | 309.9 | 842.2 | 1.4 | 3.2 |
| vote with 1 px tolerance + memory | 89.1 | 257.8 | 346.9 | +6 % | 594.4 | 1856.1 | 0.5 | 1.2 |
| vote + memory where it touches | 63.8 | 175.5 | 239.3 | +1 % | 275.8 | 681.6 | 4.3 | 31.6 |

## the judge's noise, the home white table (16 frames)

Part A, one noise copy. Dropped and added are against the newest copy alone; false and missing against the clean photo's paint.

| rule | painted | dropped: thin, on a barrel | thin, off | solid, on a barrel | solid, off | added: on a barrel | off | false paint: on a barrel | off | missing paint: on a barrel | off | false + missing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 10369 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 43.9 | 320.9 | 69.6 | 79.1 | 513.5 |
| still camera today (median + memory) | 10597 | 19.5 | 230.8 | 11.8 | 5.9 | 97.1 | 399.0 | 61.5 | 436.6 | 21.2 | 32.5 | 551.8 |
| median only (no memory) | 10259 | 23.2 | 248.7 | 16.6 | 8.2 | 55.7 | 130.8 | 33.5 | 176.6 | 43.3 | 60.8 | 314.2 |
| memory only where it touches | 10450 | 19.6 | 236.5 | 11.8 | 5.9 | 95.3 | 259.3 | 59.6 | 291.7 | 21.3 | 32.9 | 405.5 |
| today + newest copy's paint where it touches | 10722 | 1.9 | 140.3 | 0.3 | 0.1 | 97.1 | 399.0 | 79.5 | 520.0 | 10.2 | 19.4 | 629.2 |
| memory where it touches + newest where it touches | 10575 | 2.1 | 146.0 | 0.3 | 0.1 | 95.3 | 259.3 | 77.6 | 375.0 | 10.3 | 19.9 | 482.9 |
| today + newest copy's thin paint | 10825 | 0.7 | 21.8 | 11.8 | 5.9 | 97.1 | 399.0 | 75.2 | 635.5 | 16.2 | 22.3 | 749.2 |
| today + all of the newest copy's paint | 10842 | 0.7 | 21.8 | 0.3 | 0.1 | 97.1 | 399.0 | 80.7 | 638.1 | 10.2 | 19.1 | 748.0 |
| vote of the three copies + memory | 10557 | 21.4 | 241.4 | 12.8 | 6.2 | 94.3 | 375.6 | 58.3 | 405.3 | 23.8 | 35.4 | 522.7 |
| vote with 1 px tolerance + memory | 10910 | 0.5 | 78.8 | 0.0 | 0.0 | 113.7 | 506.6 | 94.5 | 683.8 | 7.0 | 14.1 | 799.4 |
| vote + memory where it touches | 10373 | 21.4 | 243.0 | 12.8 | 6.2 | 92.3 | 195.0 | 56.4 | 224.4 | 23.9 | 36.8 | 341.5 |

Part B, a long still scene. Paint that changes from one frame to the next; "given back" = the share of the flicker the still camera removes today that the rule brings back.

| rule | paint that changes per frame: on a barrel | off | all | given back | false paint: on a barrel | off | missing paint: on a barrel | off |
|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 207.8 | 592.3 | 800.1 |  | 43.5 | 320.2 | 70.7 | 79.0 |
| still camera today (median + memory) | 12.6 | 87.6 | 100.2 | +0 % | 72.6 | 481.6 | 0.4 | 0.5 |
| median only (no memory) | 86.8 | 218.1 | 304.8 | +29 % | 32.9 | 174.7 | 44.6 | 59.9 |
| memory only where it touches | 14.3 | 144.3 | 158.6 | +8 % | 69.7 | 305.9 | 0.7 | 2.8 |
| today + newest copy's paint where it touches | 19.4 | 117.2 | 136.7 | +5 % | 110.1 | 675.7 | 0.2 | 0.4 |
| memory where it touches + newest where it touches | 22.2 | 206.3 | 228.5 | +18 % | 106.2 | 450.5 | 0.5 | 2.4 |
| today + newest copy's thin paint | 20.2 | 224.6 | 244.8 | +21 % | 105.0 | 1047.2 | 0.2 | 0.4 |
| today + all of the newest copy's paint | 21.5 | 224.6 | 246.1 | +21 % | 113.3 | 1051.6 | 0.2 | 0.4 |
| vote of the three copies + memory | 10.5 | 51.7 | 62.2 | -5 % | 65.0 | 331.6 | 0.3 | 0.5 |
| vote with 1 px tolerance + memory | 20.6 | 180.3 | 200.9 | +14 % | 121.1 | 952.1 | 0.1 | 0.2 |
| vote + memory where it touches | 11.9 | 86.0 | 98.0 | -0 % | 61.8 | 200.1 | 0.8 | 5.3 |

## the camera-matched noise, every place (231 frames)

Part A, one noise copy. Dropped and added are against the newest copy alone; false and missing against the clean photo's paint.

| rule | painted | dropped: thin, on a barrel | thin, off | solid, on a barrel | solid, off | added: on a barrel | off | false paint: on a barrel | off | missing paint: on a barrel | off | false + missing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 12057 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 311.5 | 1054.6 | 370.4 | 875.8 | 2612.3 |
| still camera today (median + memory) | 13199 | 98.6 | 494.6 | 113.7 | 242.3 | 555.5 | 1536.1 | 413.3 | 1347.3 | 129.0 | 369.3 | 2258.9 |
| median only (no memory) | 11954 | 122.1 | 568.7 | 158.3 | 304.8 | 303.5 | 748.0 | 236.2 | 738.3 | 272.0 | 685.1 | 1931.5 |
| memory only where it touches | 12965 | 100.9 | 503.5 | 114.5 | 243.6 | 516.6 | 1353.6 | 377.5 | 1177.1 | 135.2 | 391.8 | 2081.6 |
| today + newest copy's paint where it touches | 13750 | 44.1 | 267.4 | 22.4 | 65.0 | 555.5 | 1536.1 | 504.4 | 1627.8 | 74.4 | 245.4 | 2451.9 |
| memory where it touches + newest where it touches | 13515 | 46.4 | 276.4 | 23.1 | 66.3 | 516.6 | 1353.6 | 468.6 | 1457.6 | 80.5 | 267.9 | 2274.6 |
| today + newest copy's thin paint | 13639 | 19.3 | 134.0 | 113.7 | 242.3 | 555.5 | 1536.1 | 476.1 | 1643.7 | 112.6 | 305.2 | 2537.6 |
| today + all of the newest copy's paint | 13938 | 19.3 | 134.0 | 13.1 | 43.7 | 555.5 | 1536.1 | 534.5 | 1769.1 | 70.5 | 232.1 | 2606.2 |
| vote of the three copies + memory | 13000 | 102.5 | 527.1 | 128.8 | 270.2 | 532.3 | 1439.8 | 386.3 | 1234.7 | 144.3 | 413.4 | 2178.6 |
| vote with 1 px tolerance + memory | 14275 | 31.7 | 211.8 | 15.8 | 44.8 | 651.8 | 1870.7 | 597.3 | 1974.8 | 51.9 | 182.0 | 2805.9 |
| vote + memory where it touches | 12675 | 102.8 | 530.7 | 128.8 | 270.4 | 480.0 | 1170.6 | 341.5 | 999.4 | 152.0 | 451.2 | 1944.1 |

Part B, a long still scene. Paint that changes from one frame to the next; "given back" = the share of the flicker the still camera removes today that the rule brings back.

| rule | paint that changes per frame: on a barrel | off | all | given back | false paint: on a barrel | off | missing paint: on a barrel | off |
|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 1118.7 | 2466.7 | 3585.4 |  | 306.8 | 1059.7 | 371.7 | 873.9 |
| still camera today (median + memory) | 146.2 | 442.9 | 589.1 | +0 % | 455.9 | 1454.0 | 25.4 | 97.1 |
| median only (no memory) | 523.8 | 1130.3 | 1654.1 | +36 % | 231.5 | 740.8 | 273.2 | 680.5 |
| memory only where it touches | 202.8 | 602.5 | 805.3 | +7 % | 382.6 | 1161.2 | 53.6 | 195.8 |
| today + newest copy's paint where it touches | 195.9 | 600.3 | 796.2 | +7 % | 611.5 | 1981.0 | 19.4 | 79.3 |
| memory where it touches + newest where it touches | 273.7 | 821.2 | 1094.9 | +17 % | 525.0 | 1621.8 | 41.4 | 160.1 |
| today + newest copy's thin paint | 195.1 | 663.6 | 858.7 | +9 % | 580.1 | 2070.1 | 22.9 | 85.7 |
| today + all of the newest copy's paint | 219.1 | 717.4 | 936.5 | +12 % | 666.6 | 2275.1 | 18.8 | 76.7 |
| vote of the three copies + memory | 115.5 | 321.4 | 436.9 | -5 % | 389.6 | 1139.8 | 25.2 | 105.6 |
| vote with 1 px tolerance + memory | 194.9 | 633.7 | 828.6 | +8 % | 700.7 | 2328.7 | 10.2 | 47.1 |
| vote + memory where it touches | 166.0 | 456.7 | 622.7 | +1 % | 322.2 | 891.8 | 59.4 | 256.8 |

## the camera-matched noise, the home white table (16 frames)

Part A, one noise copy. Dropped and added are against the newest copy alone; false and missing against the clean photo's paint.

| rule | painted | dropped: thin, on a barrel | thin, off | solid, on a barrel | solid, off | added: on a barrel | off | false paint: on a barrel | off | missing paint: on a barrel | off | false + missing |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 10712 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 53.2 | 712.1 | 107.5 | 98.4 | 971.2 |
| still camera today (median + memory) | 11022 | 11.2 | 429.5 | 26.1 | 98.6 | 137.0 | 738.5 | 72.2 | 867.5 | 26.7 | 43.4 | 1009.8 |
| median only (no memory) | 10445 | 14.1 | 453.2 | 35.2 | 109.5 | 83.6 | 261.5 | 42.2 | 393.2 | 62.2 | 80.6 | 578.2 |
| memory only where it touches | 10785 | 11.4 | 435.0 | 26.2 | 99.0 | 134.2 | 510.7 | 70.1 | 638.6 | 27.8 | 48.2 | 784.8 |
| today + newest copy's paint where it touches | 11216 | 3.0 | 317.6 | 4.2 | 47.0 | 137.0 | 738.5 | 90.9 | 1017.5 | 15.3 | 29.8 | 1153.3 |
| memory where it touches + newest where it touches | 10979 | 3.2 | 323.1 | 4.3 | 47.4 | 134.2 | 510.7 | 88.8 | 788.6 | 16.3 | 34.6 | 928.3 |
| today + newest copy's thin paint | 11306 | 1.5 | 155.7 | 26.1 | 98.6 | 137.0 | 738.5 | 79.1 | 1134.5 | 23.9 | 36.5 | 1274.0 |
| today + all of the newest copy's paint | 11403 | 1.5 | 155.7 | 3.5 | 23.5 | 137.0 | 738.5 | 92.7 | 1201.4 | 14.9 | 28.3 | 1337.2 |
| vote of the three copies + memory | 10906 | 11.4 | 457.5 | 28.0 | 109.0 | 132.9 | 667.3 | 68.2 | 763.9 | 29.0 | 49.4 | 910.5 |
| vote with 1 px tolerance + memory | 11385 | 1.3 | 299.0 | 0.9 | 51.0 | 160.3 | 864.6 | 114.1 | 1154.9 | 10.2 | 26.6 | 1305.8 |
| vote + memory where it touches | 10586 | 11.5 | 458.8 | 28.0 | 109.2 | 128.9 | 352.6 | 65.7 | 453.8 | 30.6 | 55.4 | 605.5 |

Part B, a long still scene. Paint that changes from one frame to the next; "given back" = the share of the flicker the still camera removes today that the rule brings back.

| rule | paint that changes per frame: on a barrel | off | all | given back | false paint: on a barrel | off | missing paint: on a barrel | off |
|---|---|---|---|---|---|---|---|---|
| newest copy alone (no still camera) | 266.4 | 1354.3 | 1620.7 |  | 53.9 | 740.2 | 93.3 | 89.1 |
| still camera today (median + memory) | 23.3 | 290.2 | 313.5 | +0 % | 83.8 | 834.1 | 3.3 | 3.5 |
| median only (no memory) | 116.9 | 468.9 | 585.9 | +21 % | 41.8 | 380.7 | 63.8 | 71.1 |
| memory only where it touches | 29.9 | 385.6 | 415.5 | +8 % | 78.4 | 542.1 | 7.1 | 19.5 |
| today + newest copy's paint where it touches | 33.6 | 420.5 | 454.1 | +11 % | 116.2 | 1182.0 | 2.6 | 2.8 |
| memory where it touches + newest where it touches | 42.2 | 569.2 | 611.4 | +23 % | 109.9 | 799.5 | 5.7 | 15.5 |
| today + newest copy's thin paint | 29.4 | 578.0 | 607.4 | +22 % | 97.3 | 1474.4 | 3.0 | 3.0 |
| today + all of the newest copy's paint | 36.3 | 626.9 | 663.3 | +27 % | 119.0 | 1615.4 | 2.5 | 2.6 |
| vote of the three copies + memory | 19.4 | 148.9 | 168.3 | -11 % | 72.5 | 515.1 | 3.5 | 4.0 |
| vote with 1 px tolerance + memory | 33.5 | 486.8 | 520.3 | +16 % | 136.2 | 1352.8 | 1.3 | 2.0 |
| vote + memory where it touches | 25.4 | 203.4 | 228.7 | -6 % | 68.3 | 304.3 | 8.9 | 26.4 |

