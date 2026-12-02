# Fixes proposed for the top causes (written 2026-12-02, before any is built or run)

From `results/2026-12-02_miss_causes/summary.md`. Each fix goes on its own `wip/exp-…` branch only after Tanush's
go; judged with `tools/judge.py` (fixed numbers, written here, so no fitting; leave one place out where anything is
fitted), must PASS, add no box on an empty frame, and pass `report.py --gate`. Nothing merged without "understood".

## Fix 1 — the dark stripe of an orange barrel (group 1, 53 misses; `wip/exp-dark-stripe`)

**Physics.** Under a warm or dim lamp the blue stripe reflects little of the light there is: it goes dark or brown,
the fixed blue range and the red-against-blue contrast both lose it, while the orange body above and below stays
orange. A blue barrel's stripe is orange and stays bright, so this is for orange barrels only.

**Rule (stage 11, a second kind of candidate).** At a row where the geometry predicts a stripe: the fixed mask has
the orange body color above and below over at least half the predicted width (the bands stage 11 already reads),
and the stripe band between them is **darker than both**: its median brightness (max of R, G, B) at most
**0.6** x the body's, and it is not orange in the fixed mask. Same window share (0.5) as today. Then the same checks
as every candidate (`measure`: extent above and below), the same paint (the dark band painted blue, only inside
the predicted box and only where the fixed colors painted nothing), the same re-run of stages 1-10, added only when
on no existing box. The one new number is 0.6; it is fixed here, not tuned.

**Risk.** An orange thing with a dark line across it at barrel size (a shadow, a gap between two orange things
stacked). The geometry (band height, width, both sides) is the guard.

## Fix 2 — a weak stripe with a second reading (group 3, 26 misses; `wip/exp-weak-stripe`)

**Rule.** A candidate whose strength is at least **0.75** but under 1.15 is kept only with a second reading that
agrees: the stripe's two edges are where the row predicts them. In the red-against-blue channel, the row-to-row
change over the candidate's window has its strongest step of one sign within **max(1 px, a quarter of the
predicted stripe height)** of the predicted stripe top, and its strongest step of the other sign as near the
predicted stripe bottom. Plus every `measure` check, as today. Strong candidates (1.15 and up) are unchanged.
Two new numbers, 0.75 and a quarter, fixed here.

**Risk.** A band that is weakly redder at stripe size by chance (wood grain, clutter). The edge check is the guard;
the black table's glare cases (12 of 26) are the main hope.

## Not proposed

- **Group 2, too dark (42):** under half the box is above brightness 25; at the brightness-1 lamp the stripe and
  body read 7 to 20 of 255, gray. No rule can read a color that the camera did not record, and brightening the
  picture is image correction. Leave as the floor; ask Dave whether the camera's exposure can be locked or raised.
- **Group 5:** barrels held in the hand are off the table, where the geometry does not apply (ask: should the
  labels count them?); close-ups are `wip/exp-contrast-gaps`.
- **Groups 4 and 6** (15 and 14): small and mixed; look again after 1 and 2.
