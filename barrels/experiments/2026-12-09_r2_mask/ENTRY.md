# R2, part "mask": why camera noise changes the color mask (2026-12-09)

Branch `wip/exp-r2-mask` (from `wip/versions`). Plan written before each judged run: `PREREG.md` (fix (c) added after
the measurements, before its first run). Train frames only. No test frame opened. No new data. Dave's two frames not
read. Brightness 1 is reported, never steered by. Nothing in `src/` changed: `pipeline.detect_frame` is untouched.

**Which noise the numbers use.** Unless a table says "calibrated", every number comes from the judge's synthetic noise
(`metric.noisy`: one gain from 0.97 to 1.03 per frame, then Gaussian noise of sigma 2.0 gray levels on every pixel and
channel on its own). The judge's noise was not changed. A second model, calibrated on the still recordings
(`realnoise.py`), gives a second opinion where marked.

## Short version

- **Why the mask changes.** A pixel is barrel color or not by four hard tests. Under lamp light and on dark tables a
  large share of barrel pixels sit right at one test's limit, so a noise of a gray level or two flips them. 72 % of
  the flips are two limits: **orange hue over 13** (lamp light turns orange toward yellow) and **blue hue under 103**
  (it turns blue toward green). On white tables in daylight 5 to 9 % of the barrel pixels flicker; on the wood desk
  under the lamp 42 %; on the black table and the ottoman 58 to 63 %.
- **Hue is jumpy where color is weak, as the formula says.** Hue moves by about 40 x noise / chroma, saturation by
  about 255 x noise / brightness. Measured over the 11 runs: 0.8 hue units at chroma 80 to 119, 3.2 at chroma under 30.
- **The mask is the door the noise comes in by.** With noise in the color step alone, 53 barrels flicker; with noise
  everywhere except the color step, 10 (today; 60 with noise everywhere).
- **The fix that works: use the stillness.** Read the middle value of the last 3 camera frames (median of 3), and let
  a painted pixel stay painted until its reading is 2 noise units past the limit ("sticky pixels", hysteresis in time).
  On R1 it meets every pre-registered condition: flickering barrels 45 to 28 (synthetic noise) and 55 to 26
  (calibrated noise), shown jumps 51 to 37, found unchanged on clean frames by construction, noise seeds +0.72 to
  +3.35, gate PASS. On today (60 to 39) and N10S1 (60 to 42) it cuts flicker as much but misses the rule by one noise
  seed each, both at the black table, where noise itself finds barrels for the base. Under the calibrated
  camera-shaped noise it halves flicker on all three bases (60 to 31, 55 to 26, 64 to 29) and found goes up.
- **What does not work:** pixel hysteresis in space (Canny-style seeds and a looser limit joined to them): more paint,
  stray boxes up 3.0 to 10.8 (FAIL) or 3.0 to 7.4, flicker barely down.

## 1. Is the fake noise real? (`still.py`, `noise.py`, `calib.py`)

**Which recordings are still** (measured: camera shift by phase correlation, share of pixels that change):

| recording | camera step per frame, median | camera drift, max | longest truly still stretch |
|---|---|---|---|
| campus r1_static | 0.03 px | 0.1 px | frames 11 to 53 (43) |
| campus r2_pan | 2.1 px | 152 px | none |
| campus r3_enter_leave | 0.03 px | 1.5 px | frames 48 to 59 (12; no barrel in view) |
| campus r4_hand_occlusion | 0.04 px | 0.9 px | frames 2 to 13 (12) |
| black table | 2.3 px | 196 px | none (2 frames) |
| wood desk | 3.7 px | 245 px | frames 0 to 3 (4) |

**Caution for earlier work:** the black-table and wood-desk recordings are not still scenes. The camera turns and a
hand passes through both (pictures checked). `2026-12-04_color/ENTRY.md` called them "the two recordings where
nothing should change". The only real still frames with barrels are the campus white table in daylight. There is no
real still recording under a lamp.

**Real noise against the judge's noise** (campus r1_static, 43 frames; wood desk, 4 frames):

