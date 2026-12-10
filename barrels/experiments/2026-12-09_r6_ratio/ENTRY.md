# 2026-12-09 — R6 ranks 1 and 3: the stripe as a three-channel ratio, and the light's line (branch `wip/exp-r6-ratio`; measuring only; both stopped)

**DRAFT for `docs/EXPERIMENTS.md`** (the logic chat does not edit docs/; the navigator or Tanush moves it there).

**Question.** Research shortlist (RESEARCH-2026-12-09, section 6). Rank 1: under one light, the three per-channel
ratios stripe over body should be a fixed property of the two paints; can a candidate's DIRECTION in that ratio
replace the strength floor of 1.15 and bring back the "signal too weak" barrels without the traps? Rank 3: does a
change of lamp slide every surface along one line in (log R/G, log B/G)?

**Plan.** `PREREG.md`, committed (269cdd8) before the script read a frame, with both stop conditions as numbers.
Part 1 (rank 1's judged rule `q1`) was to run only if rank 1's stop did not fire.

**Method.** `measure13.py` (one pass over the 261 train frames, 3 processes, about 5 minutes): for every label box, the
stripe band and the two body bands its row predicts (`contrast.row_bands`, middle 60 % of the width); mean R, G, B of
the usable pixels per band; v = log stripe - mean(log upper, log lower), mean removed (two numbers: direction and
length). The same for every stage 11 candidate with the floor lowered to 0.6 (557 candidates), each marked on a
barrel / wrong color / off. Traps named from crop sheets (`name_traps.py`, 57 object-frames; the jar is 26). Rank 3:
condition means of orange paint, blue paint and bare table; one common direction from the centred means.
`tables13.py` makes `TABLES.md`. Brightness 1 out of every fitted or stop number (and every brightness-1 barrel is
unreadable anyway).

**One correction after the first look.** Close-ups cut by the frame's bottom had their bands on the wrong rows (every
angle error over 30 deg was one). Variant `fixed` leaves them out; PREREG's literal wording (`prereg`) is reported too.
Both stops fire under both.

**Results** (`fixed`; `prereg` in brackets).

| | number | stop rule | fired? |
|---|---|---|---|
| Rank 1: S = 90th pct angle error, barrels at lamp-lit conditions | 12.2 deg (14.4) | stop if S >= G | **yes** |
| Rank 1: G = median angle error of the traps | 9.9 deg (8.8) | | |
| Rank 3: share of the movement along the line, pooled / orange paint / blue paint | 0.80 / **0.39** / 0.98 (0.82 / 0.43 / 0.97) | stop if pooled < 0.80 or a paint < 0.70 | **yes** |

- Barrels: window and overhead light within 1 to 4 deg of the daylight direction; lamps 1 to 15 deg (wood desk 7 to 12,
  ottoman mid and warm 11 to 15). Length falls from about 2.9 (home daylight) to about 1.1 (wood, brightness 3).
- Traps: the red jar with the teal label (median 4.8 deg, 20 of 26 inside S), the red cube toy (0.4), the pill
  blister packs (5.6), the flat blue tin (9.0) point like barrels. **The red-and-white package that stopped the
  weak-stripe line points away (23.6 deg)**, as does the Vaseline tin (24.2).
- For information (in-sample, nothing run through the detector): with T = 14.0 deg and L = 0.535 fitted on all places,
  weak candidates passing direction, length and today's guards: 29 on barrels, 33 off (jar 19, toy 3), 0 on clean
  empty frames, 11 on cluttered empty frames.
- Rank 3: blue paint and the tables follow one line; orange paint follows it at one place (wood 0.89, ottoman 0.85)
  but between places it moves mostly across it. The line is 5.2 deg from orange-to-blue at home daylight (the report
  guessed 13; median over conditions 9.4). Across the line, orange paint and the wood desk overlap (best-threshold
  error 0.09 to 0.45); along it they separate better (0.03 to 0.17).

**Takeaway.** "Compare, do not name" holds in part: the three-channel direction stays within about 12 deg across
every in-scope light, and it removes the two traps a single red-blue number could not (the package, the Vaseline
tin). But it cannot remove a red object with a teal or blue band (the jar, the toy): to the ratio they are a barrel.
So the floor cannot drop on this test alone; part 1 was not run. For rank 3, a lamp model with one slide per barrel
would slide orange toward blue (5 to 10 deg apart), and orange paint does not follow the line between places.

**Cautions.** The traps were named by me from crops; G counts each object once per frame, so the jar weighs 26 of 57;
counted once per object, G would be about 12.6 in `fixed` (just above S: no stop) and 10.7 in `prereg` (stop). The
"clean" correction was made after the first look. Two campus close-ups (box ending 2 to 3 px above the frame's bottom)
stay in `fixed`. All frames are train frames that also shaped stage 11. Nothing here was judged, so there is no
found / lost count and no flicker number.

**Next (Tanush decides).** (1) The direction test as a narrow extra guard, aimed at the package-like objects, with the
jar left to a check of another kind (outline, neck, label height: earlier logged ideas), would need its own
pre-registered plan. (2) Rank 3's follow-on as specified (slide the daylight colors along the line) is not supported:
the rank 3 agent should read `MEASURE.md` first. Nothing merged; no shared file changed.
