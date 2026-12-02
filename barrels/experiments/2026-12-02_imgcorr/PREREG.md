# PREREG — correct the picture before the pipeline (2026-12-02)

Branch `wip/exp-imgcorr` (from `barrels` e3c0674). Folder `experiments/2026-12-02_imgcorr/`. Outputs
`results/2026-12-02_imgcorr/`. **Written and committed before any judged run.** Decision that allows it:
`DECISIONS.md` 2026-12-02 ("image correction is on the table"). Experiment only: nothing is adopted without Tanush's
"understood"; no corrected picture is written to `data/`.

## Question

Does correcting the picture in memory before today's default (`pipeline.detect_frame`: hs colors `eb863d84`, stages
1–10, stage 11 stripe by contrast) find more barrels than today, by more than the noise, with no new box on a clean
empty frame and no place worse by more than its margin?

Why now. The 2026-11-27 white-balance experiment (`wip/exp-whitebalance`) ran before contrast was the default: full
corrections failed on boxes (warm bathroom orange turned pink, dark ottoman fabric blue); gray world at half strength
passed (+9.2 of 172) but 34 of its 38 gains were later found by contrast anyway. The miss analysis of today
(`results/2026-12-02_miss_causes/`): at the four hard places 151 of 165 misses lose a color at the color step; 42 are
too dark to read (pixels 7–20 of 255 at the brightness-1 lamp), 26 have a weak contrast signal (black-table glare),
53 orange barrels lose their blue stripe and lower body to brown/gray under the lamp. A white balance answers the
third; an exposure gain or tone lift the first; local contrast (CLAHE) perhaps the second.

Descriptive fact measured before writing this (brightness only, no detection): the 99th percentile of the brightest
channel below row 50 is 38–65 at every brightness-1 wood-desk frame and 38–147 at the ottoman mid-3 lamp; 166–255
elsewhere. The ottoman frames have a median of 14–37 but a 99th percentile up to 240 (a bright spot), so a single
gain for the frame barely lifts them; that is why the tone lift (F1) is in the list.

## The corrections (all numbers fixed now; code `corr.py`)

Pixels "readable" for an estimate: brightest channel in [40, 250) (as on 2026-11-27); fewer than 200 such pixels =
no correction for that frame. White-balance gains are held in [0.25, 4]. Every corrected picture is rounded and held
in 0..255 as uint8, then `pipeline.Frame.from_image`.

| id | correction | numbers |
|---|---|---|
| A1 | gray world, full | L = mean (R, G, B) of the readable pixels of the whole frame; g_c = mean(L) / L_c |
| A2 | gray world, half | the same, g_c = (mean(L) / L_c) ^ 0.5 (the 2026-11-27 passing arm, alpha fixed at 0.5 as every fold chose then) |
| B | white patch (robust max-RGB) | P_c = 99th percentile of channel c over the readable pixels; g_c = mean(P) / P_c, full |
| C | exposure gain | p = 99th percentile of the brightest channel over rows 50–479; one gain g = clip(200 / p, 1, 4) on all three channels (never darkens) |
| D | C then A2 | the exposure gain, then half gray world on the gained picture |
| E | CLAHE on lightness | 8-bit LAB; `cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))` on L only; a, b untouched |
| F1 | tone lift | per pixel, all three channels times 255 (V/255)^0.65 / V (V = brightest channel): hue and HSV saturation kept (but for rounding), dark pixels lifted most; 0.65 makes V = 15, the middle of the misses' 7–20, land on the brightness floor 40 |
| F2 | F1 then A2 | the tone lift, then half gray world |

No number is fitted on the frames, so nothing is judged leave one place out.

## The two modes (every correction in both: 16 arms)

- **W, whole pipeline:** `pipeline.detect_frame(corrected)`; the color step and the stripe by contrast see the
  corrected picture.
- **K, color step only:** mask = `segment(corrected)`; `detector.detect(mask)`; `contrast.add_boxes(original.rgb,
  mask, ...)`: contrast reads the original picture.

Note written in advance: a single gain on all three channels (C, and F1 per pixel) leaves hue and HSV saturation
unchanged except for rounding and clipping at 255, so in mode K, C and F1 act only through the brightness floor 40
(C = a per-frame floor of 40 / g; F1 = a floor of about 15) and through clipping.