| | real, daylight | real, warm lamp (4 frames only) | judge's synthetic noise |
|---|---|---|---|
| pixel noise on flat areas, B / G / R (gray levels) | 1.6 / 1.2 / 1.5 | **7.2** / 2.8 / 3.0 | 2.0 / 2.0 / 2.0 |
| pixel noise at edges | 5 to 6 | 7 to 10 | 2.0 |
| gain of a frame, spread | 0.7 % (frame to frame 0.4 %) | 0.2 % | 1.7 % |
| a pixel and its neighbour 1 px away, alike | 0.85 | 0.78 | 0.00 |
| 8 x 8 block mean against independent pixels | 6.2 (8 = one blotch) | 3.8 | 1.0 |
| a pixel's noise in two frames in a row, alike | 0.03 to 0.13 | (4 frames) | 0.00 |
| noise of the mean of 3 frames / one frame | 0.58 to 0.64 (ideal 0.58) | | 0.56 |

**Verdict:** the synthetic noise is **the wrong shape**, and **too strong in daylight but too weak under the lamp**.
The real camera sends JPEG pictures: its noise comes in blotches the size of a JPEG block, three times stronger at
edges, and under the warm lamp the blue channel is far noisier (the camera multiplies blue up to balance warm light).
In time, though, the real noise is close to independent from frame to frame: that is what fix (a) needs.

**A calibrated model for diagnosis** (`realnoise.py`, numbers picked by `calib.py` on the recordings, never on a train
frame): gain 0.6 %, Gaussian noise before packing (daylight 4.0 per channel; lamp B 24, G 6, R 6), then the picture
packed as a JPEG of quality 40 and unpacked. It matches the real neighbour likeness (0.87 against 0.85), the block
ratio (7.0 against 6.2) and the flat noise (1.1 to 1.4 against 1.2 to 1.6); it under-shoots edge noise (2.6 against
5.6). The lamp calibration rests on 4 frames of one recording.

## 2. The cause, measured (`cause.py`, `split.py`, `link.py`)

Pixels inside the truth boxes, every train frame played as the judge's 11 runs (synthetic noise).

| place and light | barrel pixels that flicker (today's color step) | within 2 noise units of a limit | the limit that says no most |
|---|---|---|---|
| home white, daylight | 5.7 % | 6.7 % | orange hue too low, saturation |
| campus white, daylight | 9.0 % | 11.1 % | saturation, blue hue too low |
| campus gray table | 13.1 % | 16.9 % | orange hue too low (65 %) |
| glass table, daylight | 8.2 % | 10.0 % | orange hue too low, orange saturation |
| pale wood, dim | 7.9 % | 10.0 % | orange hue too low |
| **black table, daylight** | **58.3 %** | **66.2 %** | orange hue too high (77 %) |
| lamp, bathroom tile | 20.3 % | 25.8 % | orange hue too high (70 %) |
| **lamp, black ottoman** | **62.5 %** | **69.4 %** | orange hue too high (70 %) |
| lamp, glass table | 3.9 % | 4.6 % | orange saturation |
| **lamp, wood desk (brightness 3, 6)** | **41.7 %** | **48.3 %** | orange hue too high 40 %, blue hue too low 36 % |
| all, brightness 1 left out | 22.3 % | 26.1 % | orange hue too high 50 %, blue hue too low 22 % |
| lamp, wood desk, brightness 1 (not a target) | 74.7 % | 82.2 % | orange hue too high |

A "noise unit" is how much the camera noise moves that reading at that pixel. On the hard places a third of the
painted barrel pixels are outside a limit on average and painted only when the noise pushes them in.

**Noise grows where color is weak** (hue spread over the 11 runs against chroma = max - min of the channels):

| chroma | 0 to 29 | 30 to 49 | 50 to 79 | 80 to 119 | 120 and up |
|---|---|---|---|---|---|
| hue spread (hue units) | 3.25 | 1.85 | 1.17 | 0.79 | 0.57 |
| 40 x 2.0 / chroma | 5.3 | 2.0 | 1.2 | 0.8 | 0.5 |

Saturation spread against brightness: 9.4 at brightness 40 to 69, 2.4 at 200 and up (255 x 2.0 / brightness: 9.3 and
2.2). Brightness under 40 and clipped channels play no part (0.1 % and 0.0 %).

**N10S1's color step** (corrected picture, wide windows in barrel-sized patches): 14.4 % of its painted barrel pixels
flicker (today 22.3 %). But 56 % of its "no" answers come from the patch rule, mostly "the patch is bigger than a
barrel": noise links a barrel's patch to speckle on the table, the joined patch is too big, and ALL its extension
pixels go at once. On the wood desk, bathroom and ottoman that is 55 to 62 % of the flips. This is a new hard switch,
on whole patches.

**The mask is the main door.** Barrels that flicker over the 11 runs (today, no tracker):

| noise everywhere (the yardstick) | noise only in the color step | noise only in the rest (stage 11, stage 12, frame edge) |
|---|---|---|
| 60 | 53 | 10 |

59 of the 60 flicker with one of the two alone; 53 with the color step alone.

**Flickering barrels have flickering paint.** Barrels found in all 11 runs: median 13 % of their paint flickers, 58 %
of the box painted in every run. Barrels that flicker: 45 % and 23 %. Never found: 53 % and 10 %.

**Noise also finds barrels.** With the judge's noise, found per frame goes up from 362 (clean) to 368.5 (mean of the
ten noisy runs), almost all of it at the black table (5 to 8.9) and the wood desk (79 to 82.1): pixels just outside a
limit are pushed in often enough to complete a stripe. With the calibrated camera noise it goes the other way (349).
This matters for judging a fix that removes noise (next section).

