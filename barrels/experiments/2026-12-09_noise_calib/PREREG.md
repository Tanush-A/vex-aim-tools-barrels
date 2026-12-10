# Calibrated photo noise: do the margins hold? (2026-12-09) — written before any judged run

Branch `wip/exp-noise-calib` (from `wip/versions`). Asked by Tanush: "if the simulated noise does not match the real
camera, say so before judging anything else on those margins." Train frames and the existing recordings only. No test
frame. No new data. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is in no fitted number: the
model's numbers come from the recordings alone. Nothing default changes: the calibrated model is an option, off by
default (`--noise cal`), and every stored number (`margins.json`, `flicker_margins.json`, `flicker.json`) is untouched.

## Why

Every verdict is judged against margins measured with the old photo noise (`flicker.noisy`: one gain uniform
0.97..1.03 per frame, independent Gaussian noise of sigma 2 per channel). The burst audit of the still recordings
(`results/2026-12-09_r2_average/audit/audit.md`, `supp.md`, commit b0995a6; copied into this branch) found the size
about right and the structure wrong: real gain varies 0.69 % (old 1.73 %), real noise is alike between neighbours
(0.82 at 1 px, 0.28 at 8 px; old 0), so a band mean moves more than the old noise says, and the whole frame less.

## What was measured before this plan (no judged run; nothing on the judge)

1. **Same camera path** (`structure.py`, `results/2026-12-09_noise_calib/structure.md`). The 261 ordinary train frames
   and the 336 recorded frames are all 640 x 480 PNG, decoded from the robot's JPEG stream (`robot.image_callback`:
   `cv2.imdecode`, the same for `tm save` and `tm rec`). The JPEG fingerprint is the same: brightness quantization steps
   q01 = 12, q10 = 12-13, q11 = 13-14, q02 = 10-12, q20 = 14-16 in both sets, and place by place the same as the
   recording at that place (campus: q20 15 in both; black: 16 and 16; wood desk: 16 and 16). A block grid at 8 px in
   both (step across a block border 3 to 8 times the step inside, on flat pixels). The single-frame fine residual is
   alike 0.70-0.77 at 1 px and 0.31-0.48 at 2 px in both. So the audit's structure applies to the train frames.
2. **The real noise, wider than the audit's tables** (`calib.py measure`, `real.json`): the audit's 9 still stretches
   (154 frames), the supplement's residual (each frame fitted per channel as a * mean frame + b). Pooled: pixel sd 2.30
   (frames-weighted rms; the supplement's frames-weighted mean of sds is 2.14); alike at 1/2/4/8/16 px 0.82 / 0.67 /
   0.48 / 0.28 / 0.17 horizontally, 0.76 / 0.57 / 0.36 / 0.17 / 0.12 vertically; 0.88 inside an 8 px block, 0.46 across
   a border; channels alike 0.49-0.55; gain sd 0.685 %.
3. **The brightness table mixes two kinds of scene.** Per stretch, the campus recordings (a bright white table, 141
   frames) have noise 1.7-2.0 (1.0 at 160-191, about 2 in dark tones) and the dim lamp recordings (black table, wood
   desk: 13 frames) 4.2-5.0 at every level (`validate.md`, per stretch). One table by level, as the audit pooled it,
   gave the campus stretches 2.6 instead of 1.7 (a first try of the model, `calib.py validate`, before this plan; not
   kept). The camera keeps the mean brightness near 130 in both (wood desk 135, campus 132), so the difference is the
   camera's gain in dim light, not the pixel's level. The model therefore has two kinds of scene, read from the photo.

## The calibrated model (`src/barrels/camnoise.py`, `noisy_bgr_cal`; every number)

| part | number | from |
|---|---|---|
| gain per frame | uniform, sd 0.685 % (1 +- 1.187 %) | audit, pooled over the 9 stretches by frames (`audit.md`, "per-frame gain sd") |
| drift | none | one still photo has one gain; the sawtooth creep is a time pattern, and its spread is in the gain sd |
| time | none | each re-shot is independent (real lag-1 alike +0.20 is between consecutive frames only; see cautions) |
| scene kind | bright when the photo's fine detail on flat pixels has sd under 1.43, else dim; any photo with mean brightness under 50 is dim | fine_sd of the recordings: campus 0.84-0.86, black 2.30, wood 2.49 (`structure.md`); 1.43 = their geometric mean (`tables.json`); 50: the darkest recording is 84 and an almost black photo keeps no fine detail |
| bright: sd by the pixel's own level (32-level bins 0-31 .. 224-255), per channel | B 2.90 3.40 4.60 3.94 2.05 1.21 1.21 1.21; G 2.64 2.69 4.60 4.90 2.50 1.09 1.09 1.09; R 2.82 3.66 4.60 3.69 2.40 1.40 1.40 1.40 | the 7 campus stretches, variance pooled by pixels (the audit's way); a bin under 50k px in a channel takes the 3 channels pooled; under 50k px in all 3, the nearest bin that has them (`calib.py tables`) |
| dim: one sd per channel | B 6.06, G 3.59, R 3.74 | the black and wood stretches (13 frames), pooled by pixels; too few frames for a table, and their bins show no steady trend with level |
| rounding | 1/12 taken off each variance | the result is rounded to whole levels, which adds 1/12 |
| shape in space | sum of 3 white noises blurred by Gaussians: shares 0.325 / 0.446 / 0.229, sigma (x, y) (0.66, 0.54), (2.77, 1.86), (16.9, 9.4) px | fitted to the pooled correlations at 1, 2, 3, 4, 6, 8, 12, 16 px both ways (`calib.py fit`); the fewest parts within 0.05 at every lag: one part misses by 0.22, two by 0.08, three by 0.022 |
| channels | 51.3 % of the variance common to B, G, R | pooled channel correlation (0.552, 0.499, 0.487) |
| seeds | `default_rng([seed, crc32(frame name), 20261209])` | a stream of its own; the seeds used are those of the old runs (1..6 and 7..10 for the counts, 1..10 for flicker, 11..60 for the flicker margins) |