## Expectations (written now)

- A1, B: fail on boxes, as on 2026-11-27 (the warm bathroom's orange goes pink, dark fabric goes blue).
- A2: inside the noise or a small pass; most of its 2026-11-27 gains are now contrast's.
- C, D: the brightness-1 wood desk (today almost nothing found there) and the
  ottoman mid-3 gain; elsewhere the gain is about 1, so little change. D may also recover lamp stripes.
- E: changes hue in dark frames (LAB round trip); uncertain; maybe helps the black table's weak stripe signal in W.
- F1: helps the ottoman and the brightness-1 desk; risk of boxes on dark noise (dark pixels have a random hue and a
  high HSV saturation), most at the black table.
- In mode W the contrast stage's `log((R + 8) / (B + 8))` sees larger numbers after C/F1, so its signal in dark
  frames grows: W may beat K for C/F1.

## Looking first (before judging)

Contact sheets on train frames only (`sheets.py`): two to three frames from each hard place (black table, wood desk
at brightness 1 and 3, ottoman, bathroom warm) plus one home frame and one clean empty frame: the original and every
correction, the picture and what the fixed color step paints on it. A correction may be dropped after this look only
for a failure that is plain on the sheet (for example, a table painted barrel color across most of the frame); the
reason is written in ENTRY.md. Otherwise every arm is judged.

## How it is judged

- `judge.run_many` with today's default (`judge.fixed_detector()`) as baseline and every arm, on the ordinary train
  frames (all 28 conditions, 261 frames, 219 placements); `judge.compare` per arm with the stored margins
  (`results/baseline/margins.json`). Test frames are refused by the judge and never opened.
- Reported per arm: verdict, found of 219 placements, Δ found, frames gained / lost (per frame and per barrel),
  boxes not on their barrel, boxes on empty frames (clean and cluttered), place by place.
- **The best arm:** among PASS arms, the largest Δ found; tie → fewer boxes not on their barrel; tie → cheaper in
  ms. If no arm passes, the best non-FAIL arm by the same order is named "best, not passing".
- **The never-regress gate** for the best arm (passing or not, for information): `report.py --gate` logic with
  `pipeline.detect_frame` replaced in-process by the corrected one (`gate_check.py`; the stored baseline, protected
  sets and margins unchanged, HOME with its leave-one-scene-out model as always).
- **Time:** ms per frame of each correction alone, mean over the judged frames, on this laptop.

## Not in this experiment

Learned models; any change to the color model, the detector or contrast; test frames.

---

## Addendum, round 2 (2026-12-02, written and committed before any round-2 run)

Asked by the coordinator after round 1 (D in mode W passed by +7.4, only 1.7 above the +5.70 margin). Same rules: train
frames only, nothing tuned, no merge. Arms checked: D-W, D-K, A2-K, each against today's default.

1. **Photo-noise robustness** (`noise.py`). The photo re-shot exactly as in `experiments/2026-12-01_noise_contrast/run.py`
   (`noisy`): per frame one gain from uniform(0.97, 1.03) and Gaussian noise sigma 2 per channel, rounded and held in
   0..255, the generator seeded by (seed, crc32(stem)); seeds 1–6 (its set E). For each seed, today's default and
   each arm run on the SAME noisy picture (the correction is applied after the noise); `judge.compare` per seed.
   Reported per seed: found(arm) − found(today), boxes not on a barrel, clean-empty boxes, the verdict. Read-outs
   written now: "robust" = Δ > 0 on all 6 seeds; "passes under noise" = Δ > +5.70 and verdict PASS on all 6 seeds.
   **If D-W is not robust, or passes on fewer seeds than D-K, D-K is named the better pick**; otherwise D-W stays.
2. **Vendor and Dave's frames** (`vendor_check.py`). `tools/report.py --vendor --places` (train frames with a vendor
   file), once for today and once with `pipeline.detect_frame` replaced in-process by D-W (as `gate_check.py`); and
   `report.py --places` rows for Dave's office frames (indicative: his boxes group touching barrels) for today vs D-W.
3. **The 15 barrels D-W loses** (`losses.py`): one picture each (today's box, D-W's box, the hand box, and the color
   step's paint on the original and on the corrected picture), looked at and each given a one-line reason.