Pictures (left: the photo; right: the color mask over 11 runs; orange and blue = painted in every run; yellow 8 to 10
runs, magenta 4 to 7, white 1 to 3; green = truth boxes), under `results/2026-12-09_r2_mask/` (not in git: png):

- `flipmap_today_4A8B_window_light_core_01.png`: home daylight. The barrels are solid; only the outline flickers.
- `flipmap_today_4A8B_lampmid3_wood_core_01.png`: wood desk, lamp. The blue body is not painted at all; the orange
  stripe and body are speckled yellow, magenta and white.
- `flipmap_today_4A8B_lampmid6_ottoman_core_01.png`: ottoman, lamp. Most of the paint flickers.
- `flipmap_today_4A8B_window_black_cluster_01.png`: black table, daylight. The lit faces are too pale and too yellow
  to pass; only the rims and the reflections on the table are painted, and they flicker.
- `flipmap_n10s1_4A8B_lampmid3_wood_core_01.png`, `flipmap_n10s1_4A8B_lampmid6_ottoman_core_01.png`: the same with
  N10S1's color step: more paint, but whole patches come and go.

## 3. The fixes

Each fix is a version spec on three bases (`experiments/versions/specs/<base>_<fix>.json`), judged with
`check.py <base>_<fix> --base <base> --jobs 4`. The pre-registered rule (PREREG.md): a fix WORKS on a base when
(1) found holds: no FAIL on the clean frames or any of six seeds, and found not lower by more than 1.0 on the clean
frames and on the mean of the seeds; (2) the gate passes; (3) no box on a clean empty frame; (4) flickering barrels
(brightness 1 left out) drop by more than the square root of the base's count, and shown on/off and shown jumps do
not rise.

| fix | what it does | numbers |
|---|---|---|
| `med3`, `med5` | each pixel and channel reads the middle value of its last 3 (5) camera frames | k only |
| `avg3`, `avg5` | the plain mean of the last 3 (5) frames | k only |
| `hystA` | pixel hysteresis in space: today's pixels are seeds, pixels up to 2 noise units outside count when joined to a seed | sigma 2.0, 2 units |
| `hystB` | the same, centred: seeds 1 unit inside, kept up to 1 unit outside | sigma 2.0, 1 unit |
| `stick` | sticky pixels (hysteresis in time): a painted pixel stays painted until 2 noise units outside | sigma 2.0, 2 units |
| `med3stick` | `med3`, then `stick` | k, sigma, 2 units |

Averaging and sticky pixels read one still photo exactly as their base does (asserted by `selfcheck.py`): the clean
judge and the gate are the base's by construction. Under noise, seed s is k re-shot copies of the photo, the newest one
the copy the base reads.

**Results** (flicker: brightness 1 left out, synthetic noise, 11 runs through the 3-of-4 tracker; "seeds": change in
found against the base, min / mean, and the six verdicts: P pass, n no clear difference, F fail):

