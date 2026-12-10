# PREREG — R2: averaging frames on a stopped robot (2026-12-09)

Branch `wip/exp-r2-average` (from `wip/versions` 1200a9e). Tanush's request (R2, flicker): "try averaging a few frames
before the color step. The detector only runs while the robot is stopped, so averaging is allowed. Measure how much
of the flicker it removes on its own and together with the gradual switches." Widened the same day to the research
report's rank 1 (`docs/reports/RESEARCH-2026-12-09-shape.md`, section 6 and section 7 rank 1): a burst audit of the
real camera noise first, then a guarded mean of four frames.

Rules kept: train frames and the existing recordings only; no test frame; no `robot_snap*`; no new data; nothing
learned. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is never used to pick a number; every
table is shown with and without it. Averaging changes the picture the detector reads, so under the 2026-12-02 rule it
is image correction: a candidate, judged like anything else, off by default.

This file has two parts. **Part A** (the burst audit) is written and committed before the audit runs. **Part B** (the
averaging arms and the judged run) is appended and committed after the audit table exists and before the first
judged run. Part A fixes the formulas from which Part B's guard limits are computed.

## Part A — the burst audit (measuring only; written before it runs)

**Question.** Does the simulated photo noise of the judge (`experiments/2026-12-03_flicker/metric.py`, `noisy`: one
gain per frame uniform within ±3 %, then independent Gaussian pixel noise sigma 2.0 per channel, rounded to 8 bits)
match the real camera, in size and in structure, on the recordings we own? Does the real camera give frames that
averaging can help (distinct, not already correlated in time, exposure that settles)?

**Data.** The six `tm rec` clips under `data/recordings/` (gitignored, about 6 frames a second, 48 to 63 frames each):
`2026-11-07_campus/{r1_static, r2_pan, r3_enter_leave, r4_hand_occlusion}`, `2026-11-16_wood/rec_*`,
`2026-11-16_black/rec_*`. Each clip's `frames.json` gives the time and the camera's own `frame_count` per frame.
A look at contact sheets (one in twelve frames) before writing this: `r1_static` is a still camera (people move in the
background, above the horizon); `r4` has a hand coming in and out; `r3` has a barrel pushed through; the wood and black
clips have a hand and the camera or the barrels moving in places. So still stretches are found by a rule, below.

**Still stretches (rule fixed here).** For each pair of consecutive frames: (1) the image shift from
`cv2.phaseCorrelate` on the gray frames (Hanning window); (2) the gray frames blurred with a 9 × 9 box and taken every
4th pixel, rows 50 and below only (the rows the detector reads); their difference minus its median. The pair is
**still** when the shift is at most 0.5 px and at most 0.2 % of those pixels change by more than 20 gray levels. A
still stretch is a maximal run of frames in which every consecutive pair is still, at least 6 frames long. (20 levels
after a 9 × 9 blur is far above any pixel noise; a hand, a pushed barrel or a pan trips it.)

**Measured per clip and per still stretch** (rows 50 to 479, the detector's rows, unless said):

1. **Repeats.** Share of consecutive pairs with every pixel identical; share with the same `frame_count`; the
   `frame_count` step between recorded frames (how many camera frames apart they are).
2. **Frame means.** Each channel's mean (B, G, R) per frame, whole frame. The per-frame gain against the stretch's mean
   frame (least squares, one number per frame) and its standard deviation; the simulator's gain has a standard
   deviation of 3 % / √3 = 1.73 %.
3. **Settling.** For every still stretch that starts right after a disturbed pair (the hand left, the camera stopped):
   the first frame from which every channel mean stays within max(1.5 levels, 1 %) of the stretch's final value (the
   median of its last 3 frames). Reported in frames and seconds. The hand clip `r4` gives the exposure's reaction.
4. **Pixel spread over time.** Residual r_t(x) = frame_t(x) − (frame_t's channel mean) − (the pixel's mean over the
   stretch of the same). Its standard deviation over time per pixel, pooled per channel and per brightness bin (the
   pixel's mean value: 0–31, 32–63, …, 224–255). Pixels with any |r| > 30 are counted as motion and left out (their
   share is reported). The whole-frame part: the standard deviation of the channel means over the stretch, compared
   with the pixel part.
5. **Spatial correlation.** Correlation of r_t at (x, y) with r_t at (x + d, y) and (x, y + d), d = 1, 2, 4, 8; and for
   d = 1 horizontally, pairs that straddle an 8-pixel JPEG block border against pairs inside a block.
6. **Temporal correlation.** Correlation of r_t(x) with r_{t+1}(x), and its expected value for independent noise
   with the per-pixel mean removed over n frames, −1/(n − 1). Also measured directly: the spread of the means of
   non-overlapping groups of 4 consecutive frames over the single-frame spread (√(1/4) = 0.5 for independent noise).
