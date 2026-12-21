# ENTRY: the finalists of the color block M1 to M6 (2026-12-20)

Branches `wip/exp-color-block-finalists` and `wip/exp-color-block-finalists-gentle` (both from `wip/versions`). Plan:
`PREREG.md`, written before any item had a result; amendment 1 (which pieces entered) before any finalist ran;
amendment 2 (the gentler still camera on No-correction) and amendment 3 (not on With-correction; the added run)
before the runs they name. Train frames only. No test frame opened. Brightness 1 out of every headline number.
Nothing default changed: `Current` is `pipeline.detect_frame` in every run; `python -m pytest` 1130 passed on the
merged branch.

## Short version

- **One finalist passes everything: `No-correction+occluder-edge+light-following-blue`.** 194.17 of 219 placements on
  the clean photos (No-correction 192.5), 5 barrels gained, 0 lost. The same +1.44 over its base on every noise copy
  under both noise models. Count gate PASS and flicker clause PASS under both. Its one failing noise copy under the
  camera-matched noise is No-correction's own.
- **The gain is small.** The judge calls it "no clear difference" on the clean photos and on every copy: +1.44 against
  the +5.70 it takes to be sure. The five barrels are two physical barrels.
- **`With-correction+occluder-edge` passes the count rule and fails the flicker clause** under the camera-matched
  noise by one stray box (48; its base 45; limit 47). Under the judge's noise everything passes.
- **The gentler still camera does not pass as it is.** Against Current the finalist with it passes all six copies
  under both noise models, and the failing copy is fixed. Against its own base it fails three copies under the
  camera-matched noise and one under the judge's, each time on found at the black table.

## The three versions

| | `No-correction+occluder-edge+light-following-blue` | the same `+gentler-still-camera` | `With-correction+occluder-edge` |
|---|---|---|---|
| pieces | M4's occluder edge from the photo; M1b's blue limits that follow the light | the same and M5a's rule | M4's occluder edge |
| clean photos, in scope, of 219 | 194.17 (base 192.5) | 194.17, the same boxes | 199.75 (base 198.5) |
| clean photos, the judge's count | 188.44 (base 187.00) | 188.44 | 193.86 (base 192.61) |
| gained / lost against its base, clean | 5 / 0 | 5 / 0 | 2 / 0 |
| against Current, clean | PASS, 54 / 1 | PASS, 54 / 1 | PASS, 71 / 5 |
| boxes off a barrel, clean | 3.47 (base 3.47) | 3.47 | 2.72 (base 2.72) |
| box on a clean empty frame, any run | none | none | none |

## Against Current: the full checks

| | noise | noise copies PASS | count gate | flicker clause | steady | flickering | edge moves | strays that come and go | shown on/off | shown jumps |
|---|---|---|---|---|---|---|---|---|---|---|
| No-correction (base, stored) | judge's | 6 of 6 | PASS | PASS | 401 | 22 of 423 | 52 of 433 | 22 | 14 of 432 | 26 of 431 |
| `…+occluder-edge+light-following-blue` | judge's | 6 of 6 | PASS | PASS | 406 | 22 of 428 | 51 of 438 | 25 (limit 28) | 14 of 437 | 25 of 436 |
| the same `+gentler-still-camera` | judge's | 6 of 6 | PASS | PASS | 405 | 23 of 428 | 45 of 437 | 25 | 9 of 434 | 23 of 434 |
| No-correction (base, stored) | camera-matched | 5 of 6 (copy 4) | PASS | PASS | 375 | 53 of 428 | 73 of 438 | 43 | 18 of 435 | 37 of 432 |
| `…+occluder-edge+light-following-blue` | camera-matched | 5 of 6 (copy 4, as the base) | PASS | PASS | 380 | 54 of 434 | 75 of 444 | 45 (limit 47) | 18 of 440 | 37 of 437 |
| the same `+gentler-still-camera` | camera-matched | **6 of 6** | PASS | PASS | 383 | 51 of 434 | 83 of 439 | 41 | 18 of 434 | 38 of 434 |
| `With-correction+occluder-edge` | judge's | 6 of 6 | PASS | PASS | 402 | 36 of 438 | 74 of 443 | 26 (base 25; limit 28) | 9 of 442 | 36 of 442 |
| With-correction (base, stored) | camera-matched | 5 of 6 (copy 4) | PASS | PASS | 382 | 62 of 444 | 113 of 451 | 45 | 14 of 444 | 48 of 441 |
| `With-correction+occluder-edge` | camera-matched | 5 of 6 (copy 4, as the base) | PASS | **FAIL** | 385 | 62 of 447 | 113 of 454 | **48** (limit 47) | 15 of 446 | 48 of 442 |

Copy 4 under the camera-matched noise: No-correction and its finalist lose two half-hidden barrels at the home white
table (28 to 26). With-correction and its finalist have boxes on the cluttered glass frame over the limit (5.51).
The three stray boxes the occluder edge adds on With-correction are on `lampcool3_wood_occl_04`,
`lampwarm3_wood_occl_02` and `lampwarm3_wood_occl_04`. The two it adds on No-correction are at the bathroom tile.

## Against its own base: the six noise copies

Found by the judge's count, base to version, with barrels gained / lost. The verdict is the judge's, with the base as
the baseline.

