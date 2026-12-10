# R6 rank 2: the body against the table beside it (plan, written before anything was measured; 2026-12-09)

**Asked by:** the research shortlist (`docs/reports/RESEARCH-2026-12-09.md`, section 6, rank 2), handed to this branch
(`wip/exp-r6-body`, from `wip/versions`). Not duplicated here: stage 11 for half-hidden barrels with geometry and stripe
checks (`wip/exp-r4-half`); the ring's color against the inside of a box (`wip/exp-shape-checks`).

**The idea.** Stage 11 asks whether a band is bluer (or redder) than the body above and below it. One level up: is a
barrel-sized box more orange (or more blue) than the table to its left and right on the same rows? No color window;
a change of light moves barrel and table alike and the difference removes it.

**Rules kept:** train frames only (the judge's frame lists; no test frame, no `~/Downloads/robot_snap*`), no new data,
nothing learned, no pixel changed. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out: no number
is fitted or picked on it; tables show it apart.

## What one box reads (code: `src/barrels/bodytable.py`)

- A box's color: the MEAN R, G, B over its usable pixels (brightest channel at least 25, all under 250: stage 11's
  test), then `a = log((R+8)/(G+8))`, `b = log((B+8)/(G+8))` and `q = a - b = log((R+8)/(B+8))` (stage 11's channel).
  A box counts when at least half of its pixels are usable.
- **Body box:** the middle 60 % of the barrel's width; rows from top + 15 % of the height to bottom - 10 %, without the
  stripe's rows (from the camera model) grown by a quarter stripe height each way.
- **Side boxes ("the table"):** one barrel width wide, a quarter width away from the barrel's box, left and right, on
  the rows top + 15 % to bottom - 10 %. **A side box is dropped** when the frame cuts it to under half (frame edge), or
  when another barrel's box covers more than a quarter of it (a neighbour barrel; in step 1 the other LABELLED boxes,
  in step 2 the boxes the version found). With one side left, that side is the table; with none, the box has no score
  (counted apart as "no table").
- **The score** (`Read.score`): orange `q_body - q_side`, blue `q_side - q_body`, the SMALLER over the sides left
  ("stands out from both"). **Orange against the table** (`Read.orange_vs_table`): `q` of the part that should be
  orange (an orange barrel's body box, a blue barrel's stripe band = middle 60 % of the stripe rows, same columns)
  minus the LESS red side's `q`. Both reported per barrel with the two channels `(a, b)` apart.

## Step 1: measure first (nothing judged) — `measure.py`

On every ordinary train frame: every labelled barrel (the label box; stripe rows from its bottom row, from its top row
when the frame cuts the bottom). On every empty train frame (no labelled barrel; 33 frames, 7 clean): barrel-sized
boxes on a grid (bottoms every quarter barrel height from row 479 up to where the stripe's middle reaches row 50 or the
barrel is under 16 px wide, columns every half width), each scored as an orange and as a blue barrel. One table per
place and light; also by how the barrel is seen (plain, occluded, truncated) and by its width (far = small).

**Stop condition (a number, fixed now).** At one place, with brightness 1 left out: for each color with at least 3
scored barrels there, take the MEDIAN barrel score. An empty-frame grid box "scores like a barrel" when its orange
score is at least the orange median or its blue score at least the blue median. **The place fires when more than 5 %
of its empty-frame grid boxes score like a barrel. STOP when 2 or more of the 10 places fire.** Then step 2 is not run
and the result is the table.

## Step 2 (only if not stopped): two rules, judged SEPARATELY

Nothing in either rule is fitted on frames: every number is one stage 11 already has, reused with its meaning. The
step 1 table is NOT used to pick a number. So no leave-one-place-out run is needed (if a round 2 fits anything, it is).

