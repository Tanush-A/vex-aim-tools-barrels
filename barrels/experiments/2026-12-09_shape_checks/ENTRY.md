# Shape checks after the color step (research ranks 2 and 3), 2026-12-09, branch `wip/exp-shape-checks`

Tanush asked (2026-12-09): apply ranks 2 and 3 of the shape research (outline support from edge directions; what is
around and inside the box) to the boxes that the looser proposers add, the half pass of R4 and N10S1's wider windows
in patches; keep their barrels and drop the tins and the cluttered-empty boxes.
Train frames only. No test frame, no new data, no learned model, no pixel changed. Brightness 1 measured, never used.
Plan, committed before any frame was read: `PREREG.md` (commit `0fdfffa`). Nothing merged.

## Short answer

- **Negative result. Both checks stopped at the census, by the plan's own stop conditions. No version was judged.**
- **Rank 2 (outline support) stopped:** it would drop 13 % of half-hidden barrels (limit 5 %). On the boxes the half pass
  adds, it removes mostly the jar (accepted anyway), one tin, and as many real barrels as false boxes. It keeps the
  lozenges, the main trap the half pass draws on clean frames.
- **Rank 3 (around and inside) stopped:** it would drop 11 % of barrels in rows (limit 2 %). And it does not see the
  tins at all: their stripe layout scores 0.91, as high as a whole barrel (0.89). The idea "the tin falls to the
  layout" is contradicted.
