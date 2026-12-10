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
