# Overnight report, 2026-12-20: the planned test look, then the color block M1 to M6

**The short version.** The test look is done and published as it came out. On frames never used for building, No-correction and With-correction each find about 48 of 61 placements, against 45 for Current. All of that gain is in harsh light, and it is about half the lead the train frames show. The color block then gave three small pieces and three clear "no" answers. The best version out of it is No-correction with two of them, the occluder edge and the light-following blue. It finds 194.2 of 219 placements on the train frames against 192.5 for No-correction, and it passes every check under both noise models. The third piece, a gentler still camera, fixes one failure and causes another at the black table, so it is not in. **Each gain rests on one or two physical barrels, and the judge calls the total "no clear difference".** The big remaining misses (lamp-lit orange, dark barrels on dark tables, Dave's orange barrel) were not solved, and for two of them the train frames do not hold enough of the case to solve them.

Rules kept: train frames only, with the test look as the one planned exception. Brightness 1 out of every number here, brightness 3 in. No learned part. Dave's two frames looked at only. Every experiment had its plan pushed before its judged run, sits on its own branch, and is merged into `wip/versions`. Nothing went into `barrels` but docs. Details and tables: `EXPERIMENTS.md`, the entries of 2026-12-20.

Names, as decided on 2026-12-19: **Current** is today's detector, **No-correction** is C2, **With-correction** is N2. They are aliases in `wip/versions`. New versions are named by what they add.

## The test look

One run, on code pushed before any test frame was opened (`a3123173`). Nothing was changed afterwards. 78 test frames, 69 in scope, 61 placements, 106 barrels. This was the third look at these frames.

| in scope | Current | No-correction | With-correction |
|---|---|---|---|
| found per placement, of 61 | 44.95 | 47.95 | 47.98 |
| found per frame, of 106 barrels | 70 | 77 | 82 |
| normal light, of 39 placements | 36 | 36 | 36 |
| harsh light, of 24 placements | 10 | 13 | 13.83 |
| barrels gained / lost against Current | | 7 / 0 | 14 / 2 |
| boxes off a barrel, per arrangement | 1.4 | 0.82 | 2.3 |
| boxes on empty frames, on the photo | 0 | 0 | 0 |
| boxes right on / slightly off / too far off / wrong color / missed | 50 / 20 / 5 / 0 / 31 | 59 / 18 / 4 / 1 / 24 | 60 / 22 / 2 / 0 / 22 |

- **The gain is real and smaller than on the train frames.** The candidates lead Current by 9 and 12 points on train and by about 5 points on test. Part of that is a harder mix of scenes in the test split, and part is that the pieces were chosen on the train frames. The look cannot separate the two.
- **The black table is where the lead shrinks most.** Train: 5, 18 and 22 of 26. Test: 3, 5 and 4 of 11.
- **Normal light did not move.** All three find 36 of 39.
- **The vendor still finds more on its 31 frames:** 23 of 32 barrels, against 18, 20 and 21. Its lead is the ottoman and the glass table under lamps. Our boxes are far tighter: 14, 15 and 13 are right on, against 2 for the vendor.
- **One new failure.** Under the noise copies each candidate put a box on a clean empty frame in a few copies: No-correction on one frame, With-correction on two. Current never did. This never happened on the train frames. By the plan the noise copies decide nothing, and nothing was changed because of it.
- **With-correction is the rougher of the two.** It loses two barrels that Current finds, draws the most boxes off a barrel, and sits exactly on the plan's limit at one place.
- By the plan's rule both candidates are "not worse than Current on the test frames".

The full write-up is `results/2026-12-20_test_look/summary.md` on `wip/versions`, with `tables.md` for every place and light.

## The color block: what worked and what didn't

| item | result | how much it rests on |
|---|---|---|
| M1a, wider colors far from the table (your idea) | **No.** "Far from the table" separates barrel pixels from the table, and only from the table. Walls, coats and jars are far from the table's color too. Lit orange at the wood desk is the wood's own color. It does work on Dave's frame, the case it was made for. | Every in-scope train frame. |
| M1b, warm-light color by other ways | **Works for blue, small. Not for orange.** A reading of how yellow the brightest pixels are follows the lamp. Where it says "lamp", wide blue limits paint almost nothing off the barrels. No-correction +0.67, 4 gained, 0 lost. Lit orange is the color of lamp-lit wood and tile, and no rule separated it. | **One held blue barrel under four lamp settings.** |
| M2, stage 11 on dark bands | **Not safely.** The brightness floor hides dark stripes, not the +8 offset. A dark-band channel finds the ottoman barrels at brightness 3 and also boxes the jar on the glass table. | Four ottoman frames. The ottoman is the only dark-band place in the train frames. |
| M3, stage 12 in noise units, with the second half of M5 | **No.** Stopped at the bar fixed in advance. Noise units do not tell stage 12's barrels from its strays. Nearly half of the cabinet's paint is a steady line where cabinet and floor mix, not noise. The boxes on the cluttered glass frame are not noise either. | Two near misses were left unjudged. |
| M4, hidden barrels in normal light | **One small safe fix.** No-correction misses 7 of 127 barrels in normal light, 6 of them among the 30 flagged hidden. The "7 of 52" could not be reproduced. Seven barrels, six causes. The fix reads the straight edge of the thing in front from the photo: +1.00 on No-correction, +1.25 on With-correction, nothing lost. | **One barrel at the ABP white table.** |
| M5a, the still camera on half-hidden barrels | **It fixes its target and breaks the black table.** The cause was the reverse of the brief: the still camera's memory keeps wall paint that one old copy had, and the barrel's top reads too wide. A gentler rule with no new number fixes the failing noise copy on No-correction. But at the black table that same memory paint is what finds barrels, and the rule loses one or two placements there on most noise copies. On With-correction it fails its own plan. | **Two barrels on one noise copy at one place** for the fix. The black table is 10 frames. |
| M6, Dave's orange barrel, look only | **Diagnosed.** It misses on one number, stage 11's lower side: 0.48 against 1.15. The geometry is not the blocker. The train frames hold no such barrel, 0 of 243, so a fix needs new frames. | Dave's one frame. |

**The finalists.** The rule for which pieces enter was written before any item had a result. A piece that adds barrels had to gain at least half a placement, with three gained for each lost and no new stray box. A piece that works on noise had to fix its target without a new failing copy.

| check | No-correction + occluder edge + light-following blue | the same + gentler still camera | With-correction + occluder edge |
|---|---|---|---|
| found on the clean photos, of 219 | 194.17, base 192.5 | 194.17 | 199.75, base 198.5 |
| gained / lost against its base | 5 / 0 | 5 / 0 | 2 / 0 |
| noise copies passing against Current, judge's noise | 6 of 6 | 6 of 6 | 6 of 6 |
| noise copies passing against Current, camera-matched noise | 5 of 6, as its base | 6 of 6 | 5 of 6, as its base |
| count gate, both noise models | PASS | PASS | PASS |
| flicker clause, judge's noise | PASS | PASS | PASS |
| flicker clause, camera-matched noise | PASS, strays 45, limit 47 | PASS, strays 41 | **FAIL**, strays 48, limit 47 |
| against its own base, judge's noise | +1.44 on every copy | mean +1.51, **one copy fails** | +1.00 on every copy |
| against its own base, camera-matched noise | +1.44 on every copy | mean +0.69, **three copies fail** | +1.00 on five copies, level on one |
| box on a clean empty frame, any run | none | none | none |
| by the plan's rule | **passes** | does not pass | passes the count rule; the flicker clause fails |

- **The passing finalist's gain is small.** It adds 1.67 placements to No-correction on the train frames. That is 5 barrels by frame count, from two physical barrels. The judge calls it "no clear difference", because it takes 5.7 to be sure. Going from Current to No-correction added 20.
- **The gentler still camera is a trade.** Under the camera-matched noise it gains 3 placements at the home white table over the six copies and loses 8 at the black table. Every failing copy fails on the black table. It also lowers boxes off a barrel, from 9.8 to 7.9 per copy.
- **A gap in my entry rule let it in.** The rule for a noise piece looked at the noise copies against Current, where the black table has a wide cushion. Only the copies against the base showed the cost. The next rule should ask for those.
- **None of the pieces was seen by the test look.** The look measured No-correction and With-correction as they stood.

**Why the rest did not work.** The misses that are left are mostly not a missing rule. Lit orange has the color of the lit table. Dark barrels on dark tables look like stage 12's strays in every unit tried, and they are found partly through noise paint, which is why cleaning the paint costs barrels there. The cases Dave's frames show are not in the train frames, so nothing can be fitted or checked for them without tuning on his frames.

## What I recommend, and the decisions I need

1. **Which version goes to the walkthrough.** I recommend the No-correction line. On the test frames it matches With-correction per placement, loses nothing, draws the fewest stray boxes, and changes no pixel. Its finalist passes every check, and With-correction's fails the flicker clause.
2. **With the pieces or without.** I recommend walking through No-correction first, since that is what the test look measured. Then the occluder edge, which is the November rule with no new number. The light-following blue adds three fitted numbers for one barrel, and I would leave it out if you want the walkthrough short.
3. **The gentler still camera.** I recommend not adopting it as it is. A second round could try the half of the rule that was registered and never judged under noise, the memory that must touch, or leave the memory alone on dark tables. It needs its own plan, with the copies against the base in the rule.
4. **The box on a clean empty frame under noise.** I recommend a new item before any merge: many more noise copies of the train frames' empty scenes, to find the same failure there. No test frame is reopened. This is the one rule that has never been bent, and the test look is the first place it broke.
5. **A second round on M3's near miss.** No-correction with stage 12's background test at one noise unit was one barrel short of the bar, with strays down from 43 to 31. It is a second look at the same frames, so I would give it a stricter bar.
6. **The occluder edge on With-correction.** This only matters if With-correction stays alive. It fails by one stray box under the camera-matched noise. That is the old open question again: strays as a count or as a share.
7. **New frames.** M6 needs a dark table under one warm lamp with the barrel at 5 to 12 cm, with and without a hand. M2 needs a second dark-band place besides the ottoman. Lit orange needs a table that is not wood or tile.
8. **Still open from before:** the lamp recording, and the walkthroughs themselves.

**Where to look.** The gallery is at `.claude/worktrees/versions/barrels/results/versions/gallery/index.html`. It has nine tabs with the plain names, and Dave's two frames are in every tab. The gentler still camera has no tab, because on a single photo its boxes are the same as the finalist's. The finalists' full write-up is `experiments/2026-12-20_color_block_finalists/ENTRY.md` on `wip/versions`.
