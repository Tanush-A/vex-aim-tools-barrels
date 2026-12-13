# ENTRY: L-b, stage 12's specks (2026-12-12 to 2026-12-13)

Branch `wip/exp-lb-specks` (from `wip/versions` 8344a00; `wip/exp-lg-table` merged for the table reader;
`check.py --clean` cherry-picked). Plan: `PREREG.md`, committed (b57891b) after the measuring step and before any
judged run, amended twice before or during the first judged command, never after a result. Train frames only; no test
frame, no new data, nothing learned, nothing fitted; brightness 1 out of every number; Dave's two frames looked at
only. Default path untouched: `today` is still 168.08 of 219 and identical to `pipeline.detect_frame` (check.py's own
check); `python -m pytest` 1087 passed. Not merged anywhere.

## Short answer

**Can solid clumps be told from specks? No.** The barrels that only stage 12 finds are not solid paint. They are a
body with a hole where the highlight is, a thin lid arc, a few bands, and in N10S1 often only the outline of a
stripe. Some strays are solid (a jar label, a tin, the dark doorway behind the wood desk). Every rule that asks for
solid paint loses 3 to 13 of C1s's 21 such barrels and 7 to 34 of N10S1's 39. The rule as named, "stage 12 paints
only solid, barrel-shaped clumps", hit the stop condition at the measuring step and was not judged.

