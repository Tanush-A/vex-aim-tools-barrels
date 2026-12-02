# 2026-12-02 — The weak stripe: paint it and let stages 1-10 re-check (branch `wip/exp-weak-stripe`)

**Hypothesis** (PREREG.md, committed d57d58a before any run): 26 misses have a stage-11 signal of strength 0.6-1.15
(12 at the black table under glare). Tanush: take candidates down to 0.75, measure and paint them as today, and let the
re-run of stages 1-10 be the second check. Fix 2 (PROPOSALS.md) adds an edge check: the channel's strongest
row-to-row steps over the window lie within max(1 px, 0.25 stripe heights) of the predicted stripe top and bottom.

**Method.** `ContrastConfig.weak_min` (None = strength_min: today) and `weak_edge` (0 = off). Weak points sort after
every strong one in `find`, so the strong list and its `max_candidates` slots are today's; a weak candidate paints
only pixels still OTHER after the strong ones painted. Judge: `run.py A|B|C`, each arm against today (same code,
defaults) on all 261 train frames; nothing fitted. Crops of every new and dropped box: `crops.py`,
`results/2026-12-02_weak_stripe/crops_<arm>.csv` (the .png sheets, 2-3.5 MB each, are not committed: `crops.py` remakes them).

## Results (ordinary train, 219 placements; today 168.1, boxes not on a barrel 3.0 per arrangement)

| arm | verdict | found | gained / lost (per frame) | boxes on nothing (per frame) | not on barrel (per arr.) | empty frames: clean / clutter |
|---|---|---|---|---|---|---|
| A floor 0.75 | **FAIL** | 175.9 (+7.9) | 25 / 0 | 6 → 36 | 3.0 → 17.0 | 1 / 6.8 (margin 3.6) |
| **B 0.75 + edge check** | **FAIL** | 175.5 (+7.4) | 22 / 0 | 6 → 12 | 3.0 → 5.9 (within) | **1** / 1.0 |
| C floor 0.9 | **FAIL** | 175.0 (+6.9) | 20 / 0 | 6 → 19 | 3.0 → 12.2 | 0 / 5.0 |

Place by place (B): black table 5 → 9 of 26, ottoman 8.0 → 9.5, bathroom 13.5 → 14.5, wood desk 8.8 → 9.7; all
within the per-place margin; no place lower. **Gate (B): FAIL**, only on the clean empty frame
`campus_light_neg_04`; every protected set's found is same or better (BLACK 5 → 9, OTTOMAN 8.0 → 9.5, BATHROOM
13.5 → 14.5), boxes not on their barrel up within the margin at CAMPUS, ABPWHITE, BATHROOM, WOODDESK. Information
only: Dave's office speckle frames, boxes not on their barrel 11 → 22 (`gate_B.txt`).

**What the new boxes are (every crop looked at).**
- Gains are real barrels: the black table under glare (close_02, cluster_01, held_01 x2 — the hoped-for group), small
  far blue barrels on the lamp-lit wood desk and ottoman, bathroom barrels cut by the frame's left edge, a big
  close orange barrel. In B two of the black-table blue boxes are on the barrel but fail the strict rule (box off).
- B's 6 boxes on nothing: **a red-and-white product box on the campus table (`campus_light_neg_04`, a clean empty
  frame — the hard fail)**; the jar with a gold lid and dark band on the bathroom floor (3 frames); a cardboard/book
  edge on the wood desk (`lampwarm3_wood_occl_01`); the cream tin with a blue lid on the white board
  (`window_abpwhite_occlx_15`, clutter empty frame).
- A adds on top: red pill blister packs on the gray board (5), the red cube toy on the bathroom floor (4), the Vaseline
  tin, the red jar with teal label on glass (the 1.09 trap), its lid on glass. The edge check removes most of these.
- Weak paint moved three strong contrast boxes by a few pixels (still on their barrels; nothing lost).

**Takeaway.** The weak signal is mostly real barrels (22 of 28 B boxes), but the stages 1-10 re-run alone is not a
second check: it boxes whatever stage 11 paints (A: 30 new boxes on nothing). The edge check is a real filter (30 → 6)
and keeps 22 of A's 25 gains, but one clean empty frame (a red package with a light band) passes it, which fails the
judge outright. C shows the floor is not the lever: 0.9 keeps most of the clutter and loses gains.

**Next (Tanush decides).** B + a further check aimed at the six (e.g. the weak candidate's body must read as one of
the barrel colors in the fixed model's looser sense, or the black-table-only regime: weak candidates only where the
frame has glare); pre-register before running. Not adopted; nothing merged.
