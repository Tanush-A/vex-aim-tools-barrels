# PREREG: the finalists of the color block M1 to M6 (2026-12-20)

Written by the coordinator on 2026-12-20 at about 14:50, when the items M1 to M6 were being started and before any of
their results existed. Known when this was written: the test look of the same day (`results/2026-12-20_test_look/`).
Nothing here is chosen from the test frames; no test frame is used again.

## Why

A full check (six noise copies, the count gate, the flicker run) costs about an hour of a job slot per version and
noise model. Every candidate of every item is screened on the clean train photos (`check.py --clean`). The full check
under both noise models goes to finalists: the pieces that pass, combined on each base.

## Which pieces enter (fixed here)

A piece is one default-off switch from one item. It is read on the clean train photos against its own base
(No-correction, or With-correction), with brightness 1 out of the count:

- **A piece that adds barrels** enters when: found rises by at least 0.5 placements; barrels gained are at least three
  times barrels lost; no box on a clean empty frame; boxes off a barrel rise by at most 0.5; boxes on cluttered empty
  frames do not rise.
- **A piece that works on noise** (stage 12 in noise units, the gentler still camera) enters when: found on the clean
  photos falls by at most 0.5 placements; and its own item shows, under the camera-matched noise, that the failure it
  targets is gone or smaller than in its base, with no failing noise copy that the base does not also fail.
- A piece that fails on one base may still enter the other.
- If two pieces touch the same step and cannot both be on, the one with the larger gain enters and the other is named.
- A fitted piece is judged leaving one place out; the held-out result is what counts here.

## The finalists and their checks

One finalist per base: the base plus every piece that enters on it, under a plain name that says what it adds.

1. Clean photos, against Current and against the base. Stop a finalist that finds fewer than its base or puts a box on
   a clean empty frame.
2. The full check under the judge's noise and under the camera-matched noise: the pass rule against Current, the six
   noise copies, the count gate, the flicker clause.
3. The six noise copies against the base, under both noise models.

**A finalist passes** when: PASS against Current on the clean photos; the count gate PASS; no box on a clean empty
frame in any run; against its base more gained than lost; and no noise copy fails that the base version does not
also fail (DECISIONS 2026-12-19). The flicker clause is reported under both noise models.

Headline numbers leave brightness 1 out. Train frames only. Dave's two frames are looked at afterwards in the gallery
and choose nothing. Nothing merges into `barrels`.

## Amendment 1 (2026-12-20, about 16:55, before any run of a finalist): which pieces entered

Read from each item's clean-photo results (in scope, against its own base). M5a, the gentler still camera, has not
reported yet; its first full check is running.

| piece | on No-correction | on With-correction | No-correction finalist | With-correction finalist |
|---|---|---|---|---|
| M4, the occluder's edge from the photo (`det.x_side_photo`) | +1.00; 1 gained, 0 lost | +1.25; 2 / 0 | in | in |
| M4, the same with a slack number | +2.00; 2 / 0 | +2.25; 3 / 0 | out: the slack was never held out | out |
| M1b, blue limits that follow the light, add-only (`warm`) | +0.67; 4 / 0 | 0 / 0 | in | out (no gain) |
| M1a, wider colors far from the table (`table_far`) | −0.92; 4 / 9 in patches | 0.00; 2 / 2 | out | out |
| M2, the dark-band channel (`contrast.x_dark`) | +2.00; 8 / 0, boxes off a barrel +0.60, cluttered-empty up | +1.50; 6 / 0, boxes off a barrel +1.60 | out | out |
| M3, stage 12 in noise units (`s12_noise`) | stopped at its own bar, not judged | the same | out | out |
| M6 | diagnosis only | | | |
| M5a, the gentler still camera | pending | pending | see below | see below |

So the finalists are **`No-correction+occluder-edge+light-following-blue`** and **`With-correction+occluder-edge`**
(the second is M4's version; its clean result is already known: 199.75 in scope, 2 gained, 0 lost). Expected on the
clean photos if the pieces simply add: the first about 194.17 in scope, 5 gained, 0 lost against No-correction.
Nothing else of the finalists is known as this is written.

**M5a.** The slots are free now, so these two finalists are run without M5a's piece. If M5a's piece later enters by the
rule above, each finalist is run again with it added, and both sets of results are reported.

Runs, each through the job gate with `--jobs 3`, results under `results/2026-12-20_color_block_finalists/`: the clean
stage of the first finalist against Current and against No-correction; then for each finalist the full check under
the judge's noise and under the camera-matched noise; then the six noise copies against its base under both.

## Amendment 2 (2026-12-20, about 19:15, before any run of a finalist with the gentler still camera)

M5a's own full checks of `No-correction+gentler-still-camera` are in (read from its branch at 7839cfe9; its report
is still to come). Clean photos: the boxes are those of No-correction on every frame (187.00). Camera-matched noise:
6 of 6 noise copies PASS (No-correction: 5 of 6; the failing copy 4, two half-hidden barrels at the home white table,
now passes), count gate PASS, flicker clause PASS, steady 378 (375), flickering 50 of 428 (53 of 428), edge moves 80
of 432 (73 of 438), strays 38 (43), shown on/off 18 of 429 (18 of 435). Judge's noise: 6 of 6, gate PASS, flicker
clause PASS, flickering 23 of 423 (22 of 423), strays 23 (22). So by the rule for a piece that works on noise it
**enters the No-correction finalist**. For With-correction its full check is still running; it enters there only if
that check shows the same.

- **`No-correction+occluder-edge+light-following-blue+gentler-still-camera`**: run now, under the camera-matched noise
  first, then the judge's noise, on branch `wip/exp-color-block-finalists-gentle` in its own checkout (the first
  finalists' runs are still using the other one).
- **`With-correction+occluder-edge+gentler-still-camera`**: the spec is written; it is run only if M5a's piece enters
  on With-correction.

Known of these two versions when this was written: nothing but that their specs build. As amendment 1 says, the
finalists without the gentler still camera are reported beside them.

## Amendment 3 (2026-12-20, about 20:20, before any run named here)

M5a has reported (its branch at b1948be9, merged here at 7b8d301e). `With-correction+gentler-still-camera` under the
camera-matched noise: 3 of 6 noise copies PASS against With-correction's 5 of 6. Copies 2 and 3 fail where the base
passes, on boxes on cluttered empty frames, all on the one frame `window_glass_occlx_16`. The rule for a piece that
works on noise asks for "no failing copy that the base does not also fail", so the piece **does not enter the
With-correction finalist**. `With-correction+occluder-edge+gentler-still-camera` is not run. Its spec stays
registered and unjudged. The With-correction finalist is `With-correction+occluder-edge`, as run.

The gentler No-correction finalist (`No-correction+occluder-edge+light-following-blue+gentler-still-camera`): its full
check under the judge's noise is in (6 of 6 copies PASS, count gate PASS, flicker clause PASS); the one under the
camera-matched noise is running. **Added run:** against its base No-correction on the six noise copies under both noise
models, without the gate and the flicker run, as amendment 1 lists for each finalist. Results under
`results/2026-12-20_color_block_finalists/vs_base_old/` and `vs_base_cal/`. Known of that run when this was written:
nothing.
