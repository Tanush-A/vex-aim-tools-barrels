# L-b: stage 12's specks (plan, 2026-12-12)

Written after step 1 (measuring only, no detector changed) and before any judged run. Branch `wip/exp-lb-specks`
from `wip/versions` (8344a00), with `wip/exp-lg-table` merged for the table reader. Train frames only; no test frame,
no new data, no learned part; brightness 1 out of every number (the gated frames, as the flicker gate); Dave's two
frames looked at only (stage 12 adds no box on either; no number from them). Defaults untouched.

## Step 1, what was measured (no judged claim)

**How.** `clumps.py` replays exactly the flicker run of `check.py` (each gated train frame as the photo + 10
re-shots; a version that keeps frames is reset per photo) with the measuring hook and an empty rule. It reproduces the
stored runs exactly (stray counts equal on 231 of 231 frames, C1s and N10S1). A CLUMP is a group of pixels stage 12
paints (either color) that touch, diagonals included. Per clump: its CORE (the side of the largest square painted in
full), the same with the paint already there, its box, its convex hull, and the barrel at its row from
`barrels.geometry`: `S` = the stripe height of the smallest barrel that can hold it (base at the clump's bottom row),
`Wmax`, `Hmax` = width and height of the largest barrel that can hold it (lid at the clump's top row). Each clump is
filed by what it ends as. `whatif.py` then runs stage 12 ALONE again from the stored masks and boxes with a rule (the
picture is made again and checked against a checksum; rule "none" gives back the version's own boxes), so the effect of
a rule on stage 12's boxes is counted, not guessed. What runs after stage 12 (C1s's body proposer) is not run again.

**Under the camera-matched noise** (`results/2026-12-12_lb_specks/clumps_cal/*.md`, `whatif_cal/*_scan.md`):

| | C1s | N10S1 |
|---|---:|---:|
| barrels only stage 12 finds, distinct (box-runs; on the clean photo) | 21 (113; 7) | 39 (161; 14) |
| of them at the black table | 13 | 17 |
| stage 12's stray boxes, distinct (box-runs; on the clean photo) | 32 (113; 4) | 29 (55; 4) |
| of them that come and go | 31 | 29 |
| the version's stray boxes that come and go, all steps (limit 47) | 54 | 75 |

Strays by place: C1s bathroom tile 21, glass 6, wood desk 5; N10S1 bathroom tile 11, glass 11, wood desk 4, ottoman 3.

**What the paint looks like** (crops, `look.py`):

- Bathroom tile: the dark cabinet base at the horizon, painted as lines 1 to 3 pixels thick. The box drawn on them
  holds paint on 12 to 27 % of its pixels.
- Wood desk: the dark doorway behind the desk, one SOLID blue region far bigger than a barrel, reaching above the
  horizon. The stray box sits where it meets the desk's own orange paint.
- Glass (one cluttered frame): large solid regions on a tape roll, a pencil and paper.
- A jar label and a tin (bathroom, glass): solid, barrel-sized, two colors. A known look-alike.
- The barrels only stage 12 finds are NOT solid: a body with a hole where the highlight is, bands, the thin lid arc of
  a barrel behind another, and in N10S1 often only the outline of the stripe in specks next to a body the fixed colors
  painted.

**So solid does not separate.** The main clump (most pixels in the box) of a box, core / S, 10th / 50th / 90th
percentile: barrels 0.51 / 0.79 / 1.27 against strays 0.36 / 0.55 / 2.74 (C1s); 0.27 / 0.70 / 1.15 against
0.34 / 0.61 / 1.63 (N10S1). Paint share of the box: barrels 0.25 / 0.56 / 0.69 against strays 0.15 / 0.24 / 0.61
(C1s). The two overlap on every measure.

**The what-if** (stage 12 alone, camera-matched noise). The candidate rules and their numbers were committed
(`candidates.json`, 4033188) before the scan ran. Kept = distinct barrels only stage 12 finds that some run still
finds; removed = stage 12's stray boxes that come and go.

| rule | number from | C1s: kept of 21 | C1s: removed of 31 | N10S1: kept of 39 | N10S1: removed of 29 |
|---|---|---:|---:|---:|---:|
| core at least 0.5 x S | half a stripe | 17 | 14 | 24 | 20 |
| core at least 1.0 x S | a stripe | 8 | 18 | 5 | 24 |
| the same with the paint already there (0.5 / 1.0) | | 17 / 12 | 11 / 15 | 32 / 13 | 16 / 18 |
| core at least 4.3 px | the stripe of a 16 px barrel (`min_width_px`) | 17 | 19 | 24 | 17 |
| **fits one barrel**: at most 1.2 x Wmax wide, 1.15 x Hmax tall | `body_width` 1.2; 1 + the edge tolerance 0.15 | **20** | **12** | **38** | **0** |
| core at least 4.3 px AND fits one barrel ("solid, barrel-shaped") | both | 16 | 29 | 25 | 21 |
| the box holds paint on at least 0.3 / 0.5 of its pixels | (a guess; box level) | 19 / 17 | 18 / 24 | 38 / 21 | 13 / 25 |
| option 2: skip stage 12 when the table is within 0.35 / 0.5 x d of a barrel color | `distinct` 0.35, `match` 0.5 | 19 / 16 | 0 / 5 | 34 / 20 | 1 / 10 |

- Every rule that asks for solid paint loses 3 or more of C1s's 21 barrels and 7 or more of N10S1's 39.
- "Fits one barrel" loses one barrel in each version, each found in one run of 11. In C1s it removes 12 strays: all 5
  at the wood desk, 5 of 20 at the bathroom, 2 of 6 at the glass table. In N10S1 it removes none.
- **Leave one place out** (`lopo.py`; the pick = at most 5 % of the barrels lost, then the most strays removed): C1s
  picks "fits one barrel" with all places and in 4 of 6 folds (black table left out: the 0.5 box-fill rule, which then
  loses 4 of the 13 black-table barrels; ottoman left out: no rule). N10S1 picks the 0.3 box-fill rule in every fold.
  The pick is not the same in the two versions.

**Under the old noise** (amended 2026-12-13, before any judged run): the same measuring ran for C1s (stray counts
equal the stored run on 231 of 231 frames). For N10S1 it ran to the end and then lost its record to a fault in
`clumps.py` (the check against a stored file in an older layout; fixed). So: the C1s tables and scan under the old
noise are written by the first commands of the same sequence that then runs the judged round, the N10S1 measuring
under the old noise is run again after the judged round, and both are reported in `ENTRY.md`. I do not read them
before the judged run is under way, and no number of the rule, the pass rule or the stop depends on them.

## The stop condition, and what it says

The task gave it as an example before anything was measured: stop if no rule keeps 95 % of the barrels only stage 12
finds while removing half of its strays. Read in the gate's own unit (distinct stray boxes that come and go, the
columns `whatif.py` printed before the scan):

- **The rule as named, "stage 12 paints only solid, barrel-shaped clumps": the stop condition is hit.** It keeps 76 %
  (C1s) and 64 % (N10S1) of the barrels. No solidity rule comes near 95 %. It is NOT judged.
- **Option 2 (the table reader): hit.** At the bathroom, where most strays are, the table is 0.53 to 0.64 x d from the
  nearer barrel color (never near); the near tables are the pale wood, the wood desk and the ottoman, where stage 12
  finds barrels. Skipping at 0.35 removes 0 and 1 strays and loses 2 and 5 barrels. It is NOT judged.
- **"Fits one barrel" alone: 95 % kept and 39 % removed in C1s; 97 % and 0 % in N10S1. Also under the bar of a half.**

**Decision on the open detail (mine, noted for the report).** By the example bar nothing would be judged. One run is
made all the same, of "fits one barrel" alone, for this reason: the item exists because C1s fails one check, stray
boxes that come and go under the camera-matched noise, 54 against a limit of 47. The what-if says this rule removes 12
of them and keeps every black-table barrel, which would be enough (about 42), and its two numbers are the detector's
own, fixed before the scan. Whether that holds in the full version is a yes or no that only the judged run gives. So
the bar used for going on is: at least 95 % of the barrels kept, and enough strays removed in the what-if to bring C1s
to its limit (7 or more). This is weaker than the example. The report says so first.

## The rule that is judged

Reached through `"s12_solid": {"fit": [1.2, 1.15]}` in a version spec (`solid.py`, the hook
`Stage12.filter_paint`). Off by default: no spec without the key changes.

- Before stages 1 to 10 read stage 12's paint, the paint is cut into clumps.
- A clump loses its paint when it does not fit ONE barrel: it is wider than 1.2 x the width, or taller than 1.15 x the
  height, of the largest barrel that can hold it. That barrel is the one whose lid's far edge is at the clump's top
  row (`geometry.bottom_row_from_top_row`); a nearer barrel would have its lid lower. A clump whose top is at or above
  the horizon fits no barrel.
- 1.2 is `DetConfig.body_width` ("one barrel is at most this x W wide"). 0.15 is `DetConfig.bottom_tol`, the edge
  tolerance. Nothing is fitted. The choice of this rule among the candidates is a pick on train frames (see leave one
  place out above).
- Known cost: two touching barrels that every earlier step missed and that stage 12 paints as one clump lose their
  paint. Among the barrels measured the widest main clump that stays is 1.08 x Wmax. The two barrels the what-if
  loses (one per version, each found in one run of 11) have a main clump joined to a larger surface: top above the
  horizon in C1s, 1.78 x Wmax in N10S1.

| version | what |
|---|---|
| `C1s_shape` | C1s + the rule. The candidate |
| `N10S1_shape` | N10S1 + the rule. The second base the project's rule asks for. The what-if expects no change in its strays, and N10S1 itself fails the flicker clause under both noises (32 against 28; 75 against 47), so this version cannot pass clause 4 here |

## Runs (one heavy command at a time, `--jobs 3`, through the slot wrapper)

```
check.py C1s_shape N10S1_shape --noise old --out results/2026-12-12_lb_specks/versions_old
check.py C1s_shape N10S1_shape --noise cal --out results/2026-12-12_lb_specks/versions_cal
check.py C1s_shape --base C1s --skip gate,flicker --noise old|cal --out results/2026-12-12_lb_specks/vs_C1s_<noise>
check.py N10S1_shape --base N10S1 --skip gate,flicker --noise old|cal --out results/2026-12-12_lb_specks/vs_N10S1_<noise>
census_run.py C1s_shape N10S1_shape --noise old|cal --stored results/2026-12-12_lb_specks/versions_<noise>
compare.py C1s_shape:C1s N10S1_shape:N10S1 > results/2026-12-12_lb_specks/compare.md
```

## Pass rule (`X_shape` against its base X; under BOTH noises, with each noise's stored margins)

1. Clean photos: the judge against today is PASS, and against X is not FAIL (so no place, the black table included,
   falls by more than its margin of 1).
2. Noise seeds against today: no more FAIL verdicts than X has under the same noise (C1s: old 0, camera-matched 2;
   N10S1: 0 and 0). Against X: no seed FAIL. (This is the clause the persistence rules of 2026-12-10 failed, at the
   black table.)
3. The count gate PASS.
4. The flicker clause PASS: every measure within its margin against today under that noise.
5. No box on a clean empty frame in any run.
6. Barrels not traded for strays: steady barrels not below X's by more than the steady margin (6); the flickering
   share not above X's by more than its margin (old 2.59 points, camera-matched 1.14 points).

`C1s_shape` passing all six is a candidate to replace C1s as the lead candidate. Reported for each version: found,
black table found on the clean photo and on each seed, seeds, count gate, flicker clause, stray boxes that come and
go and stage 12's share of them.

## Amendment, 2026-12-13 05:30: checks dropped (the coordinator's compute triage, NOT the results)

Written while the first judged command was running (`check.py C1s_shape N10S1_shape --noise cal`: its judge part,
clean photos and six seeds against today, had finished for both versions; the flicker run of `C1s_shape` was under
way). With one OpenCV thread a frame costs 2 to 3 times the planned time and other workers waited hours for a slot, so
the coordinator cut every item to its minimum. Nothing below was decided from a result.

Kept:

- `C1s_shape`, the one finalist: the full check under the camera-matched noise (judge on the clean photos and six
  seeds against today, the flicker run, the count gate and the flicker clause). The running command is let finish
  the flicker run of `C1s_shape`; the gate is then made from that stored run by `check.py`'s own `gate()`
  (`finish_gate.py`), so the numbers are the standard check's.
- `N10S1_shape`: what had finished (the judge on the clean photos and six seeds against today, camera-matched noise),
  and the clean-photo judge against N10S1 (`check.py --clean`).
- `C1s_shape` against C1s on the clean photos (`check.py --base C1s --clean`).

Dropped, not run:

- Every check under the old noise (the judge's seeds, flicker, gate), both versions.
- `N10S1_shape`: its flicker run, count gate and flicker clause under either noise.
- The seed runs against the base (`--base C1s`, `--base N10S1`). In their place the report sets the two runs against
  today side by side: the same six re-shot photos, so found and each place can be compared seed by seed, but the
  judge's formal verdict of version against base on the seeds is not made.
- The census of the judged versions (which step drew each stray box). Stage 12's share of `C1s_shape`'s stray boxes
  is therefore NOT measured; only the what-if's count of stage 12 alone is given.
- The measuring step under the old noise for N10S1 (the run that lost its record is not run again). C1s under the old
  noise was measured and scanned.

So the pass rule is read as follows: clauses 1, 3, 4, 5 and 6 for `C1s_shape` under the camera-matched noise only;
clause 2 against today as written, against C1s only by the side-by-side numbers. Under the old noise nothing is
claimed. `N10S1_shape` gets no verdict on clauses 3, 4 and 6.

**Added 2026-12-13 05:50** (after the results above were in; a measuring step, no rule or clause touched): the
coordinator's second message asked for the finalist's stray boxes split by the step that drew them. So the census of
`C1s_shape` under the camera-matched noise is run after all (`census_run.py`, one version, one noise).

## Stop

One round. No number, rule or clause is changed after a judged result, and no other candidate of the scan (box fill,
a combination) is judged after it. If `C1s_shape` fails a clause, that is the result.
