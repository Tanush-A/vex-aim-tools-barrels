# M3, stage 12 in noise units: each new version beside its base

Found = placements of 219 on the clean photos: every train frame (what `check.py` prints), then with brightness 1 left out (the headline). Black table = found of 26: the clean photo / the six noise copies. Strays = stray boxes that come and go on the gated train frames (11 runs each), bright / dim scenes; the margin under the camera-matched noise is 11 over Current's 36. Cluttered-empty = boxes on cluttered empty frames on each of the six noise copies (copy 4 is the fourth number).

## The camera-matched noise

| version | noise | found, every frame | found, brightness 1 out | black table: clean / copies | noise copies PASS | count gate | flicker clause | strays that come and go (bright / dim) | of them stage 12's | cluttered-empty boxes per copy |
|---|---|---|---|---|---|---|---|---|---|---|
| Current | cal | 168.08 | 172.5 | 5 / 7 8 7 4 7 9 |  |  |  | 36 (12 / 24) | 0 (0 / 0) | 1.4 0.2 1.2 0.45 2.2 0.4 |
| No-correction | cal | 187.0 | 192.5 | 18 / 22 18 20 19 20 23 | 5 of 6 (FAIL: copy 4) | PASS | PASS | 43 (10 / 33) | 19 (4 / 15) | 1.4 2.4 3.4 1 2.4 2.4 |
| No-correction+stage12-in-noise-units | cal | not judged (the stop bar was hit in the scan, below) | | | | | | | | |
| With-correction | cal | 192.61 | 198.5 | 22 / 23 20 20 22 24 23 | 5 of 6 (FAIL: copy 4) | PASS | PASS | 45 (15 / 30) | 21 (6 / 15) | 3.65 2.85 3.65 5.51 4.4 2.85 |
| With-correction+stage12-in-noise-units | cal | not judged (the stop bar was hit in the scan, below) | | | | | | | | |

## The judge's noise

| version | noise | found, every frame | found, brightness 1 out | black table: clean / copies | noise copies PASS | count gate | flicker clause | strays that come and go (bright / dim) | of them stage 12's | cluttered-empty boxes per copy |
|---|---|---|---|---|---|---|---|---|---|---|
| Current | old | 168.08 | 172.5 | 5 / 9 11 9 8 7 9 |  |  |  | 22 (10 / 12) | 0 (0 / 0) | 0.2 0.4 0.4 0.4 0.4 1.4 |
| No-correction | old | 187.0 | 192.5 | 18 / 18 16 19 18 18 19 | 6 of 6 | PASS | PASS | 22 (7 / 15) | 9 (2 / 7) | 0.4 0.4 0.4 0.4 1.6 1.4 |
| No-correction+stage12-in-noise-units | old | not judged (the stop bar was hit in the scan, below) | | | | | | | | |
| With-correction | old | 192.61 | 198.5 | 22 / 18 19 20 20 19 22 | 6 of 6 | PASS | PASS | 25 (14 / 11) | 8 (3 / 5) | 0.6 0.8 1.85 0.4 0.6 0.2 |
| With-correction+stage12-in-noise-units | old | not judged (the stop bar was hit in the scan, below) | | | | | | | | |

## Clean photos, each new version against its base (`check.py --clean`)

| version | base | verdict | found | change | gained / lost | boxes off a barrel | on clean empty frames | on cluttered empty frames | black table |
|---|---|---|---|---|---|---|---|---|---|
| No-correction+stage12-in-noise-units | No-correction | not judged (the stop) | | | | | | | |
| With-correction+stage12-in-noise-units | With-correction | not judged (the stop) | | | | | | | |

## The what-if scan under the camera-matched noise (stage 12 alone with each rule; measuring, not a judged run)