| version | clean: found (change), gained / lost, stray boxes | seeds: change in found min / mean, verdicts | seeds: stray, mean change | gate | flickering barrels (share) | edge moves over 10 % | shown on/off | shown jumps | the rule |
|---|---|---|---|---|---|---|---|---|---|
| today_med3 | 168.08 (+0.00), 0 / 0, 3.02 -> 3.02 | -5.19 / -2.38 nFnFnn | +0.14 | PASS (= base) | 60 -> 40 (15.3 -> 10.4 %) | 103 -> 77 | 17 -> 14 | 89 -> 69 | no: found |
| today_avg3 | 168.08 (+0.00), 0 / 0, 3.02 -> 3.02 | -4.56 / -0.92 nFFFnP | -0.54 | PASS (= base) | 60 -> 40 (15.3 -> 10.5 %) | 103 -> 74 | 17 -> 18 | 89 -> 71 | no: found, flicker |
| today_med5 | 168.08 (+0.00), 0 / 0, 3.02 -> 3.02 | -3.11 / -0.98 nFFnnF | +0.29 | PASS (= base) | 60 -> 37 (15.3 -> 9.7 %) | 103 -> 62 | 17 -> 13 | 89 -> 58 | no: found |
| today_avg5 | 168.08 (+0.00), 0 / 0, 3.02 -> 3.02 | -5.86 / -2.54 FFFnnF | -0.17 | PASS (= base) | 60 -> 33 (15.3 -> 8.7 %) | 103 -> 60 | 17 -> 18 | 89 -> 52 | no: found, flicker |
| today_hystA | 174.27 (+6.19), 21 / 12, 3.02 -> 10.83 | -3.23 / -0.52 FnFnFn | +6.26 | FAIL | 60 -> 57 (15.3 -> 14.4 %) | 103 -> 90 | 17 -> 32 | 89 -> 71 | no: found, gate, flicker |
| today_hystB | 173.16 (+5.08), 17 / 10, 3.02 -> 7.43 | -1.19 / +1.03 nnnnnn | +2.99 | PASS | 60 -> 53 (15.3 -> 13.5 %) | 103 -> 89 | 17 -> 21 | 89 -> 64 | no: flicker |
| today_stick | 168.08 (+0.00), 0 / 0, 3.02 -> 3.02 | +0.24 / +1.83 nnnnnn | +0.58 | PASS (= base) | 60 -> 58 (15.3 -> 14.8 %) | 103 -> 100 | 17 -> 24 | 89 -> 66 | no: flicker |
| today_med3stick | 168.08 (+0.00), 0 / 0, 3.02 -> 3.02 | -1.93 / +1.05 nFnnnn | +0.63 | PASS (= base) | 60 -> 39 (15.3 -> 10.1 %) | 103 -> 65 | 17 -> 15 | 89 -> 50 | no: found |
| R1_med3 | 177.67 (+0.00), 0 / 0, 3.72 -> 3.72 | -1.81 / +0.96 nnnnPn | +0.20 | PASS (= base) | 45 -> 27 (11.1 -> 6.8 %) | 70 -> 48 | 23 -> 15 | 51 -> 42 | **WORKS** |
| R1_avg3 | 177.67 (+0.00), 0 / 0, 3.72 -> 3.72 | -2.78 / +1.95 nPFnPP | -1.07 | = base | 45 -> 24 (11.1 -> 6.1 %) | 70 -> 49 | 23 -> 19 | 51 -> 42 | no: found |
| R1_med5 | 177.67 (+0.00), 0 / 0, 3.72 -> 3.72 | -7.14 / +0.35 nPFPnn | +0.14 | = base | 45 -> 21 (11.1 -> 5.3 %) | 70 -> 43 | 23 -> 22 | 51 -> 30 | no: found |
| R1_avg5 | 177.67 (+0.00), 0 / 0, 3.72 -> 3.72 | -4.50 / -0.34 nnFnnF | -0.51 | = base | 45 -> 26 (11.1 -> 6.6 %) | 70 -> 39 | 23 -> 21 | 51 -> 34 | no: found |
| R1_hystA | 184.03 (+6.36), 18 / 13, 3.72 -> 12.73 | +1.03 / +4.22 FPFFFn | +7.54 | not run | 45 -> 49 (11.1 -> 11.9 %) | 70 -> 61 | 23 -> 36 | 51 -> 56 | no: found, gate, flicker |
| R1_hystB | 186.64 (+8.97), 18 / 8, 3.72 -> 7.86 | +3.36 / +6.77 nPnPPn | +3.03 | PASS | 45 -> 41 (11.1 -> 10.0 %) | 70 -> 67 | 23 -> 30 | 51 -> 42 | no: flicker |
| R1_stick | 177.67 (+0.00), 0 / 0, 3.72 -> 3.72 | -0.56 / +4.62 PnnPPn | +1.47 | = base | 45 -> 49 (11.1 -> 12.0 %) | 70 -> 67 | 23 -> 31 | 51 -> 47 | no: flicker |
| R1_med3stick | 177.67 (+0.00), 0 / 0, 3.72 -> 3.72 | +0.72 / +3.35 nnnnPn | +1.02 | PASS (= base) | 45 -> 28 (11.1 -> 6.9 %) | 70 -> 44 | 23 -> 20 | 51 -> 37 | **WORKS** |
| N10S1_med3 | 189.17 (+0.00), 0 / 0, 2.72 -> 2.72 | -5.69 / +2.75 FPPnPn | -0.47 | = base | 60 -> 49 (13.9 -> 11.4 %) | 98 -> 82 | 31 -> 23 | 57 -> 65 | no: found, flicker |
| N10S1_avg3 | 189.17 (+0.00), 0 / 0, 2.72 -> 2.72 | -4.94 / +2.37 FPnnnn | -1.50 | = base | 60 -> 43 (13.9 -> 10.1 %) | 98 -> 72 | 31 -> 19 | 57 -> 56 | no: found |
| N10S1_med5 | 189.17 (+0.00), 0 / 0, 2.72 -> 2.72 | -4.69 / +2.34 FPnPPn | -1.81 | = base | 60 -> 35 (13.9 -> 8.2 %) | 98 -> 74 | 31 -> 21 | 57 -> 54 | no: found |
| N10S1_avg5 | 189.17 (+0.00), 0 / 0, 2.72 -> 2.72 | -2.31 / +2.41 nPnnnn | -1.68 | = base | 60 -> 35 (13.9 -> 8.3 %) | 98 -> 62 | 31 -> 17 | 57 -> 41 | **WORKS** |
| N10S1_hystA | 189.72 (+0.55), 13 / 8, 2.72 -> 8.63 | -6.23 / +2.20 FPPnnn | +2.76 | not run | 60 -> 47 (13.9 -> 10.9 %) | 98 -> 84 | 31 -> 27 | 57 -> 48 | no: found, gate |
| N10S1_hystB | 188.36 (-0.81), 11 / 9, 2.72 -> 7.86 | -7.67 / +1.53 FPnnnn | -0.09 | not run | 60 -> 45 (13.9 -> 10.4 %) | 98 -> 87 | 31 -> 26 | 57 -> 48 | no: found, gate |
| N10S1_stick | 189.17 (+0.00), 0 / 0, 2.72 -> 2.72 | -1.31 / +3.09 nPnnPn | +0.55 | = base | 60 -> 53 (13.9 -> 12.2 %) | 98 -> 100 | 31 -> 13 | 57 -> 49 | no: flicker |
| N10S1_med3stick | 189.17 (+0.00), 0 / 0, 2.72 -> 2.72 | -7.33 / +2.23 FPPnPn | -0.36 | = base | 60 -> 42 (13.9 -> 9.8 %) | 98 -> 67 | 31 -> 18 | 57 -> 48 | no: found |

