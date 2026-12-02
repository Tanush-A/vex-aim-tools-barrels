# PREREG — stacking image correction D, contrast-gaps E and stage 12 F_G1 (2026-12-02)

Branch `wip/exp-stack` from `barrels` e3c0674. Folder `experiments/2026-12-02_stack/`; outputs
`results/2026-12-02_stack/`. **Written and committed before any run of the stack.** Rules: train frames only (test
frames are never opened), no merge, nothing tuned here: every number comes from its own branch.

## The pieces (brought in unchanged)

- **D**, exposure gain then half gray world (`wip/exp-imgcorr`, `experiments/2026-12-02_imgcorr/corr.py`; p99 of
  the brightest channel below row 50 → 200, gain in [1, 4]; then gray world over pixels with brightest channel in
  [40, 250), gains (mean/L_c)^0.5 in [0.25, 4]). The color step and stages 1–10 always read the corrected picture.
  **Mode W:** stage 11, E and stage 12 also read it. **Mode K:** they read the original.
- **E**, a contrast window cut by the side of the frame counted inside the frame (`wip/exp-contrast-gaps-2`,
  `experiments/2026-11-27_contrast_gaps/gaps.py`, `edge` only). **Edge number 0.6:** every leave-one-place-out fold of
  the 2026-12-02 re-judge picked 0.6, the same as the in-sample choice, so 0.6 is both the held-out and the in-sample
  value; no other number is tried.
- **F_G1**, stage 12 with guard G1 (`wip/exp-stage12`, `src/barrels/stage12.py`, `Stage12Config(g_extent=True)`, all
  other numbers its defaults). It runs last, on the mask after E, with every box so far counted as found.

Order in one frame: D → color step → stages 1–10 → stage 11 → E → stage 12. Code: `stack.py`. Without D, E and F the
stack must give `pipeline.detect_frame`'s boxes on every train frame (checked in the run, arm `R_none`).

## Arms

| arm | D | E | F_G1 |
|---|---|---|---|
| S1 | K | on | off |
| S2 | W | on | off |
| S3 | K | on | on |
| S4 | W | on | on |

Reference arms, for attribution and to check the code reproduces each branch (not eligible for the pick): R_E (E
alone; expected 169.16), R_F (F_G1 alone; expected 174.08 = 168.08 + 6.00), R_DK (173.97), R_DW (175.44). A
reference that does not reproduce its branch's number is reported as such, with the difference.

## What is measured

1. **Clean judge** (`judge.compare` against today's default, stored margins): verdict, found of 219, gained / lost
   barrels and frames, boxes not on a barrel, boxes on empty frames (clean and cluttered), place by place.
2. **Photo noise** (S1–S4): the photo re-shot as in round 2 of `wip/exp-imgcorr` (gain uniform 0.97–1.03 and
   Gaussian sigma 2 per frame, seeds 1–6, generator seeded by (seed, crc32(stem))); today and the arm on the same noisy
   picture; Δ found per seed; min / mean / max; clean-empty boxes per seed.
3. **Gate** (S1–S4): `tools/report.py --gate` with `pipeline.detect_frame` replaced in-process by the arm.
4. **Time**: ms per frame of the whole arm, one process, every ordinary train frame, run alone after everything else.
5. **For the pick:** every barrel it adds or loses, and every new box not on its barrel, looked at in pictures.

## The pick rule (written now)

Eligible: S1–S4 with **no box on a clean empty frame on any noise seed (and on the clean run)** and **gate PASS on
the clean run**. The pick is the eligible arm with the **highest mean Δ found over the 6 noise seeds**; a tie (within
0.05) goes to the one with fewer boxes not on a barrel on the clean run. The pick is called **adopt-worthy only if its
minimum Δ over the 6 seeds exceeds +5.70** (the found margin); otherwise it is reported as the best stack, not
adopt-worthy. No eligible arm → no pick.
