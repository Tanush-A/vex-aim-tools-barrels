# L-d: for every miss, was the barrel painted? (plan, 2026-12-12)

Written and committed before any run of this experiment. Branch `wip/exp-ld-census` from `wip/versions` (8344a00).
A measuring job: no detector change, nothing fitted, no new data. Train frames only (`judge.load_frame` refuses the
rest). Dave's two frames are looked at, never scored, and no number comes from them.

## Question

For every labelled barrel a version does not find on the clean train photos: did any step paint it in its colors?
Painted and no box is a logic problem. Not painted is a color problem. One table per version, by place.

## What is run

- Versions: `today`, `C1s`, `N10S1`, and `C1` (on one clean photo C1s should equal C1; checked, and C1 gets its own
  table only if it differs).
- Frames: the 261 ordinary train frames of `judge.train_frames()`. **In scope:** every condition except brightness 1
  (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`). Brightness 1 is reported in its own column.
- Boxes: the clean judge's (`gallery.clean_boxes`: a version that remembers frames is a new still scene per photo).
- **A miss:** a label barrel whose state under `counting.classify_frame` is not `found` (so `missed` or `off`).
- Counting: as `counting.py`. A placement counts once: each of its misses weighs 1 / (its lights in the group being
  counted). Raw per-frame counts are given beside the weighted ones.
- Check: over all 261 frames the classes of a version must add up to 219 minus its found (today 168.08, C1 and C1s
  184.81, N10S1 189.17).

## The traced run

`steptrace.py` runs a version's steps in the order `versions.make` runs them and keeps, for every pass of stages 1 to 10
(on the color step's mask, on stage 11's mask, on the frame-edge mask, on stage 12's mask, on the body proposer's
mask): the class mask the pass read, its reason log (`detector.detect(mask, log=[])`), its boxes, and for each box
whether it was added or which rule dropped it. It also keeps stage 11's candidates with their reasons, stage 12's
refusals and the body proposer's rows. It changes nothing: its final boxes must equal the clean judge's boxes on every
frame. A frame where they differ is listed, and its misses go in a row "not traced", outside the classes.

## "Painted": the definition (fixed here)

For a label box and one class mask:

- **Stripe rows.** Where the camera geometry puts the stripe of a barrel with this label's bottom row, scaled to the
  label's own top and bottom. For a label that reaches the frame bottom (or is flagged `truncated`): of a barrel with
  this label's top row. If the geometry gives nothing: rows 0.375 to 0.625 of the height (the stripe is 6 of 24 mm, at
  mid-height). The other rows of the box are the **body rows**.
- **Hidden pixels are left out.** A pixel inside the label box of another barrel whose bottom edge is lower (a nearer
  barrel) is not counted, above or below the line.
- **Body share** = pixels of the barrel's own color in the body rows / pixels of the body rows.
  **Stripe share** = pixels of the other color in the stripe rows / pixels of the stripe rows.
- **The stripe test is waived** (body alone decides, and the miss is flagged) when fewer than 20 stripe pixels are in
  view (20 = `DetConfig.min_area_px`: stripe below the frame, or hidden), or the label is flagged `no_stripe`.

A barrel is **painted** when, in at least one mask that a pass of stages 1 to 10 read, **body share >= 0.25 and stripe
share >= 0.25**. Both in the same mask: a pass cannot use paint it never saw.

- Why a quarter: a far barrel's stripe (25 px wide, 7 px tall) painted to a quarter is about 40 pixels, twice the
  detector's speck limit of 20. Under a quarter a far stripe is a speck. A label is a rectangle around a rounded
  barrel, so a perfectly painted barrel reads about 0.8, not 1.
- **Sensitivity, two more columns:** loose 0.10 and 0.10 (the number of `2026-12-02_miss_causes`, and `body_min`),
  strict 0.50 and 0.50. Classes A and B are recounted with each. Classes C and D do not depend on the threshold.
- **By step**, for every miss: the two shares in the mask after each step (the fixed colors; the corrected picture and
  the sized patches for N10S1; stage 11; the frame edge; stage 12; the body proposer), and the first step whose mask
  makes it painted.

## The classes, and a miss with two causes

One class per miss. The questions are asked in this order and the first yes decides. Every other yes is kept as a
flag in the JSON, and a small table counts the misses with a second answer.

1. **D, its own box is there but loose.** State `off`: a final box of its color is on it and fails the strict rule.
   Kept: the overlap, the bottom-edge error, which of the two fails.
2. **C, proposed then dropped.** Some pass made a box of the barrel's color that is on the barrel
   (`counting.is_on` against the label) and that box is not in the final answer. The rule that removed it is named.
   Inside a pass: stage 5 or 9 (`verify: front`), stage 10 (`verify: readings`), `duplicate`, a half stripe replacing
   it. Between passes: the add-only rule (`counting.is_on` an existing box; kept: that box's color, and whether it is
   the found box of another barrel), stage 12's `min_new_px` or its guard (`bottom_cut`, `size`, `extent_top`,
   `extent_bottom`), the body proposer's "holds no candidate's stripe point", N10S1's yield. If several boxes were
   dropped: the one that would have been a strict hit, else the one with the highest overlap. Kept: whether the
   dropped box would have counted (a strict hit) or would have been loose.
3. **D, another box is on it.** A final box is on the barrel (`is_on`) and that box is not the strict hit of another
   barrel. Kinds: wrong color; its color but counted for a neighbour (two barrels in one box); a second box.
   A final box that is the strict hit of an overlapping neighbour is where it should be: it does not make a D. The
   miss is flagged "under a neighbour's box" and goes on to 4.
4. **B, painted, never proposed.** Painted by the definition above, and no pass made a box of its color on it. The
   refusal: in the reason log of the pass whose mask paints it best (the larger of the smaller share; a tie goes to
   the later pass), the entry that is on the barrel, by the order of the main path (`barrel`, `stripe`, `half`,
   `piece`, `cap`), as `stage/why` with the names of `DETECTOR-MAP.md`. "no entry" when the log has none there.
5. **A, a color problem.** Not painted in any mask. Kept: the shares by step, which color is missing (body, stripe,
   both), and what stage 11 said at this barrel (no candidate, too weak, suppressed, refused with its reasons, painted
   too little), and the same for the frame edge, stage 12 and the body proposer where the version has them.

Why this order. A loose box of its own is the plainest fact. A dropped box of its own names a rule to fix, even when
a neighbour's box sits on the barrel (the L-a case). Only then does a foreign box count. Paint is asked last because
classes C and D mean the detector already answered at this barrel.

## What is reported

1. Per version: place (rows) by class A, B, C, D (columns) with totals, weighted and raw, in scope; brightness 1 as its
   own column. The same by light: window, overhead, window + ceiling (ABP gray), lamp 6, lamp 3 (from the condition's
   name; the glass table's lamp sets count as lamp, with a note). The A and B columns again under the loose and the
   strict threshold.
2. The refusal reasons inside B and the rules inside C with counts, and the kinds inside D. Every miss with its class,
   flags, shares by step and reasons in `results/2026-12-12_ld_census/misses.json`; the frames behind each cell in
   `cells.json`.
3. today to C1s to N10S1: for each miss of today its state in the next version (found, or its class), and what is new.
4. Dave's two frames, looking only: the step view per version and the reason logs. The barrels are pointed at by eye
   (rough boxes typed in the script after looking at the photo; they are not labels, are not scored, and set nothing).
5. One paragraph on where the effort should go, from the counts only.

## Cautions known before the run

- A hidden barrel's label covers what cannot be seen. The "nearer label" rule removes most of it, not all (a hand, a
  book, clutter have no label). So occluded barrels lean towards A.
- The stripe rows come from the geometry and a hand label; a few rows of error blur the two shares into each other.
- "Painted" asks for the right colors in the right rows. It does not ask whether the paint is solid or barrel-shaped;
  a B may still be a barrel painted too raggedly for any rule.
- The log entry "on the barrel" may belong to a bigger blob that holds the barrel (a wood desk painted orange).
  That is still the reason no box was made there.

## Amendment 1 (2026-12-12, written while coding, before the first run of any frame)

Details the plan left open. Fixed now, before any frame was run:

1. Class C, "that box is not in the final answer": the final answer holds no box of the same color that is the same
   barrel as it (overlap over 0.5, the detector's own `is_same_barrel`). A pass that finds again a box that is already
   there has lost nothing.
2. A box "made" by a pass: a box the pass returned, or one its log marks `kept` that it did not return (dropped inside
   the pass). A box refused while it was being made (`body_min`, `side_unexplained`, ...) was never proposed: class B.
3. A B refusal may be a `kept` entry: a box was made from this barrel's paint, but in the other color or off the
   barrel. It is written as such.
4. Several log entries of one stage on the barrel: the one whose body color is the barrel's first, then the first in
   the log. "On the barrel" for a log entry: half of the smaller of the entry's box and the label inside the other.
5. The mask a pass read is taken after the horizon clip, where the version has it.
6. Class A's "which color is missing" is read in the pass whose mask paints the barrel best.
7. Stage 12 inside-rule names: `min_new_px` is asked before the guard, as in the code.

## Stop condition

One round. No threshold, class or order is changed after a result is seen. Anything added after seeing results is
marked "added after the run" and never replaces a planned number.