**(a) A second proposer, add-only (`bodytable.propose`, spec key `body`, version `<base>_q2p`).** After the version's
own answer: stage 11's candidates searched again at a weaker stripe floor, strength at least **0.9** (stage 11's own
floor inside a live hint box, `hint_strength_min`, instead of 1.15). A candidate whose stripe point is inside a found
box is left alone. It is kept when its body stands out from the table on both sides (`Read.score`, side boxes on found
boxes dropped, no side left = refused) by at least **0.5** (stage 11's `margin`: "this band differs from its neighbour",
now body against table). Then stage 11's own checks (`measure`: orange part reddish, extent above and below) and its
paint, into the version's own color mask where it is "other"; stages 1-10 run on that mask; a box is ADDED only when it
holds a kept candidate's stripe point and is on none of the version's boxes. So the final box passed the detector's
geometry checks, and no existing box is moved or removed.

**(b) A guard (`ContrastConfig.x_orange_vs_table`, version `<base>_q2g`).** In stage 11's `measure`, the check "the
orange part reads reddish at all" (`orange_min`, channel at least 0.8) is replaced by "the orange part is redder than
the table beside it" (`Read.orange_vs_table` at least **0.5**, `margin` again; side boxes on found boxes dropped). When
no side can be read, and inside a live hint box, the old check stays. Same everywhere stage 11's `measure` runs
(`contrast_mask`, and the frame-edge step of R1 and N10S1, which does not pass the found boxes: there a neighbour is
handled only by taking the less red side).

**Hypothesis.** (a) gains barrels whose stripe is small, far or half hidden (the "signal too weak" group of
2026-12-02), at the places where the table is not barrel-colored; weakest on the pale wood, the wood desk and the glare
frames. (b) fewer boxes on things that match the table (a reddish thing on a reddish table), and possibly a few
barrels whose orange reads under 0.8 under a cool lamp while the table reads bluer still.

**Measured with** `experiments/versions/check.py` (train frames only): the pass rule against the base on clean frames,
the same on photo-noise seeds 1-6, `report.py --gate` (always against today's stored baseline), and flicker on still
frames (11 runs a frame). Bases: `today` and `R1`; `N10S1` if time allows. Each rule and base is its own version:
`today_q2p`, `today_q2g`, `R1_q2p`, `R1_q2g`, `N10S1_q2p`, `N10S1_q2g`. Setup check first: with both switches off the
three bases give 168.08, 177.67, 189.17 and `python -m pytest` passes.

**A version passes when all hold:**
- clean: PASS by the judge (against its own base);
- noise seeds: none FAIL (PASS on all six = strong; a mix of PASS and NO CLEAR DIFFERENCE = weak, said which);
- the gate: PASS; no box on a clean empty frame in any run;
- flicker with brightness 1 left out: the share of flickering barrels, shown on/off and shown jumps not above the base's.

**Honest good outcomes that are not a pass:** for the guard (b), which mostly removes boxes, "NO CLEAR DIFFERENCE with
fewer boxes off a barrel and nothing lost beyond the margin". For the proposer (a), "NO CLEAR DIFFERENCE with barrels
gained, none lost, no rise in boxes off a barrel" is reported as promising, not as a pass.

**Round 2.** At most one, per rule, with its reason written here (dated) BEFORE it runs. No tuning until something
passes.

## Round 2: decided 2026-12-09, after round 1 — none is run

- **Guard (b):** no round 2. It FAILED on today and R1 (warm-lamp wood desk and bath tile: up to 26 barrels lost) and
  raised boxes off a barrel on N10S1 (the glass table's jar frame), for the reason step 1 measured before any judging:
  under a warm lamp the wood and the tile read almost as red as the orange paint (orange against the table, median 0.2
  on `lampwarm6_wood`, 0.33 on `lampwarm6_bathtile`, under 0.5 for most barrels there). A lower floor would be a number
  picked after seeing the failure, and step 1 shows no floor above 0 that keeps the warm wood barrels.
- **Proposer (a):** no round 2. Its only numbers are reused ones; changing them now would be tuning toward a pass.