**On the real still frames** (55 frames with barrels, campus white, daylight): no version, base or fix, has a single
raw gap, one-frame box or big move. The 5 shown on/off are the tracker starting up. The real still evidence is thin
and only from the easiest place; it neither confirms nor refutes the lamp results.

**On the full recordings** (four of six move; the detector would be off while moving): see `rec.md`. With R1:
gaps 13 to 9, one-frame boxes 25 to 14, shown on/off 38 to 34, shown jumps 62 to 53 for `med3stick`. With today:
gaps 12 to 8, one-frame boxes 19 to 10, on/off 38 to 32, jumps 67 to 58. With N10S1: gaps 3 to 7, one-frame boxes
8 to 4, shown on/off 25 to 31, jumps 76 to 79: a little worse while the camera moves (the median of 3 lags one frame
and the sticky pixels hold paint that has moved), which is when the detector would be off.

**Under the calibrated camera noise** (`flick_real.md`; every one of the 11 runs a re-shot copy):

| version | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 375 | 0.16 | 91 | 24 | 72 | 349.36 | 19.73 | 0 |
| today_med3 | 43 | 369 | 0.1165 | 62 | 24 | 48 | 351.27 | 19.0 | 0 |
| today_med3stick | 31 | 366 | 0.0847 | 45 | 15 | 24 | 352.0 | 21.09 | 0 |
| R1 | 55 | 391 | 0.1407 | 77 | 21 | 43 | 368.0 | 23.18 | 0 |
| R1_med3 | 40 | 390 | 0.1026 | 53 | 25 | 31 | 371.36 | 22.45 | 0 |
| R1_med3stick | 26 | 386 | 0.0674 | 33 | 14 | 14 | 370.64 | 24.91 | 0 |
| today_avg5 | 32 | 366 | 0.0874 | 48 | 17 | 32 | 352.45 | 17.18 | 0 |
| R1_avg5 | 29 | 383 | 0.0757 | 40 | 16 | 22 | 370.18 | 19.64 | 0 |
| N10S1 | 64 | 421 | 0.152 | 93 | 30 | 59 | 393.27 | 14.73 | 0 |
| N10S1_med3stick | 29 | 414 | 0.07 | 50 | 13 | 43 | 398.45 | 19.18 | 0 |
| N10S1_avg5 | 33 | 410 | 0.0805 | 53 | 15 | 38 | 394.91 | 12.27 | 0 |