| copy | `…+light-following-blue`, judge's noise | camera-matched | `+gentler-still-camera`, judge's noise | camera-matched | `With-correction+occluder-edge`, judge's noise | camera-matched |
|---|---|---|---|---|---|---|
| 1 | +1.44, 5 / 0 | +1.44, 5 / 0 | +1.78, 9 / 1 | +0.42, 8 / 3, PASS | +1.00, 1 / 0 | +1.00, 1 / 0 |
| 2 | +1.44, 5 / 0 | +1.44, 5 / 0 | −0.44, 10 / 8 | +0.33, 7 / 4, PASS | +1.00, 1 / 0 | +1.00, 1 / 0 |
| 3 | +1.44, 5 / 0 | +1.44, 5 / 0 | **−1.06, 10 / 6, FAIL** | **−0.06, 8 / 3, FAIL** | +1.00, 1 / 0 | +1.00, 1 / 0 |
| 4 | +1.44, 5 / 0 | +1.44, 5 / 0 | +1.56, 7 / 1 | +2.36, 12 / 6 | +1.00, 1 / 0 | 0.00, 1 / 1 |
| 5 | +1.44, 5 / 0 | +1.44, 5 / 0 | +3.56, 8 / 0 | **+1.33, 10 / 6, FAIL** | +1.00, 1 / 0 | +1.00, 1 / 0 |
| 6 | +1.44, 5 / 0 | +1.44, 5 / 0 | +3.69, 9 / 1 | **−0.22, 11 / 5, FAIL** | +1.00, 1 / 0 | +1.00, 1 / 0 |
| mean | +1.44 | +1.44 | +1.51 | +0.69 | +1.00 | +0.83 |

Boxes off a barrel for `With-correction+occluder-edge`, mean per copy: 5.14 to 5.25 under the judge's noise, 9.53 to 9.66
under the camera-matched noise. For `…+light-following-blue`: level but for one copy (+0.25) under each noise model.

Where no verdict is written it is "no clear difference": no count moved by more than a change that means nothing
moves it. The two PASS verdicts are for boxes off a barrel falling by more than the noise.

**The gentler still camera at the black table**, found there, base to version:

| copy | 1 | 2 | 3 | 4 | 5 | 6 | sum |
|---|---|---|---|---|---|---|---|
| judge's noise | 18 to 18 | 16 to 15 | **19 to 16** | 18 to 18 | 18 to 20 | 19 to 21 | 108 to 108 |
| camera-matched noise | 22 to 21 | 18 to 17 | **20 to 18** | 19 to 19 | **20 to 18** | **23 to 21** | 122 to 114 |

The place margin is one placement. Every FAIL is "found at home_black". Under the judge's noise the black table
swings both ways and is level over the six copies. Under the camera-matched noise it is lower on five copies of six.
What the rule buys in the same runs, camera-matched: the home white table 165 to 168 over the six copies (copy 4: 26
to 28), boxes off a barrel 9.77 to 7.93 per copy, boxes on cluttered empty frames lower or level on every copy.
M5a's entry says why the black table pays: there the still camera's extra paint itself finds barrels, and the rule
takes some of that paint out with the false paint.

## Verdict by the plan

The rule: PASS against Current on the clean photos; the count gate PASS; no box on a clean empty frame in any run;
against its base more gained than lost; no noise copy fails that the base version does not also fail. The flicker
clause is reported.

- **`No-correction+occluder-edge+light-following-blue` passes.** The one failing copy is the base's own. Flicker
  clause PASS under both noise models.
- **`With-correction+occluder-edge`: passes the rule, and fails the flicker clause.** Its failing copy against Current is the base's own. No copy
  fails against the base: +1.00 on eleven of the twelve copies, and level on copy 4 under the camera-matched noise (one
  barrel gained at the ABP white table, one lost at the pale wood). Flicker clause PASS under the judge's noise, FAIL under the
  camera-matched noise by one stray box.
- **`…+gentler-still-camera` does not pass.** Four copies fail against the base that the base, by construction, does
  not fail. The plan's sentence is read here in its strict sense: it counts the copies of step 3 as well as those of
  step 2. Read on step 2 alone (against Current) this version would pass, 6 of 6 under both noise models.
- `With-correction+occluder-edge+gentler-still-camera` was not run (amendment 3).

## Cautions

- **Few barrels.** The No-correction finalist's five gained barrels are two physical barrels: one held blue barrel at
  the wood desk under four lamp settings, and one barrel at the ABP white table. The With-correction finalist's two
  are one blue barrel at the ottoman under the warm lamp (`lampwarm6_ottoman_clutter_01`) and the same orange barrel at
  the ABP white table (`window_abpwhite_occlx_02`); under noise only the second is gained.
- **The judge does not call the gain a gain.** +1.44 and +1.00 are inside the margin of +5.70. What the runs show is
  that the pieces cost nothing measurable, not that they are a clear step up.
- **None of the pieces was seen by the test look,** which measured No-correction and With-correction as they stood.
- **A gap in the entry rule.** The rule for a piece that works on noise looked at the noise copies against Current.
  M5a's piece met it. Only step 3, the copies against the base, showed what it costs at the black table. Next time
  the entry rule for such a piece should ask for the copies against its base.
- **The black table is one place, 10 frames, 26 placements.** Its count under noise moves by two or three placements
  between copies for every version.
- The dim part of the camera-matched noise rests on 13 recorded frames at two places.

## Files

- `PREREG.md` with its three amendments; the specs `No-correction+occluder-edge+light-following-blue.json`,
  `No-correction+occluder-edge+light-following-blue+gentler-still-camera.json`,
  `With-correction+occluder-edge+gentler-still-camera.json` (registered, not run); `With-correction+occluder-edge.json`
  is M4's.
- `results/2026-12-20_color_block_finalists/`: `clean_vs_Current/`, `clean_vs_No-correction/`, `versions_old/`,
  `versions_cal/` (the full checks: `summary_vs_today.md`, `gate.md`, `flicker.json`), `vs_base_old/`, `vs_base_cal/`
  (`summary_vs_<base>.md`, `judge_vs_<base>.json` with found per place per copy).
- The gallery: `results/versions/gallery/index.html` (not committed), nine tabs, Dave's two frames in each.
