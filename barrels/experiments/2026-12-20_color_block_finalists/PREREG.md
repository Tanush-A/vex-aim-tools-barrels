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