**What does work, on C1s:** the "barrel-shaped" half alone. A clump that cannot fit ONE barrel loses its paint (wider
than 1.2 x, or taller than 1.15 x, the largest barrel that can hold it; both numbers are the detector's own).
`C1s_shape` under the camera-matched noise:

- Stray boxes that come and go: **54 -> 42** (limit 47). **The flicker clause passes and the count gate passes.**
  C1s fails the flicker clause on exactly this number.
- Found on the clean photos: 184.81, the same. Black table: 17 of 26 on the clean photo and 21 17 19 18 19 22 on the
  six seeds, the same as C1s on every one.
- No box on a clean empty frame in any run.

**It does nothing for N10S1.** The what-if expected no stray removed there, and `N10S1_shape` finds what N10S1 finds.

**Option 2 (skip stage 12 where the table is close to a barrel color): measured, not judged.** The table is never
close at the bathroom, where the strays are. It is close at the pale wood, the wood desk and the ottoman, where
stage 12 finds barrels.

**The gain rests on few frames:** 9 frames change (8 with fewer strays, 1 with more), at three places.

## The table

Camera-matched noise. Found = placements of 219 on the clean photos. Black table = found of 26: the clean photo / the
six seeds. Strays = stray boxes that come and go on the gated frames (limit 47 = today's 36 + 11).

| version | noise | found | black table: clean / seeds | seeds PASS vs today | count gate | flicker clause | strays (stage 12's) |
|---|---|---|---|---|---|---|---|
| today | cal | 168.08 | 5 / 7 8 7 4 7 9 | | | | 36 (0) |
| C1s | cal | 184.81 | 17 / 21 17 19 18 19 22 | 4 of 6 | PASS | FAIL (strays) | 54 (31) |
| **C1s_shape** | cal | 184.81 | 17 / 21 17 19 18 19 22 | 5 of 6 | PASS | **PASS** | **42** (19) |
| N10S1 | cal | 189.17 | 21 / 19 17 21 19 22 20 | 6 of 6 | PASS | FAIL (strays) | 75 (29) |
| N10S1_shape | cal | 189.17 | 21 / 19 17 21 19 22 20 | 6 of 6 | not run | not run | not run (the what-if says no change) |
| C1s, N10S1 | old | 184.81, 189.17 | 17 / 17 15 18 17 17 18; 21 / 21 13 14 18 15 17 | 6 of 6, 6 of 6 | PASS, PASS | PASS, FAIL (strays 32, limit 28) | 26 (13), 32 |
| C1s_shape, N10S1_shape | old | not run | not run | not run | not run | not run | not run |

Full table: `results/2026-12-12_lb_specks/compare.md`.

## Not run (the coordinator's compute triage of 2026-12-13, not the results)

With one OpenCV thread a frame cost 2 to 3 times the planned time and other workers waited hours for a slot. Dropped:

- Every check under the old noise, both versions.
- `N10S1_shape`: its flicker run, count gate and flicker clause.
- The seed runs against the base (`--base C1s`, `--base N10S1`). In their place: the clean-photo judge against the
  base, and the two runs against today side by side on the same six re-shot photos. No formal verdict of version
  against base on the seeds.
- The census (which step drew each stray box) of `N10S1_shape` and of anything under the old noise. For `C1s_shape`
  under the camera-matched noise it was run after all, because the coordinator's second message asked for that split.
- The measuring step under the old noise for N10S1. It ran once and lost its record to a fault in my script (a check
  against a stored file in an older layout; fixed). About an hour of a slot was wasted. Not run again.

## 1. Measuring (no detector changed; `clumps.py`, `clump_tables.py`, `look.py`)

`clumps.py` replays the flicker run with the measuring hook and an empty rule. It reproduces the stored runs exactly
(stray counts equal on 231 of 231 frames: C1s under both noises, N10S1 under the camera-matched noise). A clump is a
group of pixels stage 12 paints that touch. Its core is the side of the largest square painted in full. `S` is the
stripe height of the smallest barrel that can hold the clump, `Wmax` and `Hmax` the size of the largest.

| | C1s, cal | C1s, old | N10S1, cal |
|---|---:|---:|---:|
| barrels only stage 12 finds, distinct (box-runs; on the clean photo) | 21 (113; 7) | 20 (115; 7) | 39 (161; 14) |
| of them at the black table | 13 | 13 | 17 |
| stage 12's stray boxes, distinct (box-runs; on the clean photo) | 32 (113; 4) | 15 (62; 4) | 29 (55; 4) |
| of them that come and go | 31 | 14 | 29 |
| main clump, core / S, 10th / 50th / 90th %: barrels | 0.51 / 0.79 / 1.27 | 0.52 / 0.82 / 1.30 | 0.27 / 0.70 / 1.15 |
| the same: strays | 0.36 / 0.55 / 2.74 | 0.37 / 0.55 / 2.27 | 0.34 / 0.61 / 1.63 |
| paint share of the box: barrels | 0.25 / 0.56 / 0.69 | 0.24 / 0.52 / 0.69 | 0.27 / 0.50 / 0.65 |
| the same: strays | 0.15 / 0.24 / 0.61 | 0.16 / 0.25 / 0.64 | 0.19 / 0.35 / 0.53 |

What the crops show:

- Bathroom tile: the cabinet base at the horizon is painted as lines 1 to 3 pixels thick. The stray box holds paint
  on 12 to 27 % of its pixels. These are the specks.
- Wood desk: the dark doorway is one solid region far bigger than a barrel, reaching above the horizon.
- Glass, one cluttered frame: big solid regions on a tape roll, a pencil, paper.
- A jar label and a tin: solid, barrel-sized, two colors. No shape rule can tell them from a barrel.
- A barrel behind another at the black table is found from its lid arc alone, about half a stripe thick.

Tables: `results/2026-12-12_lb_specks/clumps_cal/*.md`, `clumps_old/C1s.md`. Crops are made by `look.py` (not
committed).

## 2. The what-if: stage 12 alone with each rule (`whatif.py`, `candidates.json`, `lopo.py`)

Stage 12 is run again from the stored masks and boxes. Rule "none" gives back the version's own boxes. The candidates
and their numbers were committed before the scan ran. Kept = distinct barrels only stage 12 finds; removed = stage
12's stray boxes that come and go.

| rule | C1s cal: kept of 21 / removed of 31 | C1s old: of 20 / of 14 | N10S1 cal: of 39 / of 29 |
|---|---|---|---|
| core at least 0.5 x S | 17 / 14 | 16 / 10 | 24 / 20 |
| core at least 1.0 x S | 8 / 18 | 5 / 11 | 5 / 24 |
| core at least 4.3 px (the stripe of a 16 px barrel) | 17 / 19 | 17 / 11 | 24 / 17 |
| **fits one barrel** | **20 / 12** | **20 / 5** | **38 / 0** |
| solid (4.3 px) and fits one barrel | 16 / 29 | 17 / 14 | 25 / 21 |
| the box holds paint on 0.3 of its pixels | 19 / 18 | 18 / 8 | 38 / 13 |
| option 2: table within 0.35 x d | 19 / 0 | 18 / 0 | 34 / 1 |

- The what-if predicted the judged result exactly: 12 strays removed, and C1s went from 54 to 42.
- Leave one place out: C1s picks "fits one barrel" with all places and in 4 of 6 folds under the camera-matched noise
  (5 of 6 under the old). With the black table left out the pick is a box-fill rule, which then loses 4 of the 13
  black-table barrels. N10S1 picks the 0.3 box-fill rule in every fold. The pick is not the same in the two versions.
- The 0.3 box-fill rule was not judged: it loses two C1s barrels at the black table (the barrels behind another one,
  found from the lid arc), one of them found in 10 runs of 11.

Option 2, how near the table is to the nearer barrel color (share of d, median over the frames with stage 12, C1s,
camera-matched noise): bathroom tile 0.55, black table 0.77, glass 0.51, ottoman 0.46, wood desk 0.41, pale wood 0.26.
Of 113 stray box-runs, 3 are in frames with the table within 0.35.

## 3. The judged run (`check.py`, camera-matched noise)

`C1s_shape` against the pre-registered clauses, as the amendment reads them:

| clause | result |
|---|---|
| 1. clean photos: PASS against today, not FAIL against C1s | PASS against today (184.81). Against C1s: NO CLEAR DIFFERENCE, +0.00, gained 0 / lost 0, every place the same |
| 2. seeds against today: no more FAILs than C1s (2) | 1 FAIL (seed 4, found at home white, which C1s shares). Seed 3 turns from FAIL to PASS |
| 2. seeds against C1s | not judged formally. Side by side on the same re-shots: found +0.00 on five seeds, +0.25 on one; no place lower on any seed; boxes off a barrel lower on every seed (9.2 9.0 9.9 9.3 10.0 10.9 against 9.6 11.5 12.5 11.4 10.9 12.8) |
| 3. count gate | PASS. No protected place is worse by more than its margin (lower inside the margin: glass, bathroom, as C1s) |
| 4. flicker clause | **PASS.** Stray boxes that come and go 36 -> 42 against today, margin 11 (C1s: 54, FAIL). Every other measure is better than today |
| 5. no box on a clean empty frame | 0 in every run |
| 6. steady within 6 of C1s; flickering share within 1.14 points | 368 against 369; 12.8 % against 12.6 % |

- On the clean photos one box differs: the stray stage 12 box of `lampmid3_bathtile_edge_01` is gone. Boxes off a
  barrel 3.72 -> 3.47.
- Where the 12 strays went (`results/.../strays_by_place_C1s_shape_cal.md`): wood desk 6 -> 1 (3 frames), bathroom
  tile 27 -> 22 (4 frames), glass 12 -> 10 (one frame 7 -> 4, one frame 1 -> 2). 22 of the 42 that remain are at the
  bathroom tile.
- Shown through the tracker: a shown box goes on or off for 21 of 429 barrels, the same as C1s.
- By the step that drew them (`census_run.py`; its stray counts equal the flicker run's on 231 of 231 frames). Only
  stage 12's change, as the what-if said (31 -> 19):

| stray boxes that come and go (bright / dim) | C1s | C1s_shape |
|---|---|---|
| stage 12 (alone or with another step) | 31 (6 / 25) | **19 (4 / 15)** |
| stage 11 (contrast, frame edge) | 9 (1 / 8) | 9 (1 / 8) |
| stages 1-10 | 11 (5 / 6) | 11 (5 / 6) |
| body proposer | 3 (0 / 3) | 3 (0 / 3) |
| all | 54 (12 / 42) | 42 (10 / 32) |

`N10S1_shape`, what was finished: PASS against today on the clean photos (189.17) and on all six seeds. Beside N10S1:
the black table the same on the clean photo and every seed; found the same on five seeds and 0.11 lower on one (wood
desk); boxes off a barrel the same on four seeds and higher on two (5.6 -> 7.6, 8.3 -> 8.4). On the clean photos it
adds one box, a second box on a barrel that already has one (`lampwarm6_bathtile_clutter_01`): taking a big clump
away left paint that the detector reads as a barrel. Against N10S1 on the clean photos (`check.py --clean`): NO CLEAR
DIFFERENCE, +0.00, gained 0 / lost 0, boxes off a barrel 2.72 -> 2.97.

**Verdict by the plan:** `C1s_shape` passes clauses 1, 3, 4, 5 and 6 and clause 2 against today, under the
camera-matched noise. Clause 2 against C1s was not judged formally (triage); side by side nothing is lower. Under the
old noise nothing was judged. `N10S1_shape` has no verdict.

## For Tanush (choices; none is made here)

1. `C1s_shape` in place of C1s as the lead candidate. It is C1s on every clean photo but one stray box, and the first
   C1s version to pass the count gate and the flicker clause under the camera-matched noise without losing a barrel
   at the black table. Its check under the old noise is still owed.
2. The bathroom cabinet specks stay (22 strays there). No shape rule on the paint removes them without losing
   barrels. They need another idea: stage 12 judged in noise units, or a check in stages 1 to 10 that a box holds
   enough paint, with the lid-arc barrels exempt.
3. N10S1's flicker problem is not stage 12's: it has 75 strays against a limit of 47 and stage 12 draws 29.

## Cautions

- **I went past the task's example stop bar.** By "keeps 95 % of the barrels and removes half of the strays", in the
  gate's unit, nothing qualified ("fits one barrel": 95 % and 39 % in C1s). I judged it anyway because the what-if
  said it would bring C1s under its limit at no cost in barrels. PREREG.md says so before the run.
- **Few frames.** The gain is 9 frames at three places, all dim or cluttered. The margin to the limit is 5 boxes.
- **One noise, one round.** Only the camera-matched noise was judged. Under the old noise C1s already passes; the
  what-if there removes 5 of stage 12's 14 strays and loses no barrel.
- **The rule was picked on these train frames** among 15 candidates. Its two numbers are the detector's, but the pick
  is a choice, and with the black table left out the pick would have been a worse rule.
- **Known cost:** two touching barrels that every earlier step misses and stage 12 paints as one clump lose their
  paint. None of the measured barrels is such a pair. A barrel whose paint joins a larger same-colored surface is
  lost too (one barrel per version in the what-if, each found in one run of 11).
- **It can add a box** by taking paint away (one second box on a barrel in N10S1, one frame with one more stray in
  C1s).
- The what-if does not run what comes after stage 12 (C1s's body proposer). Here it agreed with the judged run to
  the box.
- The calibrated noise's dim part still rests on 13 recorded frames at two places; the bathroom tile has no
  recording.

## The switch, and how it sits with the other keys

The rule is on when a version spec has `"s12_solid": {"fit": [1.2, 1.15]}`. Without the key nothing changes.

- It needs stage 12: `"stack": [.., .., true]`. In a spec without stage 12 the key does nothing.
- It acts inside stage 12 only (the hook `Stage12.filter_paint`), on the paint, before stages 1 to 10 read it.
- The cutout (`cutout`) runs before stage 12 and the body proposer (`body`) after it: both go with it unchanged.
  `C1s_shape` has both.
- The still camera (`avg`, `x_mask`) wraps the whole detector. The rule keeps nothing between frames, so there is
  nothing to reset. `C1s_shape` has both.
- `s12_persist` (the rules of 2026-12-10) puts its own `Stage12` in the same place. The two are NOT composed: a spec
  with both keys stops with a clear error.
- Other keys of the same dict are what-if rules only (`core`, `floor_w`, `min_core`, `of`, `fill`, `table`); none is
  in a version spec.

Both versions run by name: `versions.make("C1s_shape")`, `versions.make("N10S1_shape")`.

## The two long runs that ended with exit code 1

- `L-b step1 scan` (84 minutes): the tables and the what-if scan under the camera-matched noise for both versions
  finished and are kept. The old-noise measuring then finished for C1s (kept) and ran to the end for N10S1, where my
  script crashed in its last step, comparing with a stored file in an older layout, before writing the record. LOST:
  the N10S1 old-noise record (about an hour of a slot), and with it the old-noise tables and scans of that sequence
  (C1s's were made in the next one).
- `L-b judged round` (3.6 hours): produced the C1s old-noise tables and scan, a four-frame smoke test of the harness,
  the judge of `C1s_shape` and `N10S1_shape` against today on the clean photos and six seeds, and the flicker run of
  `C1s_shape`, all under the camera-matched noise. It was then STOPPED ON PURPOSE after the coordinator's triage (I
  parked the N10S1 spec so the check ended right after the C1s flicker run): that is the exit code 1. Nothing was
  lost. Not done because of it: `N10S1_shape`'s flicker run and gate, everything under the old noise, the seed runs
  against the bases. The gate of `C1s_shape` was made afterwards from its stored flicker run (`finish_gate.py`).

## Files

`PREREG.md`; `solid.py` (the hook `Solid12`, the clump table, the rules; spec key `s12_solid`, off by default);
`clumps.py`, `clump_tables.py`, `clump_rules.py`, `look.py` (measuring); `whatif.py`, `candidates.json`, `lopo.py`
(the scan); `finish_gate.py`, `census_run.py`, `compare.py`, `strays_by_place.py`. Specs:
`experiments/versions/specs/C1s_shape.json`, `N10S1_shape.json`. One line each in `arms.py` (the key and its loader)
and `results/.gitignore`. Results: `results/2026-12-12_lb_specks/` (`clumps_cal/`, `clumps_old/`, `whatif_cal/`,
`whatif_old/`, `versions_cal/`, `clean_vs_C1s/`, `clean_vs_N10S1/`, `compare.md`, `strays_by_place_C1s_shape_cal.md`).
The per-clump records (`clumps_*/*.json`, 7 to 9 MB each) are not committed; `clumps.py` makes them again.
