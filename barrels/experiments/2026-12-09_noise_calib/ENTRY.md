# ENTRY (draft): calibrated photo noise — do the margins hold? (2026-12-09/10)

Branch `wip/exp-noise-calib` (from `wip/versions`, with `wip/exp-c1` merged for C1 and C1s). Plan: `PREREG.md`
(committed before any judged run; amendment 1 adds C1 and C1s). Train frames and the existing recordings only. No test
frame, no new data, brightness 1 in no fitted number. Nothing default changed: `today` still finds 168.08 of 219, the
stored `margins.json`, `flicker_margins.json`, `flicker.json` are untouched, `python -m pytest` 1067 passed. Nothing
merged into `wip/versions`, nothing pushed. Eval code: needs a walkthrough before it merges.

## Short answer

**The simulated noise does not match the real camera, and the margins do not hold.** The count margins barely move
(found +5.70 -> +5.42, -4.75 -> -4.75, boxes +6.17 -> +6.17), but two gate margins do (HOME boxes 1 -> 2, PALEWOOD
boxes 2 -> 4), and every flicker margin but one moves past its bound. Under camera-matched noise today itself
flickers much more (flickering barrels 15 % -> 27 %, shown on/off 2.8 % -> 8.1 %). **Two verdicts change, both in
the flicker clause: C1s and N10S1_live pass it under the old noise and fail it under the calibrated one, on one
number only: stray boxes that come and go.** No pass-rule verdict and no count-gate verdict changes.

## 1. Do the train frames share the recordings' noise structure? Yes (`structure.md`)

All 261 ordinary train frames and all 336 recorded frames are 640 x 480 PNGs decoded from the robot's JPEG stream (the
same `cv2.imdecode` in `robot.image_callback` for `tm save` and `tm rec`). The JPEG quantization steps of brightness
are the same (q01 12, q10 12-13, q11 13-14, q02 10-12, q20 14-16), and place by place equal to the recording at that
place. Both show an 8 px block grid (a step across a block border 3-8 times a step inside, on flat pixels) and the
same single-frame fine-residual correlation (0.70-0.77 at 1 px). So the audit's structure applies to the train frames.

## 2. The calibrated model (`src/barrels/camnoise.py`, every number in `PREREG.md`)

- Gain per frame: uniform, sd 0.685 % (the old one: 1.73 %). No drift term: one still photo has one gain; the
  sawtooth creep is a pattern in time and its spread is already in the gain sd.