- **One good finding:** the photo's edge directions do see the barrels that the color step misses. Only 0.8 % of
  them read under 0.40 on every part of the outline (S2a did not fire), and 96 % have sides or base above the decoy
  outlines. So a proposer from edges (the report's runner-up) is not ruled out.
- **Second question (the checks on every box):** no. On today's boxes each check removes 32 to 34 boxes on barrels
  (26 to 30 of them strict hits), many of them close-ups and barrels cut by the frame, while removing 4 to 7 of 13
  boxes off a barrel.

## What was measured (the census)

`census.py` measured every number of both checks on 1421 boxes: the 537 labelled train barrels on their hand boxes,
today's 392 boxes, every box the half pass adds with no check (bases today, R1, N10S1; clean and 6 noise seeds), every
box N10S1's patches add (clean and 6 seeds), and the 24 traps logged on 2026-11-27.

How it works, in plain words. A box gives a distance (its bottom row). The distance gives the barrel's outline in the
picture, drawn from the real bulged profile: two curved sides, the top edge, the base arc, the two stripe borders. For
each part, "support" is how well the photo's edge directions line up with the outline, from 0 (no edge there) to 1
(every pixel lines up). The same is read for four "decoy" outlines: the same shape 0.7 and 1.4 times the size, and
shifted half a width left and right. A real barrel should beat its decoys. `m2` is the best margin over the decoys of
the left side, the right side and the base.

**Outline support on the labelled barrels** (medians; in scope = brightness 1 left out):

| group | n | left | right | top | base | stripe up | stripe low | m2 > 0 |
|---|---|---|---|---|---|---|---|---|
| window / overhead / mixed | 153 | 0.77 | 0.64 | 0.74 | 0.90 | 0.86 | 0.78 | 93 % |
| lamp 6 | 198 | 0.63 | 0.62 | 0.63 | 0.89 | 0.82 | 0.76 | 93 % |
| lamp 3 | 108 | 0.54 | 0.60 | 0.63 | 0.87 | 0.77 | 0.72 | 94 % |
| overhead dim | 15 | 0.73 | 0.60 | 0.43 | 0.91 | 0.88 | 0.72 | 93 % |
| brightness 1 (out of scope) | 63 | 0.24 | 0.33 | 0.19 | 0.36 | 0.20 | 0.10 | 90 % |
| width 20-30 px | 5 | 0.62 | 0.90 | 0.27 | 0.92 | 0.87 | 0.94 | 100 % |
| width 30-45 px | 77 | 0.68 | 0.57 | 0.53 | 0.92 | 0.86 | 0.88 | 97 % |
| width over 45 px | 392 | 0.66 | 0.64 | 0.72 | 0.88 | 0.80 | 0.73 | 92 % |
| alone | 177 | 0.69 | 0.71 | 0.81 | 0.92 | 0.88 | 0.86 | 99 % |
| half-hidden | 90 | 0.43 | 0.53 | 0.46 | 0.43 | 0.63 | 0.58 | 87 % |
| touching | 150 | 0.76 | 0.69 | 0.72 | 0.91 | 0.88 | 0.83 | 100 % |
| cut by the frame | 57 | 0.07 | 0.25 | 0.58 | 0.61 | 0.11 | -0.01 | 63 % |
| missed by the color step | 240 | 0.61 | 0.58 | 0.58 | 0.87 | 0.77 | 0.73 | 96 % |
| missed by today | 95 | 0.47 | 0.53 | 0.60 | 0.51 | 0.54 | 0.51 | 92 % |

The decoys read high too (sides about 0.35, base about 0.5): a real table is full of edges. So a part is
"clearly there" only by its margin over the decoys, never by a fixed level. The full table, with light by occlusion
and the rank 3 numbers, is `results/2026-12-09_shape_checks/census.md`.

**Rank 3 numbers** (medians): the stripe layout score (0 to 1; the mean of: both stripe borders with the right sign;
the stripe's height against the side pair's width; the body above and below the stripe alike; the stripe reaching a
side) is 0.89 for barrels alone, 0.88 for barrels in rows, 0.72 half-hidden, **0.91 for the tins**, 0.78 for the
lozenges, 0.62 for the jar, 0.42 for the 24 logged traps.

## The stop conditions (numbers fixed before the census)

| condition | value | limit | fired |
|---|---|---|---|
| S2a: the barrels the color step loses read under 0.40 on every part | 0.8 % of 240 (found ones: 3.0 %) | 50 % | no |
| S2b: barrels under 20 px wide score like noise (median m2 <= 0) | no such barrel in the train frames | | no (not testable) |
| S2c: rank 2 would remove half-hidden barrels | 13.3 % of 90 | 5 % | **yes** |
| S2c: rank 2 would remove touching barrels | 0 % of 150 | 5 % | no |
| S3a: rank 3 would remove barrels in a row | 10.9 % of 175 (combined: 8.0 %) | 2 % | **yes** |
| S3b: the mask checks of 2026-11-27 already remove every logged trap rank 3 removes | rank 3 removes 6 of 24; 2 of those the mask checks keep | all | no |

Why each fired, from the pictures' numbers (`why.md`):

- **Rank 2 on half-hidden barrels:** a barrel half behind something has one side and often the base hidden, and its
  visible side reads only a little above or below the decoys. The 12 it would remove are at the ottoman (5), the
  glass table (2), the wood desk (2), the gray table (1), the campus clutter scene (1), the home cluster (1); window
  light and lamps alike.
- **Rank 3 on barrels in rows:** the run-on rule fires 11 times, 10 of them on the wood desk (6 are the `core_01`
  scene, one barrel under six lamps): a barrel stands right behind it, so its sides "run on" above the top, and the
  barrel behind does not meet the rule's "another box on top" test. The layout rule fires 9 times: half-hidden barrels whose lower body is
  hidden (the stripe reaches no side, the bodies above and below differ), and dark barrels on the ottoman.

As the plan says, a stopped rank is not judged, and the combined score is not built. **No round 2**, for a reason
written in `PREREG.md`: no threshold can help. The lozenges read m2 0.00 to 0.06, inside the spread of the half pass's
real barrels (several from -0.25 to 0.02), and the tins read 0.91 on the layout, as high as whole barrels.

## What the checks would do on the looser proposers' boxes (counting on the census; not a verdict)

Boxes on a barrel / boxes not on a barrel that each check would remove. "Seeds" = the sum over the six photo-noise
seeds. Brightness 1 left out.

| proposer boxes | run | on a barrel: n, s2 / s3 / s23 removed | not on a barrel: n, s2 / s3 / s23 removed | of the false: jar, lozenges, tin, pin |
|---|---|---|---|---|
| half pass on today | clean | 22: 4 / 0 / 1 | 6: 4 / 0 / 0 | jar 4 (s2 removes 3), lozenges 1 (kept by all), tin 1 (s2 removes it) |
| half pass on today | seeds | 123: 35 / 7 / 17 | 29: 19 / 1 / 2 | jar 13 (12), lozenges 6 (4), tin 8 (2), pin 2 (1) |
| half pass on R1 | clean | 16: 2 / 0 / 1 | 5: 4 / 0 / 0 | jar 3 (3), lozenges 1 (0), tin 1 (1) |
| half pass on R1 | seeds | 78: 15 / 2 / 7 | 27: 16 / 1 / 1 | jar 11 (11), lozenges 6 (2), tin 8 (2), pin 2 (1) |
| half pass on N10S1 | clean | 9: 1 / 0 / 0 | 6: 4 / 0 / 0 | jar 4 (3), lozenges 1 (0), tin 1 (1) |
| half pass on N10S1 | seeds | 48: 11 / 0 / 3 | 32: 19 / 1 / 1 | jar 16 (13), lozenges 6 (3), tin 8 (2), pin 2 (1) |
| N10S1's patch boxes | clean | 15: 1 / 1 / 1 | 2: 1 / 1 / 1 | a second box on an ottoman barrel (removed by all); a cluttered-empty box on the bathroom floor (kept by all) |
| N10S1's patch boxes | seeds | 47: 9 / 14 / 7 | 3: 3 / 0 / 2 | jar 1, two others |

The counts of s2 under "seeds" on the half pass: between 0.5 and 1.7 false boxes removed for every real barrel box removed, and of the
false boxes it removes two thirds are the jar, which Tanush accepts. On the targets (lozenges, tins, pin) s2 removes
7 of 16 under noise and 1 of 2 clean, at the cost of 35 barrel boxes under noise and 4 clean (today).

**Which barrels and false boxes the checks remove on the clean frames:**

- s2, half pass on today: barrels lost: two barrels cut by the frame's left edge on the wood desk (`lampcool3_wood_core_01`,
  `lampmid3_wood_core_01`, cool and mid lamp 3), the half-hidden barrel on the ottoman (`lampmid6_ottoman_occl_02`), a
  barrel on the bathroom floor (`lampwarm6_bathtile_occl_02`, warm lamp 6). False boxes removed: the jar 3 times (glass
  table, mid and warm lamp 6), the tin once (`window_glass_occlx_16`, window light). Kept: the lozenges
  (`both_abpgray_neg_02`) and one jar box.
