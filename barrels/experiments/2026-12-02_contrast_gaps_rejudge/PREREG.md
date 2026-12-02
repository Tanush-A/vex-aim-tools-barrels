# PREREG — the contrast-gaps additions re-judged under today's eval (2026-12-02)

Written and committed before any judged run. Branch `wip/exp-contrast-gaps-2`, from `barrels` at 7d804b7. The parked
branch `wip/exp-contrast-gaps` (52194f8) is not merged and not changed.

## What is brought over

Only the experiment folder `experiments/2026-11-27_contrast_gaps/` (its code: `gaps.py`, `run.py`, `check.py` and the
exploration scripts; its PREREG and ENTRY as history). Two small edits, neither changes an answer: `run.py` reads its
output folder from `GAPS_OUT` (default as before), and `gaps.detect` takes an optional color model (`mdl`, None = the
adopted one) so the gate can pass its home re-fits. Not brought: `contrast_c4.py` and its tests (another experiment,
not used by the additions), the `2026-11-26_contrast` folder, the old `tools/vs_vendor.py --cand-callable` (the tool
was rewritten on `barrels` since; a side tool, not needed to judge). No main code changes. Main code since 52194f8:
a speed-up of `contrast._hmean` and `detector.split_blob` (same answers) and docs; `gaps.py` calls the same functions.

## The five additions (each after today's default; all off = today's boxes)

- **E edge**: a contrast candidate whose counting window the side of the frame cuts is counted on the part inside the
  frame, when at least `edge` of the window is inside (barrels cut by the frame's side).
- **H half**: rows where the frame's bottom cuts the lower body band: the stripe compared with the body above alone,
  strength floor `half` (close-ups).
- **S split**: a fixed-colors box wider than `split` x the width its top row predicts, with two or more boxes of its
  color on it in the run on the painted mask, is replaced by them (touching barrels).
- **B beside**: a candidate under today's strength floor but at least `beside`, on the stripe row of a found barrel
  and right beside it, chained (touching barrels, the weaker one).
- **O other**: two boxes of different colors on one barrel, one added by contrast: the added one is dropped when the
  sandwich at its stripe row is weaker by 0.25 or more (near tie: the fixed colors decide). SAME_SIZE 1.25, TIE 0.25 fixed.

## What is judged, and how (the original rule, unchanged)

The numbers are fitted, so the primary round is **leave one place out**, exactly the original `run.py`: for each
held-out place, each family's setting is chosen on the other 9 places by `run.choose` (allowed = the judge's `decide`
does not call it FAIL against today on those places; highest gain = found minus boxes not on their barrel; a tie goes
to the most cautious; no gain above zero = off). The grids are the original ones: E 0.6/0.5/0.4, H 1.5/1.3/1.15/1.0,
S 1.25/1.2/1.15/1.1, B 1.0/0.9/0.8, O 0.5/0.4. Arms: **E, H, S, B, O alone, and ALL** (each number its own family's
pick in the fold). Primary = ALL.

Against **today's default** (`pipeline.detect_frame`: hs `eb863d84`, the collapsed detector, the stripe by contrast),
on today's judged set: every condition ordinary, 261 train frames, 219 placements at 10 places. Today: 168.1 of 219
placements, 362 of 537 per frame, boxes not on their barrel 3.0. Margins (`results/baseline/margins.json`, 2026-12-01):
found +5.70 / -4.75; any one place -1.00; boxes not on their barrel +6.17 / -1.60; empty frames with clutter +3.60;
clean empty frames: any new box fails. Verdicts are the judge's, as they come.

Second round (report only, as in the original addendum): each family and ALL as a FIXED callable at the setting the
fold rule picks on all 10 places. **In-sample**; never reported as the held-out result.

## Checks said now

1. Before judging: `check.py` (additions off = today's boxes) on every train frame. If it fails, stop and report.
2. Hard limits, each a failure of the arm whatever the verdict: a box on a clean empty frame; a FAIL clause; any new
   box on the near-barrel traps (`*_neg_02`, `lampwarm6_glass_occl_02`) that today does not draw.
3. The gate (`report.py --gate`, all 10 protected sets, against `results/baseline/baseline.json`) on the configuration
   I would adopt: the in-sample ALL setting (what the rule picks on all 10 places), with the gate's home re-fits passed
   through `gaps.detect(mdl=...)`. `report.py` takes no callable, so `gate.py` here patches `pipeline.detect_frame`
   in-process and calls `tools/report.py --gate`. Sanity first: the gate on all-off must PASS with nothing changed.

## What I expect, said before the run

The old round (8 places, 172 placements) gave NO CLEAR DIFFERENCE for every arm held out (each fix lives at one place)
and in-sample ALL +2.4 placements. The black table, the wood-desk ladder and the dark ottoman are judged now, so a fix
may exist at more than one place (frame-cut barrels on the black table). Still, the gain margin is +5.70 (was +4.0):
I expect **NO CLEAR DIFFERENCE** for every arm, ALL included, held out and in-sample, and no hard limit broken.
Outputs: `results/2026-12-02_contrast_gaps_rejudge/`. No test frame is opened.