- Pixel noise size by **kind of scene** and level. One table by level (the audit's) gave the campus stretches 2.6
  levels where they have 1.7: the dim lamp recordings are noisier at every level (4.2-5.0), at the same mean
  brightness (the camera turns its gain up). So: bright scenes, sd per channel by 32-level bin (about 1.1-1.4 on bright
  surfaces, 2.6-4.9 in dark and mid tones); dim scenes, B 6.06 / G 3.59 / R 3.74. The kind is read from the photo
  itself (spread of fine detail on flat pixels, under 1.43 = bright; almost black photos = dim). Train frames: 91
  bright, 170 dim.
- Shape: three Gaussian-blurred white noises (shares 0.33 / 0.45 / 0.23, sigma 0.6 / 2.3 / 13 px), half the variance
  shared by the three channels.

How well it reproduces the audit (`validate.md`; real / old / calibrated):

| | real | old | calibrated |
|---|---:|---:|---:|
| gain sd % | 0.685 | 1.678 | 0.680 |
| pixel sd, bright / dim scenes | 1.96 / 4.57 | 2.02 / 2.02 | 2.21 / 4.62 |
| alike 1 / 4 / 8 px, horizontal | 0.82 / 0.48 / 0.28 | 0 / 0 / 0 | 0.82 / 0.48 / 0.27 |
| alike 1 / 4 / 8 px, vertical | 0.76 / 0.36 / 0.17 | 0 / 0 / 0 | 0.74 / 0.35 / 0.19 |
| channels alike | 0.49-0.55 | 0 | 0.48-0.50 |
| sd of a 16 x 16 mean, bright / dim | 1.04 / 2.09 | 0.13 / 0.14 | 1.15 / 2.46 |
| inside / across an 8 px block | 0.88 / 0.46 | 0 / 0 | 0.82 / 0.82 (not modelled) |

The old model puts a 16 x 16 patch's mean 8 to 15 times too steady: that is what a band mean sees.

## 3. Old against new margins (`compare.md`; identity check held: the 46 noise-free neighbours gave exactly the stored changes)

| judge's margin | old | calibrated | holds (bound) |
|---|---:|---:|---|
| found, better above | +5.70 | +5.42 | yes (1.14) |
| found, worse below | -4.75 | -4.75 | yes |
| boxes off a barrel, worse above | +6.17 | +6.17 | yes |
| boxes off a barrel, better below | -1.60 | -1.60 | yes |
| empty frames with clutter | 3.60 | 3.60 | yes |
| each place | 1.00 | 1.00 | yes |
| gate HOME boxes | 1.00 | 2.00 | **no** |
| gate GLASS boxes | 2.00 | 1.60 | yes |
| gate PALEWOOD boxes | 2.00 | 4.00 | **no** |
| gate BATHROOM boxes | 1.00 | 1.50 | yes |

The headline numbers hold because they come from the joint number moves (set C), not from the noise. What re-shooting
does to today changes: the old noise always raised found (+0.2 to +5.7); the calibrated one moves it both ways
(-3.4 to +4.5) and puts more boxes off a barrel (+2.8 to +5.9, old +1.2 to +4.3).

| flicker margin | old | calibrated | holds (bound) | today, old noise | today, calibrated |
|---|---:|---:|---|---:|---:|
| steady barrels | 6 | 6 | yes | 331 | 297 |
| flickering share | 2.59 pts | 1.14 pts | **no** | 15.35 % | 26.85 % |
| edge moves | 2.25 pts | 1.60 pts | **no** | 26.82 % | 43.32 % |
| stray boxes that come and go | 6 | 11 | **no** | 22 | 36 |
| shown on/off | 2.25 pts | 0.85 pts | **no** | 2.82 % | 8.06 % |
| shown jumps | 0.26 pts | 2.23 pts | **no** | 11.60 % | 15.60 % |

Most of today's extra flicker is in the dim scenes (flickering 55 -> 99 of about 230), but the bright ones double too
(5 -> 10; edge moves 23 -> 41) although their pixel noise is no larger than the old model's (`split.md`).

## 4. The candidates against today (`compare.md`; both runs at the same code, after the merge)

| version | clean | seeds PASS of 6, old -> cal | count gate | flicker clause, old -> cal | changed |
|---|---|---|---|---|---|
| **C1s** | PASS +16.73 (184.81) | 6 -> 4 | PASS -> PASS | **PASS -> FAIL** (strays 36 -> 54, margin 11) | **flicker** |
| C1 | PASS +16.73 | 6 -> 6 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| R1 | PASS +9.59 | 5 -> 6 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| R1_live | PASS +9.59 | 5 -> 6 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| S3F | PASS +14.81 | 6 -> 5 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| N10S1 | PASS +21.09 | 6 -> 6 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| **N10S1_live** | PASS +21.09 | 6 -> 6 | PASS -> PASS | **PASS -> FAIL** (strays 36 -> 84) | **flicker** |
| R1A | PASS +15.31 | 6 -> 5 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| R1AP | PASS +18.56 | 6 -> 5 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| R1_HP | PASS +13.59 | 6 -> 5 | PASS -> PASS | FAIL -> FAIL (strays) | no |
| today_HP | NO CLEAR DIFFERENCE +5.08 | 2 -> 1 (majority NO CLEAR DIFFERENCE both) | PASS -> PASS | FAIL -> FAIL | no |

The clean verdict uses no noise; only its margin changes (+5.70 -> +5.42), and no clean verdict changes.

**C1s in detail.** Under the old noise it passes everything (184.81, six seeds PASS, count gate PASS, flicker PASS).
Under the calibrated noise: clean PASS, seeds 4 PASS and 2 FAIL (seed 3: boxes on empty frames with clutter 1.2 -> 5.4;
seed 4: found at home_white down by more than 1), count gate PASS, flicker FAIL on stray boxes only. Every barrel
number is better than today's under the calibrated noise too: steady 297 -> 369, flickering 26.9 % -> 12.6 %, edge
moves 43.3 % -> 17.4 %, shown on/off 8.1 % -> 4.9 %, shown jumps 15.6 % -> 8.7 %. Its strays are in the dim scenes
(42 of 54; bathroom tile 27, old 14); in the bright scenes it has 12, the same as today (`strays_by_scene.md`).
So the C1s failure rests on the dim-scene noise, the part of the model with the least evidence (13 frames).

## 5. Barrels coming and going on the still recordings (`rec_pred.md`)

| | come and go | flips | one-frame boxes | shown on/off | shown jumps |
|---|---:|---:|---:|---:|---:|
| real camera, 154 frames | 4 | 26 | 0 | 15 | 7 |
| old model | 0 | 0 | 0 | 12.66 | 0.33 |
| calibrated | 0.33 | 0.33 | 0.33 | 12.66 | 0 |

The 4 real ones are a barrel being pushed in r3 (not noise). Too few to tell the models apart: the recordings are
mostly a bright campus scene where today is steady under both.

## Recommendation (the PREREG rule for "a verdict changes")

Report both. Give verdicts under both noises until the dim-scene numbers are confirmed by a second recording session
(a 30-60 frame still burst at two lamp-lit places: wood desk, bathroom tile). Where they disagree only in flicker,
prefer the calibrated one: the structure (spatially alike noise, 8-15 times more movement of a patch mean) is the part
the old model gets most wrong, and it matters even in bright scenes. Do not adopt C1s on the old flicker PASS alone.
The stray-box count is the one number that flips verdicts; whether it should be a count with margin 11 or a share is
the open question from the flicker gate.

## Cautions

- The dim kind rests on 13 frames at 2 places; the black-table stretch is inside the camera's settling (gain sd 1.9 %).
- JPEG block structure, edge noise larger than flat noise, and the +0.20 frame-to-frame correlation are not modelled.
- Each copy carries the photo's own noise plus the model's (as with the old model).
- Pixels above 191 in bright scenes take the 160-191 value (thinly sampled).
- The calibrated model overstates bright-scene noise by about 12 % (2.21 against 1.96); a 16 x 16 mean by 10-18 %.
- The 9 calibrated candidate runs were made before the merge of `wip/exp-c1`; their boxes on every clean photo are
  the same after the merge (checked), and the old-noise runs of all 11 were made after it.
- Margins were measured with the reduced flicker plan (as the stored ones).

## Files

`PREREG.md`; `structure.py` (step 1); `calib.py` (measure, fit, tables, validate); `scenes.py`; `rec_pred.py` (step 5);
`split.py`, `strays.py`; `compare.py` (the tables). Options added, off by default: `--noise cal` in
`experiments/2026-12-01_noise_contrast/run.py`, `experiments/2026-12-09_flicker_gate/margins.py`,
`experiments/versions/check.py`; `noise=` in `flicker.measure` / `snapshot` / `measure_snapshot`. Results:
`results/2026-12-09_noise_calib/` (`baseline_cal/` holds the calibrated margins and today's calibrated flicker run).
