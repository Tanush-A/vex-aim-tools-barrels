## 2026-12-09 — R6 rank 4: weighted evidence in place of the brightness gate, for dim light. STOPPED at the measuring step (negative)

**Branch** `wip/exp-r6-weighted` (from `wip/versions`). **Plan** `experiments/2026-12-09_r6_weighted/PREREG.md` (committed
`f5f212c` before the script opened a frame). **Code** `src/barrels/contrast_weighted.py` (new), switch
`ContrastConfig.x_weighted` (off by default; off = today, checked: `today` 168.1 of 219, 1014 tests pass), `measure.py`.
**Results** `results/2026-12-09_r6_weighted/measure.md`, `measure.json`.

**Idea (research report, section 6, rank 4).** On the dark ottoman (lamp mid 3) the stripe's color difference is
about ten times the pixel noise. But most dark pixels fall under stage 11's brightness floor (brightest channel under
25), so the bands are "unreadable". Instead: sum R and B over each band first, with no brightness floor (clipped pixels
still left out). Then take one log ratio of the sums, `log((sum R + 8n) / (sum B + 8n))`. Also require a window's
difference to be at least 5 times its own noise. The noise figure comes from the judge's SIMULATED photo-noise model
(sigma 2.0 per channel), not from a measurement of this camera.

**Step 1, measuring only.** Train frames, brightness 1 never opened. A true stripe is a labelled barrel. Its score is
the largest strength of its color over its stripe zone, counted where the window's share passes. An empty frame's
score is its largest strength anywhere. A stripe "clears" when it reaches the floor 1.15 and beats the best window on
its set's own empty frames.

| set | true stripes | clear: OLD (today) | clear: NEW (primary) | best empty window, OLD → NEW |
|---|---|---|---|---|
| ottoman lamp mid 3 | 15 | 0 | 2 | 0.65 → 0.68 |
| black table (window) | 26 | 7 | 7 | 0.00 → 0.00 |
| brightness 3 (wood × 3, glass, bath tile) | 93 | 64 | 60 | 1.10 → 1.18 |
| **three sets** | 134 | **71** | **69** | |
| control: every other place, no brightness 1 (report only) | 340 | 204 (pooled) | 164 (pooled) | 1.69 → 2.00 |

**Stop condition (PREREG): a gain under +5 stops.** The gain is −2, so it STOPPED. There was no step 2, no judged run
and no version registered.

**What the table says.**
- **The gate was the limit on the ottoman, but removing it is not enough.** Under OLD, 13 of 15 mid-3 ottoman
  barrels score 0 (unreadable). Under NEW, 11 of them get a reading of 0.6 to 1.3. But with the `+ 8` offset, a dark
  ratio is squeezed toward 0, so only 2 reach the floor of 1.15.
- **The noise check never decided anything.** NEW with k = 5, NEW with no noise check, and NEW with the noise taken from
  the band's own pixel spread (texture included) gave the same answer on every frame. Sums over 50 to 500 pixels
  are far above any noise figure. So the empty-frame windows that compete with true stripes are not noise. They are
  real color structure: reflections in the glass table (`lampwarm6_glass_neg_02` 0.94 → 1.39, `lampmid6_glass_neg_02`
  0.96 → 1.24, `lampmid3_glass_neg_02` 0.99 → 1.18), clutter, and the pale wood. The brightness floor was quietly
  guarding against these; without it they rise.
- **Brightness 3 and the bright control lose a little.** NEW reads true stripes about 0.01 to 0.02 lower, because a
  log of a sum is not a sum of logs. The best empty window also rises, so fewer stripes clear it.
- **Report-only offsets.** Offset 0 gives ottoman 5, black table 10, brightness 3 56: 71 in all, no gain. The pooled
  best empty window jumps to 3.29. Offset 16 gives 0 + 6 + 56 = 62. No offset wins in every set: a smaller offset
  helps the dark sets and hurts the bright ones by the same amount.

**The black level (the risk the report asked to test).** On the ottoman mid 3 the 0.1th percentile of each channel is
1, 1, 1. The darkest 1 % of pixels average 2.3, 2.3, 2.3. On the black table it is 1.5 and 4.4, also equal in R, G
and B. So the camera's black is about 1 to 2 counts and **neutral**. It biases a dark ratio only a little toward 1, and
it adds no false color to a dark gray surface. The thing that compresses dark ratios is the `+ 8` offset itself, which
is four to eight times the black level. One caution: black sits at 0 to 1, which suggests the camera crushes its black
(clips at 0). A clipped noise floor makes dark means read slightly high, an effect not measured here.
**My mistake in the "NEW black" variant:** it subtracted 7 per channel, the median taken over all three dim sets. That
median is dominated by the brightness 3 frames, whose darkest pixels are about 15 (nothing there is truly black). So
that variant over-subtracts. Its numbers (ottoman 9, brightness 3 36) do not describe a black-level correction. Offset
0 is the honest "black ≈ 0" case.

**Takeaway.** In dim light the brightness floor is what makes the ottoman bands unreadable, and sums make them
readable (11 of 13 dark barrels go from 0 to a reading). But it does not separate barrels from empty frames better
than today. The competitors are real color edges (glass reflections, clutter, wood), not noise, so a per-window noise
figure has nothing to reject. The `+ 8` offset compresses exactly the dim stripes this was meant to rescue. Lowering
it to match the measured black level (about 1) helps the dark sets and hurts the bright ones about equally.

**Next (ideas, not run; each would need its own plan).** The dim-light stripes read 0.6 to 1.3 under NEW, while the
floor is a fixed 1.15 in log units. A floor in units that do not shrink with darkness might separate better: for
example, the stripe's difference measured against what is beside the barrel (rank 2), or a floor that scales with
the band's brightness. The glass reflections show that rank 5 (glare and mirror images) matters for any change that
lets dark pixels in.

**Not verified.** The noise figure is the simulated model (sigma 2.0). The real frame-to-frame noise audit (R2, branch
`wip/exp-r2-average`) had only its plan committed when this was written, so the two could not be compared. Since the
noise check never decided anything, even a several-times-larger real noise would not change the stop.
