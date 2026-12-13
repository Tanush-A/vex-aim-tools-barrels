# L-f: the asymmetric sandwich for warm indoor light (plan, 2026-12-12)

Written after steps 1 and 2 (measuring only, no detector changed) and before any judged run. Branch `wip/exp-lf-warm`
from `wip/versions` (8344a00). Train frames only. No test frame, no new data, no learned part. Brightness 1
(`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out of every number and was never opened; brightness 3 is in.
Dave's two frames were looked at (`dave.py`, `results/2026-12-12_lf_warm/dave.md`). They motivated the form of the
rule. No number below comes from them, and `fit.py` cannot read them (`measure.json` holds train frames only).

## What was measured (no judged claim)

`measure.py` reads the 231 in-scope train frames once (474 labelled barrels). `tables.py` makes
`results/2026-12-12_lf_warm/parts.md` (step 1) and `sides.md` (step 2). `fit.py` makes `fit.md`.

**Step 1, under the warm lamps (5 sets, 60 plain barrels).** Share of each part's pixels painted in its own color:

| barrel, part | fixed colors | what refuses the rest | + stage 11 | R1 final (stage 12's share) | N10S1 final | wider windows, every pixel |
|---|---|---|---|---|---|---|
| orange, lid | 18 % | hue (80 %; median hue 17) | 43 % | 63 % (20) | 50 % | 68 % |
| orange, body above the stripe | 57 % | hue (42 %) | 82 % | 89 % (7) | 76 % | 97 % |
| orange, stripe (blue) | 13 % | hue and saturation (58 %), too dark (11 %) | 78 % | 78 % (0) | 52 % | 21 % |
| orange, body below the stripe | 94 % | | 98 % | 98 % (0) | 95 % | 99 % |
| blue, lid | 10 % | hue and saturation (64 %), hue (21 %) | 66 % | 66 % (0) | 57 % | 11 % |
| blue, body above the stripe | 12 % | hue and saturation (71 %; median saturation 36) | 88 % | 88 % (0) | 87 % | 23 % |
| blue, stripe (orange) | 80 % | hue (18 %) | 92 % | 97 % (4) | 87 % | 98 % |
| blue, body below the stripe | 12 % | hue and saturation (67 %), too dark (12 %) | 85 % | 85 % (0) | 67 % | 14 % |

So under a warm lamp the fixed colors paint the orange paint except where it is lit (the lid and the upper body go
over hue 13) and almost none of the blue paint (its saturation is about 40, the floor is 113, and its hue leaves
103 to 119). Stage 11 paints most of what is missing. The wider windows hold the lit orange and do not hold the blue.

**Step 2, the two sides.** On plain lamp-lit barrels the lower side is the weaker one on nearly every blue barrel
(8 of 8 at each wood set), but by little (medians 1.75 against 1.46 at `lampwarm6_wood`), and it stays above the bar.
Of the 95 barrels today misses: 20 have both sides at the bar, 15 have the lower side weak, 8 the upper side weak (7
of those at the black table and the white tables, not under a lamp), 45 have no side at the bar, 7 are cut by the
frame. For C1s (62 missed): 8 and 2. For N10S1 (52 missed): 13 and 3. ("7 of those": under window or overhead
light.) Most of the "lower side weak" barrels are only just under the bar (1.04 to 1.12 against 1.15) or are half
hidden from below by another barrel; none is a plain barrel with a strong upper side and a lower side at half of it.

**The Dave-like form does not exist on the train frames.** With the strong side clearly above the bar (S 1.5 or more)
and the weak side far under it (W 0.65 or less), at most 1 missed barrel per version gets a candidate when the weak
side is the lower one (at most 2 when either side may be weak), and at every such setting a thing on a clean empty
frame gets one too (`campus_light_neg_05`: a small tube with an orange base and a blue-white label). The jar, the pill blister packs, a dark pouch on the warm wood desk and the far edge of that desk have the
same pattern (`sides.md`, last table; named by looking at the crops of `look.py`).

## Hypothesis

Stage 11 refuses a barrel whose stripe differs clearly from the body above it and less from the body below it,
because both sides must clear one bar. Under a lamp the lower body is in the barrel's own shadow, and a dark pixel's
red-against-blue ratio is squeezed toward 0. A rule that lets the lower side be weaker, as long as it has the same
sign, finds barrels stage 11 misses. Step 2 says how far it can go on train: only a little under the bar.

## The rule

`src/barrels/contrast_asym.py`, off by default (`ContrastConfig.x_asym`, fields `x_asym_*` appended last).

- Per pixel: a = body above minus stripe, b = body below minus stripe (stage 11's own bands, signed for the barrel
  color). Only where both are positive: score = 1.15 × min(a / S, b / W). S is the strong side's bar, W the weak
  side's. With S = W = 1.15 this is stage 11's own score.
- **The weak side must be the lower one** (`x_asym_lower`, on). Decided here, not fitted: it is the mechanism (the
  shaded side), and on train it halves the places off a barrel (`sides.md`: either side against lower only).
- A candidate is found exactly as stage 11 finds its own (`contrast.find`: half of the window passes 0.5, the window
  mean reaches 1.15), then left out when it is stage 11's own point, inside a stage 11 candidate's box, or inside a
  box already found.
- It then goes through stage 11's own two checks and its own paint. Stages 1 to 10 run once more. At most one box per
  candidate is added: its color, holding its stripe point, on no existing box.
- **It runs last** (in a stacked version after the frame-edge rule and stage 12), and it only adds. Reason: R4 found
  that stage 12 learns colors from every box given to it, and a new stage 11 box made it paint a wall.

## The numbers (S and W): chosen on train by a fixed rule

`fit.py`, written after looking at the step 2 tables and before it was run:

1. Settings: S in 1.15, 1.3, 1.5, 1.75, 2.0 and W in 0.35, 0.5, 0.65, 0.8, 0.95, 1.05; the weak side is the lower one.
2. A setting is allowed only when no version (today, C1s, N10S1) gets a candidate on a clean empty frame.
3. Its score, summed over the three versions: missed barrels that get a candidate of their own color, minus
   candidates on no barrel or of the wrong color (all passing stage 11's two checks).
4. The highest score wins. Ties go to the larger S, then the larger W.

**Result (`fit.md`): S = 1.15, W = 0.95.** 19 missed barrels with a candidate (today 10, C1s 2, N10S1 7) against 6
candidates off a barrel (2 per version: the pill blister pack on `both_abpgray_neg_02`, a dark tin on
`window_glass_occlx_16`; both cluttered empty frames). So the fit picks the least asymmetric useful corner: the
upper side at stage 11's bar, the lower side allowed down to 0.95. Every setting with W of 0.65 or less is not
allowed (the clean empty campus frame).

**Leave one place out.** Nine folds pick the same two numbers. Without the wood desk the rule picks S = 1.3,
W = 0.8. So the leave-one-place-out result of a version is: its `_asym` run at the nine other places plus its
`_asymW` run at the wood desk (per-place found from the judge files). Both are reported.

## Versions

| version | what |
|---|---|
| `today_asym`, `C1s_asym`, `N10S1_asym` | the base plus the asymmetric sandwich with S 1.15, W 0.95 (the all-places pick) |
| `today_asymW`, `C1s_asymW`, `N10S1_asymW` | the same with S 1.3, W 0.8: the wood desk fold. Judged on clean photos and seeds only, read at the wood desk only |

## Runs (one heavy command at a time, through the slot wrapper, `--jobs 3`)

```
check.py today_asym C1s_asym N10S1_asym --noise old --out results/2026-12-12_lf_warm/versions_old
check.py today_asym C1s_asym N10S1_asym --noise cal --out results/2026-12-12_lf_warm/versions_cal
check.py C1s_asym C1s_asymW --base C1s --skip gate,flicker --noise old|cal --out results/2026-12-12_lf_warm/vs_C1s_<noise>
check.py N10S1_asym N10S1_asymW --base N10S1 --skip gate,flicker --noise old|cal --out results/2026-12-12_lf_warm/vs_N10S1_<noise>
check.py today_asymW --skip gate,flicker --noise old|cal --out results/2026-12-12_lf_warm/lopo_<noise>
```

## Pass rule (each version against its own base, under both noise models)

1. **Clean photos:** the judge's verdict against the base is not FAIL, and no barrel the base finds is lost.
2. **No box on a clean empty frame** on any run (clean, six seeds, the eleven runs of the flicker replay).
3. **Six noise seeds** against the base, old noise and camera-matched noise: no FAIL.
4. **The count gate** PASS. **The flicker clause:** no measure that the base passes under that noise turns into a fail.
5. **Boxes off a barrel** on clean photos: every new one is listed by name.

"Finds more barrels safely" = 1 to 5 hold, and on clean photos it gains more barrels (per frame) than it adds boxes
off a barrel. It is a **candidate** (worth a test look) only if the clean verdict is also PASS, that is found up by
more than the margin of 5.70 placements. The verdict that counts is the leave-one-place-out composition.

## Stop conditions

- **Before judging (form):** a setting with a candidate on a clean empty frame is never judged (rule 2). This already
  stops the Dave-like form: strong side clearly above the bar, weak side at half the bar or less.
- **Before judging (go or no go):** stop with no judged run if, at the pick, the candidates off a barrel are not fewer
  than the missed barrels with a candidate, summed over the three versions. Now 6 against 19: go.
- **One round.** No second fit after a judged result is seen. If the pass rule fails, that is the result.

## What I expect (written before the runs)

- Found is counted per placement, and a wood desk barrel is one of nine lamp settings. Ten more barrels on single
  frames are about +1.5 placements for today, about +1 for N10S1, about +0.2 for C1s. **The clean verdict will be
  NO CLEAR DIFFERENCE at best** (the margin is 5.70). The questions left are whether it is safe and what it costs.
- Up to two new boxes on cluttered empty frames per version (the blister pack, the dark tin).
- On Dave's two frames (looked at after the runs, changing nothing): the orange barrels read about 1.5 above and 0.5
  below, so W = 0.95 will not take them. The rule that would take them is the one train forbids.

## Amendment, 2026-12-13 (after the first judged run; the coordinator's compute triage, not a result)

Only the first run of "Runs" was done: `check.py today_asym C1s_asym N10S1_asym --noise old` (judge, six seeds, count
gate, flicker, all against today). It took 5.6 hours of a shared slot: one OpenCV thread costs 2 to 3 times what was
planned, and the machine slept. The coordinator read its judge files, ruled the asymmetric sandwich out as a finalist
(about +1.4, +0.1 and +0.9 placements against the three bases, with new boxes on cluttered empty frames) and asked
for the queued runs to be cancelled. **Dropped, never run:**

- the camera-matched noise run (`--noise cal`) of all three versions: its seeds, its flicker run, its gate;
- the runs against each base (`C1s_asym` against C1s, `N10S1_asym` against N10S1), both noise models: so no seeds
  against the own base. The clean-photo comparison with the base is read from the base's stored run instead;
- the wood desk fold (`today_asymW`, `C1s_asymW`, `N10S1_asymW`): so no leave-one-place-out composition. The numbers
  reported are the all-places pick, in-sample at the wood desk (nine of the ten folds picked it).

So pass rule items 1, 2 and 4 are answered under the old noise only, item 3 only against today, and "the verdict
that counts is the leave-one-place-out composition" cannot be given. The conclusion does not lean on the missing
runs: the version is not a candidate on the clean photos already. No number was changed and no other variant was run.

## Open details decided here

- The parts of a barrel come from the label box and the camera geometry (no part labels exist for the lamp sets).
- "Missed" = no box on the barrel at all in the version's stored clean run (`results/versions/<name>/boxes.json`).
- The part table reads version R1 for stage 12 (C1s is R1 plus proposers that the mask trace does not follow).
- `measure.json` (1.3 MB) is committed so that `fit.py` and `tables.py` run without a detector.
- In C1s the body proposer and the still camera wrap the stack. So there the pass runs after stage 12 but before the
  body proposer, which then sees its boxes as found. A barrel the proposer took before may get the pass's box in its
  place (seen on two frames in a first try of eight frames, before any judged run). The judge counts whether any
  barrel is lost by that.
- A first try on eight train frames (to see that the versions run) showed boxes on both cluttered empty frames the
  fit lists (the blister pack, the dark tin), in all three versions. Nothing was changed after it.