**How well it reproduces the audit** (`calib.py validate`, `validate.md`; each stretch's middle frame re-shot as many
times as the stretch is long, measured exactly like the real frames; real / old / calibrated):

| | real | old | calibrated |
|---|---:|---:|---:|
| gain sd % | 0.685 | 1.678 | 0.680 |
| pixel sd (gain removed), bright scenes / dim scenes | 1.96 / 4.57 | 2.02 / 2.02 | 2.21 / 4.62 |
| alike 1 / 4 / 8 px horizontal | 0.823 / 0.479 / 0.282 | 0 / 0 / 0 | 0.820 / 0.483 / 0.270 |
| alike 1 / 4 / 8 px vertical | 0.756 / 0.363 / 0.173 | 0 / 0 / 0 | 0.743 / 0.354 / 0.194 |
| alike inside a block / across a border | 0.877 / 0.462 | 0 / 0 | 0.821 / 0.815 (not modelled) |
| channels alike B-G / B-R / G-R | 0.55 / 0.50 / 0.49 | 0 | 0.49 / 0.50 / 0.48 |
| sd of a 16 x 16 square's mean, bright / dim | 1.04 / 2.09 | 0.13 / 0.14 | 1.15 / 2.46 |

The train frames read as 91 bright, 170 dim (`scenes.md`).

## What is re-measured (in this order, each with 4 processes)

