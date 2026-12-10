# PREREG — R6 rank 5: a contrast that glare cannot fake (2026-12-09)

Written and committed before `measure.py` opens a frame. Branch `wip/exp-r6-glare` (from `wip/versions`). Spec: the
research report `docs/reports/RESEARCH-2026-12-09.md` (main checkout), section 6, rank 5.

## Hypothesis

Glare on a glossy barrel or table adds the light's own color, about equal R, G and B after white balance. Stage 11's
channel `log((R + 8) / (B + 8))` is a ratio, and an added constant pulls every ratio toward 1, so the stripe-against-body
strength shrinks under glare (the black table: 12 of 21 misses are "contrast there, too weak", strength 0.62 to 1.11,
`results/2026-12-02_miss_causes`). A difference of channels does not change when the same amount is added to all three.
So a stripe statistic built from channel differences, split into glare, shading and paint, keeps barrels strong under
glare while glare patches stay weak, and a second way to pass built on it finds barrels that today's strength floor
(1.15) drops, without boxes on glare.

## The statistic (code: `src/barrels/glareproof.py`; fixed before any frame is read)

For a stripe point (row y, column x), with the bands `contrast.row_bands` predicts and the usable pixels of
`contrast.usable` (dark under 25 and clipped at 250 left out):

1. Mean R, G, B of the stripe band S and the body bands U and L in that column.
2. Each band as a point in two opponent channels, `o1 = (R - B)/sqrt2`, `o2 = (R + B - 2G)/sqrt6` (the report's
   "R minus B" and "R plus B minus 2G", scaled to be orthonormal). Both are zero along equal R, G, B: the glare part is
   removed by construction. Length of `o` = chroma (RGB distance from gray).
3. Shading = a positive scaling of a color = a move along its own `o` direction, never past gray. The part of `o(S)`
   that no positive scaling of `o(X)` explains, and the same with S and X swapped; the smaller is the paint difference
   of the pair.
4. Sign from `o1` (stripe bluer than both bodies = orange barrel; redder than both = blue barrel), size = the smaller
   paint difference of (S, U) and (S, L).
