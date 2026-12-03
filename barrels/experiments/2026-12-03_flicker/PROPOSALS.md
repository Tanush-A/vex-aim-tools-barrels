# Flicker, part (b): the causes and the fixes, written before building (2026-12-03)

Tanush (2026-12-03): report the top causes, then build what is best, overnight. Diagnosis: `run.py`, `summarize.py`,
`edges.py`, `cands.py` in this folder; numbers in `results/2026-12-03_flicker/summary.md`. Train frames (11 runs
each: clean + 10 photo-noise seeds) and the six tm rec sequences. No test frame opened.

## The causes, largest first

1. **Top and bottom switch between the seen edge and the predicted edge** (`detector.read_edges`). A seen end within
   the edge tolerance (15 % of the height) is drawn; past it the predicted row is drawn. On the wood desk the seen top
   (dark lid) and seen bottom (gloss reflection) sit right at that tolerance, so noise flips the box 7 to 10 px.
   36 of the 60 flickering barrels are "the box moves" (20 small, across the scoring tolerance; 16 large). About 85 of
   363 stripe boxes have a seen edge within 5 % of the height of the switch. Measured: the seen edge is better than
   the predicted one where they agree (top 2.5 % against 3.7 % of the height; bottom 2.1 % against 3.6 %), and the
   half-and-half mean is better still at the p90 (bottom 4.9 % against 6.5 %).
2. **Touching pairs:** the box jumps by 20 to 40 px between the two barrels (rules whole_stripe / centred /
   hidden_side swap; joined stripes split differently). 6 barrels.
3. **The color step loses a color and stage 11 does not catch it, at its own threshold:** strength 1.14 against 1.15
   (4 barrels); the blue barrel's orange stripe reads 0.58 to 0.79 against `orange_min` 0.8 (black table: all 7 gaps
   of the black-table recording, 2 barrels under noise). On the train frames one non-barrel blue candidate reads 0.69
   (`window_glass_occlx_16`), so lowering `orange_min` on stills is not safe below 0.7.
4. **Boxes on no barrel that blink:** close-ups (stage 4) on the orange wood grain at the frame bottom
   (`overheaddim_palewood_*`, B10), caps from stage 11, an orange thing on the glass table.
5. Smaller: a stage-11 candidate refused because its stripe point is inside another barrel's (wrong) box.

## The fixes, each judged on its own, then together

- **F1 blend the edges.** Draw `predicted + w x (seen - predicted)`, with w = 0.5 while the two are within half the
  tolerance, falling to 0 at the tolerance: no jump anywhere. The flags (seen or inferred) stay exactly as today, so
  no other rule changes. Variants: w max 0.5 and 0.75.
- **F2 hysteresis, live only.** The live view knows what it showed last frame. Inside a box it shows, stage 11 asks a
  little less: strength 0.9 instead of 1.15, orange part 0.5 instead of 0.8. A still photo has no such box, so every
  number on the train frames, the gate and the judge are unchanged by construction. Measured on the recordings and on
  the 11 runs of each train frame played as a sequence.
- **F3 close-up fill (B10).** A close-up piece must fill a share of its box with its two colors; measured on the
  true close-ups before a number is picked.
- **F4 touching pairs:** look first, then a fix if one is clear.
- **F5 the tracker:** match a box to its track by "on" (half of the smaller box inside) as well as by overlap, so a
  box that moves does not start a new track. Display only.

**Judged by:** `judge.py` (PASS or NO CLEAR DIFFERENCE, never FAIL), `report.py --gate` PASS, no box on a clean empty
frame, and the flicker numbers of `metric.py`: flickering true barrels and blinking boxes over the 11 runs, the
edge jitter, and on the recordings the gaps, blips, big moves and the on/off changes the 3-of-4 tracker shows. A fix
that only moves flicker is kept if it does not lose found barrels beyond the margin.