1. `rec_pred.py`: boxes coming and going on the audit's still stretches, real against old against calibrated (step 5).
2. **The judge's margins** exactly as 2026-12-01: `experiments/2026-12-01_noise_contrast/run.py --noise cal --write
   --out results/2026-12-09_noise_calib/noise_floor_cal --margins-out results/2026-12-09_noise_calib/baseline_cal/margins.json`.
   Sets A (14 color steps) and D (20 contrast steps) and the 12 joint moves have no noise: **identity check**, their
   changes must equal those stored in `results/2026-12-01_noise_contrast/noise.json` to 1e-9; if they do not, the old
   noise is re-run with the same code (`--noise old --out .../noise_floor_old`) and old against new is read from the
   two runs of this branch. E = seeds 1..6, C = 12 joint moves + seeds 7..10, both with the calibrated noise. Rules 1-3
   as 2026-12-01, and the hard line on clean empty frames (0) as kept then.
3. **The flicker margins** as `margins.py` (reduced plan, the one that made the stored margins): `--noise cal --write
   --out results/2026-12-09_noise_calib/flicker_cal --margins-out .../baseline_cal/flicker_margins.json --today-out
   .../baseline_cal/flicker.json`. Today's run under the calibrated noise becomes the flicker baseline of the
   calibrated judging. Rule 3's old-yardstick check (60 of 391) is made only with the old noise; the rebuilt default must
   still give `detect_frame`'s records.
4. **The candidates**: `experiments/versions/check.py R1 R1_live S3F N10S1 N10S1_live R1A R1AP R1_HP today_HP --jobs 4`
   once with `--noise cal` (results `results/2026-12-09_noise_calib/versions_cal`; judge and gate with the calibrated
   margins, flicker against today's calibrated run with the calibrated flicker margins) and once with the old noise at
   the same git (`versions_old`), so that old against new is the same code. The gate's counts are on the photo itself
   (no noise); only their margins change.

## What counts as "the margins hold" (numbers fixed now)

- **Counts** (`margins.json`): found_gain (5.70), found_loss (4.75) and extra_rise (6.17) each move by less than
  max(1.00, 20 % of the old margin), i.e. by less than 1.14, 1.00 and 1.23; extra_fall (1.60) and cluttered_empty (3.60)
  by less than 1.00; every place margin and every protected-set margin by less than 1.00.
- **Flicker** (`flicker_margins.json`): steady (6) and strays (6) move by less than 2 barrels / boxes (max(1, 20 %) = 1.2,
  rounded up to whole units: less than 2 = at most 1); each share (2.59, 2.25, 2.25, 0.26 points) by less than
  max(0.50 points, 20 %).
- **Verdicts**: for each of the 9 candidates against today, none of these changes between the old and the calibrated
  judging: the clean pass-rule verdict; the verdict of the majority of the 6 noise seeds (and the count of PASS seeds is
  reported); the gate's counts (PASS / FAIL); the flicker clause (PASS / FAIL).
- **The margins hold** when every margin moves less than its bound above AND no verdict changes. "Margins move, no
  verdict changes" and "a verdict changes" are reported as such.

## What will be recommended (fixed now)

- Hold: keep the old margins; keep the calibrated model as a check for a verdict at the margin.
- Margins move but no verdict changes: report both; recommend the calibrated margins for new verdicts after a second
  recording session confirms the dim-scene numbers (13 frames).
- A verdict changes: report both and name the verdict; recommend that verdicts be given under both noises until the
  dim-scene numbers are confirmed, and the calibrated ones be preferred where they disagree only in flicker (where the
  structure matters most).

## Cautions known now

- The dim kind rests on 13 frames at 2 places (the black-table stretch is inside the camera's settling, gain sd 1.9 %).
- The JPEG block structure (alike 0.88 inside, 0.46 across a border) is averaged, not modelled.
- Noise on edges is larger than on flat pixels at the same level (`validate.md`, last table); the model uses level only.
- The re-shot is the photo plus model noise, so the copy carries the photo's own noise too (as with the old model).
- A sequence of re-shots is independent; the real camera's consecutive frames are alike +0.20.
- Bright pixels above 191 are thinly sampled in the recordings (bright kind: they take the 160-191 value).

## Amendment 1 (2026-12-10, 01:10; written while the first C1 run was starting, before any of its numbers were seen)

At the coordinator's request two more versions are judged the same way: **C1** and **C1s** (branch `wip/exp-c1`,
merged into this branch after the 9 calibrated runs). C1s reads the last 3 frames of a still camera: in `check.py` its
noise seeds pass k - 1 extra re-shot copies through `d.still([...])`, and its flicker replay forgets at each new photo
(`_fresh_per_photo`); both paths now take `--noise` (`fk.reshot`). The old-noise run of all 11 versions is made after
the merge. Check that the merge changed nothing for the 9: their boxes on the clean photos (`boxes.json`) before the
merge (calibrated run) and after it (old run) must be the same; if not, the 9 are run again under the calibrated noise.
The hold rules and the verdict list are unchanged; C1 and C1s are added to the verdict list.