7. **Detector flicker on the real still stretches.** `today` (`pipeline.detect_frame`) on every frame of every still
   stretch. With no labels on the recordings, a "barrel" is a cluster of boxes over the stretch (same color, on each
   other: `counting.is_on`). Counted: clusters present in some frames and not in others ("come and go"), the flips
   (per cluster the smaller of frames with and frames without), one-frame boxes, and with the live tracker
   (`tracker.Tracker`, 3 of 4) restarted at the stretch's first frame: shown on/off changes and shown jumps
   (an edge moving more than 10 % of the box height between frames).
8. **The simulator's prediction of 7.** For each still stretch of n frames: three source frames (its first, middle and
   last), each played as n simulated frames (`noisy` with seeds 1..n) through `today`, counted the same way. The
   same at half the simulator's noise (gain within ±1.5 %, sigma 1.0) as the model of a mean of four frames.
   Statistics 4 to 6 are also computed on the simulated stretch from the middle frame, so real and simulated sit in
   one table.

**Verdict words, fixed here.**
- *Size matches* when the real pooled pixel spread (4) is between 0.67 and 1.5 times the simulator's (measured on the
  simulated stretch the same way), and the real gain spread (2) is between 0.5 and 2 times 1.73 %.
- *Structure matches* when the real neighbour correlation (5, d = 1) is below 0.3 and the bias-corrected temporal
  correlation (6) is below 0.3. Otherwise it is reported as differing, and how.
- *Flicker prediction matches* when the simulator's come-and-go count (8, mean over the three sources), summed over the
  still stretches, is between 0.5 and 2 times the real count (7); with fewer than 5 real come-and-go clusters in all,
  the word is "too few to tell".

**Stop conditions (from the report; numbers fixed here).** The averaging arms of Part B are not built, and the result is
reported as negative, if any of these holds on the still stretches:
- **S1 frames repeat:** more than 10 % of consecutive still pairs are pixel-identical or share a `frame_count`.
- **S2 already correlated in time:** the bias-corrected lag-1 temporal correlation of the residuals is above 0.5, or
  the measured spread ratio of 4-frame means (6) is above 0.75 (averaging four would remove less than a quarter of the
  noise, where independent noise loses half).
- **S3 the exposure never settles:** in more than half of the still stretches of at least 10 frames, the channel means
  have not settled (3) before the stretch's last 4 frames; or the static clip's still stretch has channel means whose
  range exceeds 3 % of their level.
- **S4 (judged in Part B):** flicker on the real still stretches does not fall by more than the margin written in Part B.

**Guard limits for Part B, as formulas fixed now** (the numbers are filled in from the audit):
- *Channel-mean limit* L_mean = 3 × the standard deviation of the frame-to-frame change of a channel mean, pooled over
  channels and the still pairs of all clips, but at least 0.5 levels. A new frame whose channel mean (any of B, G, R)
  differs from the mean of the buffered frames' channel means by more than L_mean resets the buffer to the new frame.
- *Region limit* L_reg = 5 × the standard deviation over time of a region's mean residual (regions: a 8 × 6 grid of
  80 × 80 px; residual after the frame's channel means are removed), pooled over the still stretches, but at least 2
  levels. When any region's range (max − min over the buffered frames plus the new one) exceeds L_reg, the buffer is
  reset to the new frame.

**Outputs.** `results/2026-12-09_r2_average/audit/` (`audit.json`, `audit.md`); the script is
`experiments/2026-12-09_r2_average/audit.py`. Nothing in the repo is changed by the audit.

**Limits stated now.** The clips are about 6 frames a second with 1 to 2 camera frames between recorded frames, so
they cannot show whether lamp bands from mains flicker move between consecutive camera frames, and the temporal
correlation measured is at the recorded spacing, not the live one. They are three daylight or room scenes (campus
window light, a wood desk, a black table); no lamp scene and no dim scene was recorded. The train frames are single
photos, so found per placement cannot be judged on real bursts.

## Part B — the averaging arms and the judged run (written after the audit, before any judged run)