- s2 on R1: lost the ottoman and bathroom barrels above; removed jar 3, tin 1. On N10S1: lost the ottoman barrel;
  removed jar 3 (of 4), tin 1.
- s23: lost the bathroom barrel (today, R1); removed no false box on the clean frames. s3: removed nothing on the
  half pass's clean boxes.
- Patch boxes: s2 lost a half-hidden wood-desk barrel (`lampmid6_wood_occl_01`); s3 and s23 lost an ottoman close-up
  (`lampcool6_ottoman_close_01`); all three removed a second box on an ottoman barrel (`lampmid3_ottoman_clutter_01`).
  The one cluttered-empty patch box (`lampcool6_bathtile_neg_02`) has a barrel-like outline (m2 0.27) and is kept by all.

**Flips under noise.** Of 72 half-pass boxes seen in two runs or more, s2 keeps a box in some seeds and removes it in
others for 35, s3 for 8, s23 for 14. The margin m2 sits near 0 for many boxes, so a hard cut there flickers; the soft
score flickers less, as R2 expected, but it is not a candidate.

## Against the R4 result

R4's rule "the half pass only for a stripe seen in part" (`HP`) already keeps every tin and the lozenges out on the
clean frames, at the cost of 4 wood-desk barrels, with only the jar left. The shape checks do not beat that: s2 keeps
the lozenges and costs 4 barrels; s3 and s23 keep the tins and the lozenges. Applied on top of `HP` the only targets left
would be the pin and the N10S1 tin under noise (s2 removes 1 of 2 pin boxes), not worth the barrels it costs.

