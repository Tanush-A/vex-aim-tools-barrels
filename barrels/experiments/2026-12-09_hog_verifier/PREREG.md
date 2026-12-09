# R6, shape research rank 5: a linear template on edge-direction histograms (HOG) as a verifier (plan; 2026-12-09)

**Asked by:** Tanush's go, 2026-12-09 (`docs/TODO.md` R6; `docs/reports/RESEARCH-2026-12-09-shape.md`, sections 3, 4
and 7, rank 5). Written and committed before any judged run. Branch `wip/exp-r6-hog`; nothing is merged into `barrels`;
no main code (`src/barrels/`) is changed. Everything is in this folder; outputs in `results/2026-12-09_hog_verifier/`.

**Rules of this experiment.** Train frames only (`splits.load_splits()["test"]` is never opened; the judge refuses
it anyway). Brightness 1 frames (`lamp*1_`, 30 frames) are never used for fitting anything and are left out of the
in-scope verdicts; brightness 3 is in. Dave's `robot_snap*` frames are never used. The verifier ONLY removes boxes:
the verified version's boxes are always a subset of the unverified version's boxes on the same photo.

## Hypothesis

A gray-level HOG template, fitted in closed form on the labelled train barrels, scores barrel boxes above the boxes
the detectors draw on nothing (the jar, lozenges, sticky notes, clutter), so it removes a useful share of the boxes not
on a barrel while losing at most a few true boxes. Learning curves: the curve against the number of instances is flat
from 200 on, and the curve against the number of places still rises at 9 places (research report, section 3: the
over-fitting evidence is about places, not counts).

## The detector versions verified

Run from branch `wip/exp-r4-half` at commit `6339508` (a detached worktree; `experiments/versions/versions.py`,
`make(name)`), never committed to:

| version | what | why |
|---|---|---|
| `today` | `pipeline.detect_frame` | the default |
| `today_H0` | today + stage 11 on half-hidden barrels, no structure check (R4's reference) | a looser proposer: stage 11 on half-hidden barrels |
| `N10S1` | S3F + wider color windows in barrel-sized patches + side blend (2026-12-04) | the wider-windows candidate |
| `N10S1_H0` | N10S1 + the half pass, no check | the loosest proposer |

Each version is run once on all 261 ordinary train frames, clean and on photo-noise seeds 1 to 6
(`experiments/2026-12-03_flicker/metric.py`, `noisy`), and its boxes are stored (`collect.py`). Every later step reads
the stored boxes; the verifier re-reads the photo (clean or the same noisy photo) to compute its features.

## Step 1: measure first (no learning)

Per place and version, on the clean train frames with brightness 1 left out: true boxes (state found or off),
boxes not on their barrel split as on nothing / a second box / wrong color, boxes on empty frames. Boxes on nothing are
the most a shape verifier can remove (a second box or a wrong-color box sits on a barrel and looks like one).

## Step 2: the verifier, every number fixed here

- **Crop:** the box widened by 20 % of its width on the left and on the right and by 20 % of its height at the top
  and the bottom (the patch is 1.4 w by 1.4 h); parts outside the frame are filled by repeating the edge pixel.
- **Gray:** OpenCV BGR to gray (the same weights), as floats 0 to 1, no gamma.
- **Resize:** to 40 x 40 pixels (INTER_AREA when shrinking, INTER_LINEAR when growing).
- **Gradient:** the filter [-1, 0, 1] in x and y, no smoothing; unsigned direction, 0 to 180 degrees.
- **Cells:** 4 x 4 pixels, so 10 x 10 cells. **Orientation bins:** 9 of 20 degrees, each pixel votes its gradient
  size into its two nearest bins (linear in the angle).
- **Blocks:** 2 x 2 cells, stride one cell (9 x 9 blocks), L2-Hys (L2 norm, clip at 0.2, L2 again). 2916 numbers.
- **Template (Hariharan, Malik, Ramanan 2012, closed form):** w = (S + lambda I)^-1 (m_barrel - m_background), S and
  m_background the covariance and mean of the negatives, lambda = 0.1 x the mean of the diagonal of S. One template
  for both colors (the gradient is unsigned, so a blue stripe on orange and an orange stripe on blue give the same
  edges). Score = w . x.
- **Positives:** the labelled boxes (`io.load_boxes`) of the training frames, and each one mirrored left to right.
- **Negatives:** (a) the boxes on nothing (state `nothing`) of all four versions on the clean training frames,
  empty and clutter frames included, one copy per distinct box; (b) 10 random boxes per training frame: bottom row
  uniform between the lowest and highest bottom rows of the labelled train boxes, width and height from that row
  (`geometry.AIM_4A8B6118_BOXFIT`, `expected_barrel_width_px` / `expected_barrel_height_px`), left edge uniform
  so the box is inside the frame, redrawn if its IoU with any labelled barrel is above 0.3; seeded by the frame name.
  Second boxes and wrong-color boxes are not used as negatives.
- **The threshold rule:** t = the 1st percentile of the scores of the true boxes (found or off) of all four versions
  on the clean training frames. A box scoring under t is removed. Nothing else is tuned. (Sensitivity at the 0.5th
  and 2nd percentiles is printed for information only, never judged.)

## Step 3: the score used for the curves and the stop condition

For a set of held-out frames: AUC (the chance that a true box scores above a negative) with positives = the four
versions' true boxes, one copy per distinct box, and negatives = the four versions' boxes on nothing plus the random
boxes of those frames. Also AUC-hard: true boxes against boxes on nothing only (printed where a place has at least 5).

- **Held-out-place score:** per place, the template fitted on the other nine places (brightness 1 out), AUC on that
  place.
- **Within-place score:** per place, its arrangements (`counting.arrangement_of`, sorted) split alternately into two
  halves; fitted on the other nine places plus one half, scored on the other half, both ways; AUC pooled over both.

## Step 4: judged runs (in this order)

1. `tools/judge.py --cand-fit hog_fit.py:fit_<V> --base-callable hog_fit.py:base_<V>` for each version V: leave one
   place out on all 261 ordinary frames, the standard tool as it is (the fit drops brightness 1 frames from training).
2. The same leave one place out with brightness 1 left out of the frames (`judge.judge(frames=...)`): **the in-scope
   verdict**.
3. Leave one light out, brightness 1 out: lights = window, overhead, mixed, lamp cool, lamp mid, lamp warm (the lamp
   color tag of the frame name); a held-out light's template is fitted on every frame of the other lights. Judged with
   `judge.compare`. Also printed (AUC only): the stricter version that also drops from training every arrangement shot
   under the held-out light.
4. Six noise seeds (1 to 6): both sides on the same noisy photo, the leave-one-place-out templates fitted on clean
   training photos; brightness 1 out (and all frames printed).
5. The gate: `tools/report.py --gate` with `pipeline.detect_frame` replaced in-process by version V followed by the
   verifier (the place's leave-one-place-out template, the frame recognised by its pixels; a frame that is not one of
   the 261 gets the template fitted on all places).
6. Boxes on a clean empty frame: none allowed (automatic for a verifier that only removes, checked anyway).

## The pass rule

The verifier on version V is **safe to show Tanush** when: (2) is not FAIL; (3) is not FAIL; none of the six seeds in
(4) is FAIL; the gate (5) is PASS for V = `today`, and not worse than V's own gate for the others; (6) holds. It is
**worth adopting** only if (2) is PASS. A NO CLEAR DIFFERENCE is reported as such.

## Stop conditions (copied from the report)

- **Stop if the held-out-place score is far below the within-place score:** mean over places of (within-place AUC
  minus held-out-place AUC) above 0.05. Checked before any judged run; if it triggers, the judged runs are still
  reported but the verifier is not recommended.
- **Stop if any place loses true boxes beyond the margin:** the judge's per-place clause (clause 2) FAIL in (2) for a
  version stops that version.

## Step 5: learning curves (held-out-place AUC, brightness 1 out, clean photos)

- **Instances:** N = 50, 100, 200, 400 labelled boxes (plus their mirrors) drawn at random from the training places
  of each fold; negatives in full; 3 draws per N (seeds 0, 1, 2); mean over the 10 held-out places and the draws.
  A fold with fewer than N boxes uses all it has (noted).
- **Places:** K = 3, 5, 7, 9 training places drawn at random from the nine others of each held-out place (3 draws;
  K = 9 has one), every box and negative of those places. And the same with the positives fixed at 100 boxes (so
  that more places does not just mean more boxes).
- **"Still rises":** a curve still rises when its last step (200 to 400 instances; 7 to 9 places) gains more than
  0.01 AUC.

## Time per box

Crop, resize, HOG and the dot product per box, on the clean frames, mean and 95th percentile in ms (the machine is
shared and loaded; the number is an upper bound).

## Limits stated in advance

- 24 trap boxes logged in 2026-11 were mostly one jar at one place: the boxes on nothing per held-out place are few,
  so AUC-hard is noisy, and the judge's clause 3 margin (+6.17 / boxes off a barrel) is large compared to them.
- Leave one light out keeps the same arrangement under another light in training, so it tests the light, not the
  place. The stricter AUC is printed for that reason.
- A learned weight picture is a new kind of part (the report asks for Tanush's and Dave's yes before adopting one);
  this experiment only measures it.