**What the audit found** (`results/2026-12-09_r2_average/audit/audit.md`, `supp.md`; commit b0995a6). No stop condition
fired: no repeated frames (S1: 0 %); temporal correlation +0.22 and a 4-frame mean keeping 0.62 of the noise (S2:
under 0.5 and 0.75); the exposure settles in 5 of 6 long stretches and the static clip ranges 2.5 % (S3: under 3 %).
Verdict words: size does not match (the pixel spread does, 2.1 to 2.3 levels against 2.0 to 2.2, but the gain
spread is 0.69 % against the simulator's 1.73 %); structure does not match (neighbour correlation 0.82 / 0.76);
flicker prediction "too few to tell" (no barrel comes and goes from noise on a still stretch with today; the four that
do in `r3` are a barrel being pushed, seen by eye, which the still rule let through).

**Guard limits** from the Part A formulas: L_mean = 2.32 levels, L_reg = 10.40 levels (`frameavg.AvgConfig` defaults).
On the recordings the guard resets on 109 of 165 moving pairs and on 30 of 165 still pairs (`check_avg.py`).

**The wrapper** (`src/barrels/frameavg.py`, `experiments/2026-12-09_r2_average/avgwrap.py`; spec key `"avg"`, read in
`arms.make`, so it composes with any version). Mean of R, G, B as floats over the buffer, rounded once to 8 bits
(every later step reads 8-bit pictures; the rounding, 0.29 levels, is well under the noise left after four frames).
The first frame of a scene is used alone, then the mean of 2, 3, 4. The buffer is emptied by the guard, by
`reset()`, and by a new `make` (each train frame in the yardstick).

**Arms** (versions in `experiments/versions/specs/`, written by `register.py`), for each base B in today, R1, R1_live,
N10S1_live: `B` (one frame), `B_avg4` (guarded mean of 4: the main arm), `B_lr4` (no pixel changed: stage 11 reads the
mean of its channel log((R+8)/(B+8)) over the same guarded 4 frames; everything else reads the newest frame). Extra
rows for today only: `today_avg2`, `today_avg8` (guarded), `today_avg4ng` (no guard). The box vote the tracker already
does is in every row: "flickering" and "edge moves" are the raw detector, "shown on/off" and "shown jumps" are after
the tracker (3 of 4; `_live`: hold 3).

**Still-frame yardstick** (`yard.py`). Each train frame (all 261; tables with and without brightness 1) is its own
still scene: 7 warm-up frames (seeds 101 to 107, not counted) then 10 counted frames (seeds 1 to 10). No clean frame
anywhere. Every arm sees exactly the same frames. The tracker runs through all 17. The warm-up is reported apart: found
and shown per frame index 1 to 7. Three noise models, fixed now:
- **real** (the main one): built from the audit: gain within ±1.2 % (sd 0.69 %), pixel noise sd 2.0, blurred white
  noise (Gaussian, sigma 1.06 px: neighbour correlation 0.79), each frame's noise 0.27 × the previous one's plus fresh
  noise (checked: lag-1 correlation +0.24, a mean of 4 keeps 0.60). Its limits: the real correlation falls off more
  slowly with distance (0.48 at 4 px against 0.06 here), the real noise is larger in mid and dark tones, and the
  exposure sawtooth is not modelled.
- **full**: the judge's model (gain within ±3 %, sigma 2.0, independent). Its gain jitter will often trip the guard
  (a 3 % gain is about 4 levels on a mid-gray frame against L_mean 2.32): reported as guard resets.
- **half**: gain within ±1.5 %, sigma 1.0, independent: what the mean of four independent frames would be. One frame
  per arm, the bases only (the coordinator's "noise seeds at half sigma" run). It is the best case for averaging.

**Recordings** (`yard.py`, real frames): every still stretch of the audit, a fresh detector and tracker at its first
frame, counted from its 4th frame on for every arm. The `r3` stretches (a barrel moving) are reported apart, as a
test of ghosting and lag; the truly still ones are `r1_static`, the three `r4` stretches, `black[0:7]`, `wood[0:6]`.

**What counts as "helps"** (per base; brightness 1 left out; the real model):
- *Flicker*: flickering barrels (found in some and not all of the 10 counted frames, of those found at least once)
  fall by at least 25 % against the same base on one frame. Under 10 %: "no effect"; between: "small".
- *No harm*: found (mean over the 10 counted frames) not lower by more than 2.0 frame-barrels; boxes off a barrel
  (mean) not higher by more than 1.0; no box on a clean empty frame.
- *S4, the real clips*: on the truly still stretches, come-and-go clusters plus shown on/off must fall by at least 3
  and by at least 30 % against the same base. If the base has fewer than 3 there, the clips cannot show a fall and
  S4 is reported as "not shown on real frames" (the report's stop condition: the real clips do not confirm the
  simulation). Averaging must also add no come-and-go cluster and no shown on/off change on those stretches.

**Causes.** For today and N10S1_live, every barrel that flickers on one frame is put in one of: removed by averaging;
left. For the left ones, the cause is traced on the frames it is lost (as `2026-12-04_color/flick_cause.py`): the box
moves across a rule's tolerance (edge or side rule), the color step loses a color, or stage 11 falls under one of its
thresholds. The biggest groups are named with example frames.

**Design points.** (1) Fairness: the counted frames are noisy only and identical across arms; the warm-up is
reported apart. (2) Real noise: the audit and the real model above; the recordings weighed as the most real evidence.
(3) The clean judge and the gate are unchanged by construction (first frame alone); checked on 20 train frames per
base (`check_avg.py`: identical for today, R1, N10S1_live, both arms), not by a full run. `check.py` now resets an
averaging version before every still photo, and warns that its flicker run (which starts with the clean photo)
flatters an average. (4) Cost: about 2 ms a frame for k = 4 (shared machine); delay: 3 more frames after the stop,
at the live rate (the camera ran 6 to 10 frames a second in the clips; the laptop pipeline about 12 a second for
today) about 0.25 to 0.5 s.
