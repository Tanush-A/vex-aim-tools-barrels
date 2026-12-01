# Noise floor with the stripe by contrast (2026-12-01) — written before the run

**Why.** The margins of the pass rule and the never-regress check are "the largest change that a change which means
nothing produces". Until now the only such change was the fixed color model moved one step (2026-11-26). Since the
stripe by contrast is the default, it repaints most barrels a one-step color move loses, so those moves barely move the
counts and the margins fell to +1.00 / -2.79: a gain of a little over one placement became a PASS (TODO N7). The
noise source must also move the stage that now does the work, and the photo itself.

**Frames.** Every train frame; since 2026-12-01 every condition is ordinary (261 frames, 10 places). Test frames are
never opened (`judge.run_many` refuses them).

**Neighbours (changes that mean nothing).**
- **A, color, one step (14):** as 2026-11-26: each hue edge -1 / +1, each saturation floor -3 / +3, the brightness floor -2 / +2.
- **D, contrast, one step (20):** ten `ContrastConfig` numbers that decide a candidate or its paint, each moved down and
  up by one step: `margin` 0.05, `width_share` 0.05, `window` 0.05, `strength_min` 0.05, `orange_min` 0.05,
  `extent` 0.025, `match` 0.05, `distinct` 0.05, `v_min` 2, `offset` 1. A step is the grid spacing the contrast
  experiment searched, or about 5 % of the number.
- **E, the photo, shot to shot (6):** each frame with camera-like noise, seeded by the seed and the frame name: every
  pixel times one gain drawn from 0.97..1.03 for the frame, plus Gaussian noise of sigma 2 per channel, clipped to
  0..255. This is what re-shooting the same scene gives (exposure and sensor noise). It is a change to the
  measurement, never to the detector: the detector still never changes a pixel.
- **C, check only (16):** 12 seeded joint moves of the 24 numbers of A and D together (each -1, 0 or +1 step, at least
  two moving) and 4 more photo-noise seeds. No margin is taken from C unless rule 2 says so.

**Rule 1.** Each margin = the largest change in that direction that a neighbour of A, D or E produced at that level,
never less than one unit (as 2026-11-26, one margin per direction). Levels: the ordinary conditions together, each
place, each protected set (every place since 2026-12-01).
**Rule 2.** If more than 2 of the 16 check neighbours get a verdict other than NO CLEAR DIFFERENCE, or fail the
never-regress check, under the rule-1 margins, the margins are taken from A, D, E and C together, and the summary says so.
**Rule 3.** Before anything, the detector rebuilt from the default numbers must give exactly the boxes of
`pipeline.detect_frame` on every frame.

**Writes** `results/baseline/margins.json` (with `--write`), and `results/2026-12-01_noise_contrast/summary.md`.
