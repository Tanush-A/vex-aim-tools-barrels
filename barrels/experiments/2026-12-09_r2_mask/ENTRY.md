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
  +3.35, gate PASS. On today it misses the rule by one seed at the black table. N10S1: see below.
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

N10S1_TABLE

**On the real still frames** (55 frames with barrels, campus white, daylight): no version, base or fix, has a single
raw gap, one-frame box or big move. The 5 shown on/off are the tracker starting up. The real still evidence is thin
and only from the easiest place; it neither confirms nor refutes the lamp results.

**On the full recordings** (four of six move; the detector would be off while moving): see `rec.md`. With R1:
gaps 13 to 9, one-frame boxes 25 to 14, shown on/off 38 to 34, shown jumps 62 to 53 for `med3stick`. With today:
gaps 12 to 8, one-frame boxes 19 to 10, on/off 38 to 32, jumps 67 to 58. With N10S1 the full recordings barely move
(N10S1 is already steady there).

**Under the calibrated camera noise** (`flick_real.md`; every one of the 11 runs a re-shot copy):

FLICK_REAL_TABLE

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

FINAL_RECO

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