Under the camera-shaped noise every base flickers about as much as under the judge's noise (today 60, R1 55, N10S1 64),
and `med3stick` roughly halves it on all three (31, 26, 29), with shown jumps 72 to 24, 43 to 14 and 59 to 43, and
found up, not down (349.4 to 352.0, 368.0 to 370.6, 393.3 to 398.5 per run). The cost: boxes off a barrel go up a
little (19.7 to 21.1, 23.2 to 24.9, 14.7 to 19.2, summed over all frames per run). `avg5` cuts about as much with
fewer stray boxes, but waits 5 frames and leaves a ghost of anything that moves.

## 4. What the numbers say

- **Averaging the last frames works on the cause.** It cuts barrel-pixel flicker (today 22.3 % to 14.1 % with `med3`,
  9.0 % with `avg5`) and flickering barrels by a third on every base.
- **Why it still fails the rule on today (and N10S1).** Noise itself finds barrels on the black table (5 to 8.9 a
  frame) and the wood desk. Averaging takes away noise, and with it that bonus, so on some seeds found drops at the
  black table by more than the place margin. Against the clean photo nothing is lost. Under the calibrated camera
  noise the bonus does not exist (found 349 under that noise against 362 clean) and averaging gains found. The rule
  was applied as written; this is the reason, not an excuse.
- **Sticky pixels make averaging keep the found barrels.** A pixel that was painted stays painted through a dip of
  up to 2 noise units, so weak paint builds up over a few still frames instead of blinking. Alone it adds paint but
  hardly cuts flicker under the synthetic noise (60 to 58 on today); after `med3` it keeps `med3`'s flicker cut and
  gives back found (seeds mean -2.38 to +1.05 on today, +0.96 to +3.35 on R1). Under the calibrated noise it is the
  bigger part of the cut (today 60 to 43 with `med3`, 31 with `med3stick`).
- **Pixel hysteresis in space does not work.** It paints more (tables beside barrels), stray boxes double or treble,
  and flicker drops by less than chance. The real camera's noise comes in blotches (neighbours 0.85 alike), so
  "ask the neighbours" cannot average it away there either. Side note: `R1_hystB` is a clean PASS (+8.97, 18 gained,
  8 lost; seeds +3.36 to +6.77; gate PASS) with stray boxes 3.72 to 7.86. It is a color-window change, not a flicker
  fix; whoever owns the color windows may want it.

## 5. Recommendation

**Recommend one mechanism: use the stillness, `med3stick`** (the middle of the last 3 frames, then sticky pixels).
It is the one general fix that cuts flicker on every base, keeps found on clean frames by construction, and has no
number fitted on train frames.

