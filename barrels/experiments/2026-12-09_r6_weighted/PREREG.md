# R6 rank 4: weighted evidence in place of the hard brightness gate, for dim light (plan, before any run)

**Written:** 2026-12-09, before `measure.py` opened any frame. Branch `wip/exp-r6-weighted` (from `wip/versions`).
Spec: `docs/reports/RESEARCH-2026-12-09.md` section 6, item 4 (in the main checkout).

## Hypothesis

On the dark ottoman (lamp mid 3) the stripe's color difference is about 10 times the pixel noise, but 80 to 100 % of
a blue body's pixels (and an orange barrel's stripe pixels) have their brightest channel under 25, the floor of stage
11's band means, so the band is "unreadable" and stage 11 finds 0 of 15 there (`wip/exp-contrast-gaps`, `dark.md`).
Hue and per-pixel log ratios get noisier as a pixel gets darker; plain channel sums have the same noise everywhere
(Gevers & Stokman 2004). So: **sum R and B over each band first (clipped pixels left out, no brightness floor), then
take one log ratio of the sums**, and ask that the window's sandwich be k times its own noise. Then dark true stripes
reach the strength floor and empty-frame windows do not (their dark parts are noise, which the noise check refuses).

## The statistics (code: `src/barrels/contrast_weighted.py`; switch `ContrastConfig.x_weighted`, off = today)

- **OLD** = today: per pixel `log((R + 8) / (B + 8))`, pixels with max channel < 25 or >= 250 dropped, band mean of
  the per-pixel values; sandwich per column; share (columns passing margin 0.5) and strength (mean) over the counting
  window.
- **NEW** (primary) = per column, per band: `log((sum R + 8 n) / (sum B + 8 n))`, n = band pixels with no channel >= 250;
  a band counts when n >= 0.5 of its rows (today's `band_valid`). Same sandwich, share and strength. Plus the noise
  check: over the counting window, the same sums give one value per band, with model variance
  `n sigma^2 (1/(sum R + 8n)^2 + 1/(sum B + 8n)^2)`; z = the smaller sandwich side over the square root of its two bands'
  variances. Strength is set to 0 where z < k.
- Numbers: offset **8** (today's), **sigma = 2.0** (the judge's photo-noise model, `experiments/2026-12-03_flicker/metric.py`
  `noisy`: pixel noise sigma 2.0, gain within 3 %, which cancels in a ratio), **k = 5** (a 5-sigma difference; chosen
  now, not fitted). The noise figure is from the SIMULATED model, not a measurement of this camera. Another agent is
  auditing the real frame-to-frame noise on the recordings (branch `wip/exp-r2-average`, commit `R2 burst audit:`); it
  was not there when this was written. If it lands before step 2, I say whether the two agree; the k and sigma above
  stay as written for step 1.

## Step 1: measure only (nothing judged)

`measure.py`, on the ordinary train frames minus brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood` are not
opened). Sets: **ottoman mid 3** (`lampmid3_ottoman`), **black table** (`window_black`), **brightness 3**
(`lampcool3_wood`, `lampmid3_wood`, `lampwarm3_wood`, `lampmid3_glass`, `lampmid3_bathtile`); every other condition is a
**control** (report only).

- Evidence E(y, x) per color = strength where share >= 0.5, else 0.
- A true stripe = each labelled barrel; its E = the largest E of its color over its stripe zone (middle 70 % of the
  box's columns, rows 0.35 to 0.80 of its height).
- An empty frame = a labelled frame with no barrel; its E = the largest E of either color anywhere.
- A true stripe **clears** when E >= 1.15 (today's floor) and E > the best empty-frame window of its set.
  Also reported: against the best empty-frame window pooled over every empty frame in scope; against the best
  off-barrel window of frames with barrels.
- Report-only variants (no decision rests on them): NEW without the noise check (k 0); offsets 0, 2, 16; the black
  level subtracted (per-channel 0.1th percentile, median over the dim sets) then offset 2; the noise figure from the
  band's own pixel spread instead of the model.
- **The black-level risk:** report per set the 0.1th percentile per channel and the mean color of the darkest 1 %; say
  whether black is above 0 and whether it is neutral, and whether offsets 0 / 2 / 16 or the subtracted black change
  the separation.

**Stop condition (a number, written now):** summed over the three sets, the true stripes that clear (against their own
set's empty frames) under NEW minus those under OLD. **If the gain is under +5, STOP**: no step 2, the result is
written up as negative. A loss in any one set is reported as a named risk but does not stop.

## Step 2 (only if step 1 says GO): the judged rule

Written as an addendum to this file and committed before its first judged run (it will fix what `measure` and `paint`
read for dark pixels, which step 1 does not test). Pass conditions (from the task, fixed now): clean PASS by
`tools/judge.py`-style `judge.compare` (via `experiments/versions/check.py`); no noise seed FAIL (six of six PASS =
strong, PASS mixed with NO CLEAR DIFFERENCE = weak); gate PASS; no box on a clean empty frame in any run; flicker with
brightness 1 left out (share of flickering barrels, shown on/off, shown jumps) not above the base version's. Bases:
`today` and `R1`, `N10S1` if time allows; each registered as `experiments/versions/specs/<base>_q4.json`. Anything fitted
is judged leave one place out (`--cand-fit`). At most one pre-registered round 2, its reason written before it runs.
