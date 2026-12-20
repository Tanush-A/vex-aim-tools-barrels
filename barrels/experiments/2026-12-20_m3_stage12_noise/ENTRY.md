# ENTRY: M3, stage 12 in noise units; M5 (second half), stage 12's boxes on the cluttered glass frame (2026-12-20)

Branch `wip/exp-m3-stage12-noise` (from `wip/versions` b5d1dbbc). Plan: `PREREG.md`, committed (6838a58f) after the
measuring step and before the what-if scan and any judged run. Train frames only; no test frame, and
`results/2026-12-20_test_look/` not used; no new data, nothing learned; brightness 1 out of every number; Dave's two
frames not used. Default path untouched. Not merged anywhere.

SHORT_ANSWER

## 1. Measuring (no detector changed; `measure.py`, `tables.py`, `steady.py`, `strays.py`)

`measure.py` replays the flicker run of `check.py` with the measuring hook and an empty rule. It reproduces the stored
runs exactly (stray counts equal on 231 of 231 frames for both bases under the camera-matched noise: 43 and 45). Every
pixel stage 12 paints is kept with its readings and with what it ends as.

Stage 12 has two tests for a pixel, and each gets a reading in noise units (`noise12.py`; the noise is the camera
model's, per channel, by the pixel's level and the kind of scene, carried through stage 12's color formulas):

- the limit test, "nearer the barrel's color than half of d": units inside the limit;
- the background test, "nearer the barrel's color than any background color": units clear of the background.

Camera-matched noise, 10th / 50th / 90th percentile (`results/2026-12-20_m3_stage12_noise/measure_cal_flicker/`):

| pixels | base | count | distance / limit | units inside the limit | units clear of the background | brightness |
|---|---|---:|---|---|---|---|
| on a barrel only stage 12 finds, black table | No-correction | 105 278 | 0.27 / 0.47 / 0.69 | 4.3 / 13.9 / 25.5 | 1.6 / 9.5 / 38.5 | 204 / 235 / 245 |
| | With-correction | 96 131 | 0.23 / 0.44 / 0.66 | 5.2 / 13.3 / 24.7 | 1.2 / 5.7 / 35.1 | 209 / 237 / 246 |
| on a barrel only stage 12 finds, ottoman | No-correction | 31 004 | 0.27 / 0.53 / 0.87 | 0.6 / 2.1 / 6.7 | 0.9 / 5.1 / 19.8 | 46 / 84 / 169 |
| | With-correction | 18 380 | 0.20 / 0.38 / 0.61 | 1.1 / 3.3 / 8.8 | 0.2 / 1.4 / 10.8 | 30 / 58 / 81 |
| on a barrel only stage 12 finds, wood desk | With-correction | 8 066 | 0.28 / 0.41 / 0.66 | 2.2 / 6.2 / 15.4 | 0.2 / 1.8 / 7.0 | 65 / 198 / 227 |
| in a stray stage 12 box, bathroom tile | No-correction | 8 689 | 0.37 / 0.50 / 0.69 | 2.2 / 7.2 / 11.2 | 0.2 / 1.2 / 3.3 | 39 / 88 / 110 |
| | With-correction | 8 415 | 0.43 / 0.53 / 0.71 | 1.9 / 6.9 / 10.1 | 0.2 / 1.1 / 2.9 | 71 / 86 / 98 |
| in a stray stage 12 box, glass | No-correction | 1 046 | 0.46 / 0.69 / 0.91 | 0.7 / 2.8 / 7.1 | 0.4 / 1.8 / 6.4 | 42 / 65 / 100 |
| | With-correction | 5 561 | 0.41 / 0.65 / 0.86 | 1.1 / 4.5 / 12.3 | 0.5 / 2.2 / 6.6 | 43 / 71 / 212 |
| nothing (no box, no barrel) | No-correction | 882 635 | 0.36 / 0.56 / 0.82 | 1.0 / 4.7 / 14.7 | 0.1 / 0.6 / 3.0 | 40 / 116 / 197 |
| | With-correction | 3 290 643 | 0.36 / 0.56 / 0.80 | 1.3 / 4.1 / 10.4 | 0.2 / 1.2 / 4.1 | 34 / 58 / 155 |

The chance that a black-table barrel pixel reads better than a bathroom stray pixel (0.5 = the axis tells nothing):

| axis | No-correction | With-correction | all barrels only stage 12 finds against all its strays (No / With) |
|---|---:|---:|---|
| the fixed distance | 0.56 | 0.71 | 0.57 / 0.74 |
| units inside the limit | 0.79 | 0.83 | 0.66 / 0.74 |
| units clear of the background | 0.90 | 0.88 | 0.87 / 0.77 |
| brightness alone | 1.00 | 1.00 | 0.90 / 0.86 |

What this says:

- **The limit in noise units does not tell the barrels from the specks.** The bathroom strays sit a median of 7 noise
  units inside the limit. The ottoman's barrels, which are dark, sit 2 to 3 units inside. A rule on the limit takes
  the dark barrels first.
- **The cabinet's paint is not single pixels the noise carries over the limit.** Under the bathroom stray boxes 42 to
  48 % of one run's paint is on pixels painted in 9 or more of the 11 runs: a line 1 to 3 pixels thick along the
  cabinet's base, where dark cabinet and wood floor mix, plus loose specks. The box comes and goes with a small change
  in the amount (a median of 66 painted pixels in its place with the box, 36 without; With-correction 41 and 29).
- **The background test is where that paint is marginal:** a median of 1.1 to 1.2 units clear of the nearest
  background color, against 5.7 to 9.5 for the black table's barrels.
- **The black table and the bathroom differ most in plain brightness.** The black table's barrels are lit by the
  window (brightness 204 to 245); the cabinet is dark. Much of what any noise-unit reading tells there is that.
- **With-correction's dark barrels are as marginal against the background as the strays:** the ottoman's 1.4 units,
  the wood desk's 1.8.
- By step: of No-correction's 43 stray boxes that come and go stage 12 draws 19 (4 bright / 15 dim); of
  With-correction's 45 it draws 21 (6 / 15). `measure_cal_flicker/strays_by_step.md` lists every one.
- The kind of scene read from the picture is the clean photo's in 1771 of 2017 runs (No-correction); in 246 a re-shot
  bright photo reads dim, never the other way.

## 2. The glass frame (`glass.py`, `window_glass_occlx_16`, noise copy 4; one frame, looking only)

The frame is empty and cluttered: a blue lid with an orange sheet across it and a blue marker on top, keys, a jar with
a blue and red label. On the clean photo no version draws a box and stage 12 does not run. On copy 4:

- **What stage 12 learns from.** With-correction reads the median of three copies. Stage 11 draws ONE blue box, on the
  left end of the lid and the sheet. That box alone feeds stage 12: 470 orange and 512 blue pixels, all painted by
  stage 11 inside its own box. The blue it learns is pale (log B/G 0.34) and d is 1.11. Stage 12 then paints 2.6 % of
  the frame blue, just under its flood limit of 3 %, and adds four boxes: the rest of the lid, the keys, the jar label
  twice.
- **Why the still camera makes it worse.** Not by stage 12 itself. Without the still camera (the newest copy alone;
  N10S1 the same) the fixed colors draw one blue box on the lid (535 blue pixels of the fixed colors). The blue stage
  12 learns is then the saturated one (log B/G 1.60), d is 2.15, it paints 0.5 % of the frame blue and adds nothing.
  The median of three removes the fixed colors' speckle that made the box on the lid; a stage 11 box beside it takes
  its place, and stage 11's own paint is a far weaker blue. So the still camera changes WHICH box stage 12 learns
  from. With the sticky pixels but no median the lid's box is back and stage 12 adds one orange box on the jar.
- These are barrel-colored things (blue with an orange band). No noise rule can call them not barrels.

REST