5. **G2** = that size / max(largest chroma of the three bands, c0), **c0 = 20** RGB units, fixed now, not fitted
   (a black table reads about 2, a warm white wall about 35, dim orange paint about 36). Strength = its mean over the
   counting window (as stage 11's strength).
6. **G1** = the same size / mean brightness of the three bands (at least 25): the report's literal wording, measured and
   reported only, never judged. Reason for judging G2 and not G1, decided by arithmetic before any frame: with glare k
   on all three bands, G1's denominator grows by k exactly as the log ratio's does (orange body (200, 90, 30), blue
   stripe (30, 80, 160): the log ratio falls to 0.46 of itself at k = 100, G1 to 0.50, G2 stays).
7. **LR** = today's stage 11 strength.

Deviation from the report's wording, stated: the division is by chroma, not brightness (item 6).

## Step 1: measure (nothing judged)

`experiments/2026-12-09_r6_glare/measure.py`, train frames of the judge only (`judge.train_frames`), today's path.
Places measured in the main tables: `home_black` (black table), `home_glass` (glossy glass), `abp_gray` (glossy gray).
An all-place table is printed too, with and without brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`).

- **A barrel's value** under T (LR, G2, G1): the largest strength of T at a point inside its true box, of its own
  color, where today's share test passes (share >= 0.5). No such point: "unreadable" (it cannot clear anything).
- **Negative points**: points outside every true box grown by 15 % of its width and height, with share >= 0.5 for either
  color. Kinds: **smear** (under a true box: column inside the box, row from 0.15 to 1.5 box heights below its bottom;
  mostly the barrel's reflection), **glare-like** (not a smear; at least a quarter of its three bands' pixels in the
  window are bright and nearly gray: max channel >= 120 and min >= 0.6 x max, or clipped), **empty frame** (any point on
  a frame with no barrel), **other**. "Glare or smear" = smear, glare-like or empty-frame point.
- **Per place and statistic**: N = the strongest glare-or-smear negative; C = barrels (per frame) whose value is above N.
  Also the strongest negative of any kind and the barrels above it.
- **Route candidates** (for the fit and S2): the points the second way to pass would add (share >= 0.5, LR < 1.15),
  as `contrast.find` would pick them if ranked by G2 (floor 0.02, at most 60 a frame), each read by `contrast.measure`
  with today's numbers; skipped when inside a box of stages 1-10 (as stage 11 skips found barrels).
- Known limits to confirm or not: clipped glare (share of clipped pixels in each barrel's box against readability);
  a mirror image in glass (the smears' G2 against the barrels' at the glass table).
- Today's painted stage-11 candidates with their G2 (for the guard question below).

### Stop condition (numbers fixed now)

**STOP (no judged run) if either:**

- **S1:** summed over the three places, the barrels above their place's strongest glare-or-smear negative under G2,
  minus the same under LR, is **under 3** (G2 does not separate barrels from glare patches and smears better than LR).
- **S2:** with g_min fitted in-sample by the fit rule below on every train place (brightness 1 left out), **fewer than 3**
  barrel-frames at the three places that today misses (state missed or box off) get a route candidate, inside their box,
  of their color, passing `measure`, not inside a stage 1-10 box, with G2 >= g_min (no barrel missed today under glare
  becomes clearly stronger).

## Step 2: the judged rule (only if not stopped)

**Rule A, a second way to pass** (`ContrastConfig.x_glare_min`, `x_glare_c0 = 20`; off = 0, today's output byte for
byte). In `contrast.find`, a point is a candidate when its share passes (>= 0.5, unchanged) and **either** LR strength
>= 1.15 (today) **or** G2 strength >= g_min. Ranking, suppression, `measure`, `paint`, the second detector run: unchanged.
One fitted number.

**Fit rule** (`fit.py`, leave one place out): g_min = the largest G2 of a route candidate, on the training frames
(the other places, brightness 1 left out), that passes `measure`, is not inside a stage 1-10 box, and whose stripe point
is inside no true box of its own color; rounded up to the next 0.01. "Above every non-barrel route candidate seen in
training." The fit reads today's path (stages 1-10 of `pipeline.detect_frame`) for every base.

**Rule B, a guard** (refuse a painted stage-11 candidate whose G2 strength is under a floor): judged separately only if
step 1 shows that the floor "lowest G2 among today's painted candidates on a true barrel of their color, minus 0.01"
(train, brightness 1 left out) refuses at least 2 painted candidates that are on no true barrel of their color.
Otherwise reported and not judged.

**Bases:** `today` and `R1`; `N10S1` if time allows. Each judged version registered as `specs/<base>_q5.json`
with the all-place fit (a note says so).

**What is run:** `tools/judge.py --cand-fit fit.py:fit_<base>` (clean frames, leave one place out, against the base);
`experiments/versions/check.py <base>_q5 --base <base> --jobs 3` (clean and six photo-noise seeds, flicker on still
frames) with the all-place fit; the gate (`check.py <base>_q5 --base today --skip judge,flicker`). The six seeds are also
run leave one place out (`lopo_seeds.py`, the check.py seed loop with the per-place fit).

**Pass, per base, all of:** clean PASS by the judge (leave one place out); no noise seed FAIL (six of six PASS = strong;
PASS mixed with NO CLEAR DIFFERENCE = weak; said which); gate PASS; no box on a clean empty frame in any run; flicker
with brightness 1 left out (share of flickering barrels, shown on/off, shown jumps) not above the base version's.

**Round 2:** none planned. If one is run, its reason is written here and committed before it runs.

## What is not done

No test frame, no `~/Downloads/robot_snap*.png`, no new data, no learned model, no pixel rewritten, nothing fitted on
brightness 1, no tuning until something passes.
