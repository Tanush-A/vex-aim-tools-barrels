# C1s's stray boxes in dim scenes: where they come from, and stage 12 through the still camera (plan, 2026-12-10)

Written after step 1 (measuring only, no detector changed) and before any judged run of a fix. Branch
`wip/exp-c1s-strays` from `wip/versions` (eca57c5). Train frames only; no test frame, no new data, no learned part;
brightness 1 out of every number (as the flicker gate already does); Dave's frames not used.

## Step 1, what was measured (no judged claim)

`census.py` replays exactly the flicker run of `check.py` under the calibrated noise (each gated train frame as the
photo + 10 re-shots, a version that keeps frames reset per photo) and keeps every stray box with the step that made it
(`Barrel.source`). It reproduces the stored runs exactly: stray counts equal on 231 of 231 frames, 36 for today, 54 for
C1s. Tables: `results/2026-12-10_c1s_strays/census_cal/C1s.md`.

| C1s blinking strays (cal) | bright | dim | also a stray of today there |
|---|---:|---:|---:|
| stage 12 (alone or with another step) | 6 | 25 | 1 |
| stage 11 (contrast) | 1 | 8 (+1 with body) | 8 |
| stages 1-10 (det1/2/3) | 5 | 6 | 9 |
| body proposer | 0 | 2 | 0 |
| all | 12 | 42 | |

- **Stage 12 makes 31 of the 54, and today has none of them** (today has no stage 12). Without them C1s would have
  about 23, under today's 36. 20 of the 27 bathroom strays are stage 12's.
- **What they sit on (looked at, `results/2026-12-10_c1s_strays/look/`):** at the bathroom tile, the dark brown wood
  cabinet base along the horizon (rows about 98 to 130): stage 12 paints it in specks, a different set each run, and
  stages 1-10 close the specks into barrel-sized orange boxes. At the wood desk, the dark doorway and closet at the
  horizon. At the glass table (bright), one cluttered frame (`window_glass_occlx_16`) where stage 12 boxes appear
  around the jar and the tin in runs 8 to 10. Shadows and grout are not involved.
- On the clean photos stage 12 finds 7 barrels (per frame, of C1s's 402) and adds 4 boxes on no barrel.
- **Why:** stage 12 decides pixel by pixel (nearest of the references in color space) and knows nothing of camera noise.
  A dark surface (brightness 30 to 60) has noisy color ratios; under the dim-scene noise its pixels move into and out of
  the reach of the orange reference from frame to frame. The still camera's median of 3 reduces the noise but not enough
  in dim scenes. A barrel stage 12 paints is a solid region, painted in every frame.
- An offline estimate from the census (rules applied to the stored boxes, no re-run) suggests a box-level persistence
  rule on stage 12 alone gives about 40 to 45; the judged run decides.

## Hypothesis

C1s's excess blinking strays under the calibrated noise come from stage 12 painting noise on dark surfaces. A barrel
stage 12 finds is painted in every frame of a still scene; noise paint is not. So a rule that asks stage 12's
evidence to be there in each of the last k frames of the still camera removes most of these strays and keeps the barrels.

## The fixes (k = 3, the still camera's own window in C1s: no new number; nothing fitted)

Both are in `persist.py`, reached through `"s12_persist"` in a version spec. On one still photo (the clean judge, the
gate's counts) they change nothing: until k frames have come in, the frames there are so far are used.

| version | rule |
|---|---|
| `C1s_px` | **per pixel:** stage 12's paint counts only where stage 12 painted the same color in each of the last 3 frames (the opposite of the sticky color step: stage 12 only adds, so its paint must be steady to count) |
| `C1s_bx` | **per box:** a box stage 12 adds is kept only when, in each of the 2 frames before, some box of its color was proposed on it (any step before stage 12, or stage 12 itself before this rule) |
| `C1s_no12` | REFERENCE, not a candidate: C1s without stage 12, to show what stage 12 is worth and its share of the strays |

Neither is tied to a place; neither reads the scene kind; no number is set on the bathroom.

## Runs (load limit: at most 3 heavy jobs at once, `--jobs` at most 6 in total)

```
check.py C1s_px C1s_bx C1s_no12 --noise old --out results/2026-12-10_c1s_strays/versions_old --jobs 5
check.py C1s_px C1s_bx C1s_no12 --noise cal --out results/2026-12-10_c1s_strays/versions_cal --jobs 5
check.py C1s_px C1s_bx --base C1s --skip gate,flicker --noise old|cal --out results/2026-12-10_c1s_strays/vs_C1s_<noise>
census.py C1s_px C1s_bx C1s_no12 --noise old|cal --stored results/2026-12-10_c1s_strays/versions_<noise>
```

Nothing is fitted, so the clean judge needs no leave-one-place-out fold (it is the standard `judge.compare`).

## Pass rule (each fix, under BOTH noises; the old noise's stored margins and the calibrated ones of `baseline_cal/`)

1. Clean photos: boxes identical to C1s's on every train frame (so the clean judge against today is C1s's PASS, 184.81,
   and no labelled barrel is lost). Checked from `boxes.json`.
2. Noise seeds against today: no more FAIL verdicts than C1s has under the same noise (old 0, calibrated 2), and
   against C1s no seed FAIL.
3. The count gate PASS.
4. The flicker clause PASS (every measure within its margin against today under that noise).
5. No box on a clean empty frame in any run.
6. Barrels not traded for strays: steady barrels not below C1s's by more than the steady margin (6), and the
   flickering share not above C1s's by more than its margin (old 2.59 points, calibrated 1.14 points).

A fix that passes all six is a candidate to replace C1s. If both pass, the one with fewer blinking strays under the
calibrated noise; a tie goes to `C1s_px`. Reported for each: found, seeds, count gate, flicker clause, strays split
bright / dim, shown strays (through the tracker).

## Stop condition

One round. No number or rule is changed after seeing a judged result. If neither fix passes the flicker clause under the
calibrated noise, stop and say so: the strays then come from stage 12's per-pixel decision on dark surfaces in a way
the still camera cannot steady, and the remaining choices (stage 12 out of C1s, as `C1s_no12` measures; or stage 12
judged in noise units, a new design) go to Tanush, not to another variant fitted on these frames.