## Numbers and where they come from

None is fitted. All were written in `PREREG.md` before the census read a frame: the noise floors (gray 2.0 per px, from
the noise model of 2026-12-01; channel 0.03), the search of +-1 px, the decoys (0.7, 1.4, +-0.5 W), the rule
thresholds (m2 <= 0; "runs on" at half the strength; layout under 0.25; soft score under 0.4) and the stop limits.
The profile between lid and bulge is a parabola: an assumption, the curve is not measured.

## Cautions

- **The trap set is thin.** The 24 logged traps are mostly one jar at one place (the bathroom and glass table under
  lamps); the R4 traps are one blister pack, two tins, one pin. Every "removes the tin" here rests on one to eight
  boxes of two tins, and every "keeps the lozenges" on one pack at one place.
- **No barrel under 20 px wide** in the train frames, so S2b could not be tested; far barrels are untested.
- **Census on hand boxes.** The stop conditions read the labelled barrels on their hand-drawn boxes, which fit the
  outline better than a detector's box does. The proposers' own boxes (the half pass, the patches) were also measured,
  and they agree: the half pass's real barrels have a lower m2 (median 0.12 to 0.27 by base and run) than labelled
  barrels alone (0.47).
- **3a in the census.** For the half pass's and the logged boxes, the "another box on top" test used today's boxes of
  that frame (the version's own other boxes were not stored).
- **The crossing measure** (long sideways edges through the left and right borders) reads high on barrels too
  (median 0.83), because a barrel's own stripe borders and base run sideways near its borders. It was measured, never
  used in a rule.
- Everything is on the train frames. Brightness 1 is reported apart and used for nothing.

## Checks done

- `today` through `arms.make` gives the same boxes as `pipeline.detect_frame` on all 261 train frames, found 168.08 of
  219 (`today_same.py`). The `shape` key is off unless a spec names it.
- `python -m pytest`: 1020 passed (10 new in `tests/test_shape_checks.py`: the profile, where a box's barrel stands, a
  drawn barrel beats its decoys on every part, a flat picture is refused, only selected boxes are touched).

## Files

- Code: `src/barrels/shape_checks.py` (new; nothing that runs by default imports it); three lines in
  `experiments/2026-12-04_color/arms.py` (the spec key `shape`, at the end of `make`).
- This folder: `PREREG.md` (plan and its outcome), `census.py`, `analyze.py`, `why.py` (looking), `traps24.json` (the
  24 logged traps, copied from `wip/exp-bluer-geom`), `mkspecs.py` (writes the version specs; they were deleted
  unjudged), `today_same.py`, `synth_debug.py` (synthetic pictures only).
- Results: `results/2026-12-09_shape_checks/census.md` (all tables), `stops.json`, `why.md` (box by box);
  `census.jsonl` (git-ignored, remade by `census.py` in about 20 minutes with 3 jobs).

## What I recommend

1. Do not adopt either check, on the looser proposers or on all boxes.
2. Keep R4's "seen in part" as the way to keep whole-stripe look-alikes out of the half pass; the shape checks add
   nothing to it.
3. The one positive: edge directions see the barrels the color step misses (96 % beat their decoys). If edges are used
   again, use them to **propose** (the per-row template search, the report's runner-up), not to veto.
4. Telling a tin from a barrel needs something these checks do not read; more trap pictures (the planned gray-table
   shoot with the tin and the jar) before trying again.