Kept = of the distinct barrels only stage 12 finds in the base's flicker replay, how many some run still finds. Strays = stray boxes that come and go in that replay (11 runs a frame). Black table and empty frames: counted per frame on the judge's noise copies (the clean photo / copies 1 to 6; raw box counts, not the judge's weighted ones). The bar of PREREG.md: at least 95 % kept; the black table on the judge's copies at least 95 % of the base's in sum and not lower on the clean photo; and at least a third of stage 12's strays removed. The column says which part fails.

| base | rule | barrels kept | stage 12's strays (removed) | meets the bar | the version's strays (bright / dim) | found, flicker replay: clean / mean of 10 re-shots | black table, judge copies | boxes on empty frames, judge copies |
|---|---|---|---|---|---|---|---|---|
| No-correction | none `{}` | 20 of 20 | 19 (0) |  | 43 (10 / 33) | 410 / 408.4 | 18 / 22 18 20 19 20 23 | 0 / 3 4 5 1 4 4 |
| No-correction | background 2 (the rule, pre-registered) `{"background": 2.0}` | 16 of 20 | 13 (6) | no: barrels, black table, strays | 37 (10 / 27) | 409 / 405.9 | 17 / 21 16 18 17 19 21 | 0 / 3 4 4 1 4 5 |
| No-correction | background 1 `{"background": 1.0}` | 18 of 20 | 7 (12) | no: barrels | 31 (8 / 23) | 410 / 407.2 | 18 / 22 18 19 19 20 22 | 0 / 3 4 5 1 4 4 |
| No-correction | background 1.5 `{"background": 1.5}` | 18 of 20 | 9 (10) | no: barrels | 33 (9 / 24) | 410 / 406.9 | 18 / 21 17 19 17 20 22 | 0 / 3 4 6 1 4 5 |
| No-correction | background 3 `{"background": 3.0}` | 14 of 20 | 9 (10) | no: barrels, black table | 35 (10 / 25) | 408 / 405.0 | 17 / 20 15 17 17 18 19 | 0 / 3 5 4 1 4 5 |
| No-correction | background 4 `{"background": 4.0}` | 13 of 20 | 10 (9) | no: barrels, black table | 35 (10 / 25) | 408 / 404.9 | 17 / 20 15 17 17 18 19 | 0 / 3 5 5 2 4 5 |
| No-correction | both tests 1 `{"both": 1.0}` | 17 of 20 | 11 (8) | no: barrels | 35 (11 / 24) | 410 / 407.2 | 18 / 22 17 19 19 20 22 | 0 / 3 5 7 1 5 4 |
| No-correction | both tests 2 `{"both": 2.0}` | 15 of 20 | 12 (7) | no: barrels, black table | 36 (10 / 26) | 408 / 405.9 | 17 / 21 15 18 17 19 21 | 0 / 3 4 5 1 4 4 |
| No-correction | the limit alone 2 `{"limit": 2.0}` | 19 of 20 | 21 (-2) | no: strays | 45 (12 / 33) | 410 / 408.2 | 18 / 22 17 20 19 20 23 | 0 / 3 4 6 1 4 4 |
| No-correction | the limit alone 4 `{"limit": 4.0}` | 17 of 20 | 19 (0) | no: barrels, strays | 43 (8 / 35) | 410 / 408.0 | 18 / 22 17 20 19 20 23 | 0 / 3 4 4 1 4 4 |
| No-correction | within 12 units of the barrel's color `{"within": 12.0}` | 18 of 20 | 13 (6) | no: barrels, black table, strays | 37 (10 / 27) | 406 / 404.4 | 15 / 21 13 16 15 16 19 | 0 / 3 4 4 1 4 4 |
| No-correction | control, no noise model: a fixed distance of 0.8 x the limit `{"ratio": 0.8}` | 19 of 20 | 20 (-1) | no: strays | 44 (11 / 33) | 410 / 408.3 | 18 / 22 17 20 19 20 23 | 0 / 3 4 5 1 4 4 |
| With-correction | none `{}` | 35 of 35 | 23 (0) |  | 45 (15 / 30) | 425 / 420.7 | 22 / 23 20 20 22 24 23 | 2 / 6 6 6 8 6 6 |
| With-correction | background 2 (the rule, pre-registered) `{"background": 2.0}` | 23 of 35 | 7 (16) | no: barrels, black table | 33 (13 / 20) | 420 / 416.7 | 20 / 21 15 16 20 21 21 | 2 / 4 7 5 7 7 6 |
| With-correction | background 1 `{"background": 1.0}` | 31 of 35 | 9 (14) | no: barrels, black table | 34 (16 / 18) | 421 / 419.1 | 20 / 21 20 18 21 22 21 | 2 / 4 6 5 8 6 5 |
| With-correction | background 1.5 `{"background": 1.5}` | 26 of 35 | 10 (13) | no: barrels, black table | 35 (15 / 20) | 421 / 418.1 | 20 / 21 19 18 19 21 21 | 2 / 4 6 5 8 7 6 |
| With-correction | background 3 `{"background": 3.0}` | 19 of 35 | 5 (18) | no: barrels, black table | 32 (13 / 19) | 419 / 415.8 | 19 / 19 16 16 20 20 19 | 2 / 4 6 5 5 6 5 |
| With-correction | background 4 `{"background": 4.0}` | 18 of 35 | 6 (17) | no: barrels, black table | 32 (13 / 19) | 416 / 413.9 | 16 / 18 15 15 19 20 18 | 2 / 4 6 5 6 6 5 |
| With-correction | both tests 1 `{"both": 1.0}` | 30 of 35 | 10 (13) | no: barrels, black table | 34 (17 / 17) | 421 / 418.8 | 20 / 20 19 18 22 22 21 | 2 / 4 6 5 7 6 5 |
| With-correction | both tests 2 `{"both": 2.0}` | 22 of 35 | 4 (19) | no: barrels, black table | 30 (12 / 18) | 418 / 416.0 | 18 / 20 15 16 20 21 20 | 2 / 4 6 5 5 6 5 |
| With-correction | the limit alone 2 `{"limit": 2.0}` | 34 of 35 | 13 (10) | no: black table | 35 (15 / 20) | 424 / 420.3 | 21 / 22 19 20 22 24 23 | 2 / 5 6 5 5 6 6 |
| With-correction | the limit alone 4 `{"limit": 4.0}` | 26 of 35 | 13 (10) | no: barrels, black table | 35 (15 / 20) | 422 / 418.8 | 21 / 22 19 20 22 24 23 | 2 / 4 6 5 5 6 5 |
| With-correction | within 12 units of the barrel's color `{"within": 12.0}` | 24 of 35 | 17 (6) | no: barrels, black table, strays | 44 (16 / 28) | 419 / 414.2 | 16 / 17 12 14 16 16 18 | 2 / 5 6 5 8 6 6 |
| With-correction | control, no noise model: a fixed distance of 0.8 x the limit `{"ratio": 0.8}` | 34 of 35 | 14 (9) | no: black table | 37 (16 / 21) | 424 / 420.2 | 21 / 22 19 20 22 24 23 | 2 / 6 6 5 7 6 7 |