| base | flickering barrels (synthetic) | shown on/off | shown jumps | seeds | the pre-registered rule | flickering barrels (calibrated noise) |
|---|---|---|---|---|---|---|
| today | 60 -> 39 | 17 -> 15 | 89 -> 50 | -1.93 / +1.05, one FAIL (seed 2, black table) | missed, by one seed | 60 -> 31 |
| R1 | 45 -> 28 | 23 -> 20 | 51 -> 37 | +0.72 / +3.35, no FAIL | **meets it** | 55 -> 26 |
| N10S1 | 60 -> 42 | 31 -> 18 | 57 -> 48 | -7.33 / +2.23, one FAIL (seed 1, black table) | missed, by one seed | 64 -> 29 |

Plain `med3` also meets the rule on R1, and `avg5` on N10S1. No arm meets it on all three bases. The misses are all
the same thing: a seed where noise found extra barrels on the black table for the base.

**What it does, in plain words** (for the walkthrough):
1. *Median of 3.* The robot stands still while the detector runs, so the last three camera frames show the same scene.
   For each pixel and each color channel, take the middle one of its three values. Camera noise is different in every
   frame; the middle value throws away the odd one out. The noise left is about two thirds of one frame's. A hand or
   barrel that moves in one of the three frames leaves no ghost (the middle value ignores the one frame it is in);
   the picture is one frame late.
2. *Sticky pixels.* The color step still asks its four questions (hue low limit, hue high limit, saturation floor,
   brightness). New: a pixel that was painted on the last frame stays painted as long as its reading is less than 2
   "noise units" past the limit; to come back after it falls out, it must pass the limit itself. A noise unit is how
   much camera noise moves that reading at that pixel: hue moves more where the color is weak (40 x 2 / chroma),
   saturation more where the pixel is dark (255 x 2 / brightness). This is how a thermostat avoids clicking on and
   off: two thresholds, one to switch on and one to switch off.
3. *Nothing else changes.* The detector, stage 11 and stage 12 read the steadier picture and the steadier mask.
   The very first frame of a still scene is exactly today's answer (no memory yet).

**Where it would go live** (not built in `live/`; the wrapper is `tavg.Still` + `maskx.segment(kind="sticky")`, run
by name as `R1_med3stick`): in `worldmap_bridge.BarrelDetectorHook.on_image`, where the camera frame becomes a
`pipeline.Frame`: keep the last 3 frames, pass their middle to `detect_frame`; keep the last frame's two candidate
masks for the sticky rule inside the color step (`pipeline.segment` would need an off-by-default `memory` argument).
Empty both when the robot starts to move (the detector is off then anyway). Cost: one median of three 640 x 480 images
and one extra comparison per pixel, a few milliseconds.

**Before adopting:** a check on a real still scene under a lamp (no such recording exists: a 10-second `tm rec` of a
still scene on the wood desk under the warm lamp would settle whether the lamp's real noise behaves like the
simulation); and a way for the judge's seeds not to reward noise itself (see Cautions).

**Not recommended:** pixel hysteresis in space (`hystA`, `hystB`), plain sticky pixels without the median, means
over 5 frames (more lag, no better than `med3stick` on the rule).

## Cautions

- Every judged number uses the judge's synthetic noise unless marked calibrated. That noise is the wrong shape (no
  JPEG blotches, no edge noise) and the wrong size (too strong in daylight, too weak in the lamp's blue channel).
- The calibrated model is fitted on one daylight recording (43 frames) and 4 frames of one lamp recording.
- No real still recording under a lamp exists. The lamp results rest on simulated noise only.
- Choices made in-sample: `med3stick` was added after the measurements of part 2 (pre-registered before its first
  judged run). Picking `med3stick` over `med3` among the arms was done on the train frames. k = 3, sigma 2.0 and
  2 noise units were set before any run; none was tuned.
- The averaged runs of the 11-run replay overlap (run i and i + 1 share 2 of 3 copies). That is how it would run live,
  but it makes consecutive runs alike, which by itself lowers the flicker count somewhat against the base.
- A fix that removes noise is judged against a base that profits from noise at the black table: the seed rows mix the
  two effects.
