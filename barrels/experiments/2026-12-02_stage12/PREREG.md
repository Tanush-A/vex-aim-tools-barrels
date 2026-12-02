# PREREG — Stage 12, "colors from this frame" (2026-12-02, branch `wip/exp-stage12`)

Written and committed **before any judged run**. Code: `src/barrels/stage12.py` (called by nothing that runs by
default), `experiments/2026-12-02_stage12/run.py`. What was run before this file was committed: a smoke test of the
module on 7 train frames (every 40th ordinary frame) to check that it runs, that its step 1 gives exactly
`pipeline.detect_frame`'s boxes, and its speed. Its output showed 0 added boxes on those 7 frames and the flood guard
firing on one wood-desk frame; no number below was changed after it except a speed-up that gives the same paint.
No test frame is opened (the judge refuses them).

## Hypothesis

Stages 1-10 need both colors in the mask; stage 11 paints a barrel only from a stripe it sees by contrast. Barrels
that a found barrel in the SAME frame would vouch for stay missed: a close-up (stripe below the frame), a frame-cut
one, a hidden one, one whose stripe the lamp made brown (miss group 1, 53 per frame), and those of group 5 (held,
close-up, hidden, 15). A found barrel shows what orange and blue look like in this photo, under this light. Painting
the frame's other pixels that look like those colors, and running stages 1-10 again, should find some of them. Risk:
a table or a thing of barrel color takes the paint (boxes off a barrel); the guards below are there for that.

## The method (every number; `Stage12Config` defaults)

After today's path (fixed colors `eb863d84`, stages 1-10, stage 11), for one frame, nothing carried across frames, no
pixel changed:

1. **Final mask.** The fixed mask plus what stage 11 painted (`contrast.contrast_mask` with the stage 1-10 boxes as
   `skip_boxes`, exactly as `add_boxes` does). Checked in the run: the boxes are identical to `pipeline.detect_frame`
   on every frame, else the run stops.
2. **No found barrel → nothing.** Stage 12 runs only when there is at least one box.
3. **References** (`feat` method). Feature per pixel = `contrast.features` (log R/G, log B/G, 0.5 x log brightness,
   offset 8). Usable = brightest channel in [25, 250) (stage 11's). Per color, the median feature of the usable
   pixels of that color in the final mask inside any found box; needs **40** pixels (`min_ref_px`).
   `d` = distance between the two references. Only one color has a reference: only that color can be painted and `d`
   = the distance between its reference and the table (the median of all free pixels, step 4).
4. **Free pixels:** under row **50** (the color step's gate), usable, OTHER in the final mask, outside every found box
   grown by **0.1** of its width / height (`box_grow`).
5. **Background colors:** the area under the gate cut into a **8 x 4** grid; each cell with at least **50** free
   pixels gives the median feature of its free pixels; a cell nearer than **0.35** x d (`distinct`, stage 11's) to a
   reference is dropped (it is barrel-colored); the table median likewise.
6. **Paint:** a free pixel becomes color c when c's reference is the nearest of all references (both colors and every
   kept background color) and nearer than **0.5** x d (`match`; stage 11 uses 0.6 inside a known box, this paints
   outside any box, so stricter). **Flood guard:** a color whose new paint covers more than **0.03** of the pixels
   under the gate is not painted at all (`flood_max`, selfcal's number).
7. **Re-run and add:** stages 1-10 (`detector.detect`, today's `DetConfig`) on the final mask plus the new paint. A
   box of that run is ADDED when it is on none of the existing boxes (`counting.is_on`, half of the smaller inside
   the other) and holds at least **20** pixels stage 12 painted (`min_new_px`). An existing box is never moved or
   removed.

## The arms (all written now; the judge compares each with today's `pipeline.detect_frame`)

| arm | what differs | eligible for "best" |
|---|---|---|
| `F_all` (main) | the method above; paint anywhere free | yes |
| `F_near` | paint only near a found box: within 1.0 box width left / right of it, from 0.5 of its height above its top to 0.25 below its bottom (touching, hidden, behind) | yes |
| `F_edge` | paint only in pieces that touch the frame's left, right or bottom edge (a piece = 8-connected new paint plus that color's existing pixels outside the grown boxes): close-ups and frame-cut barrels | yes |
| `H_all` | selfcal's idea instead of steps 3-6: per color, the hue 5th-95th percentile (S ≥ 60 pixels) and the 5th percentile saturation of that color's pixels in the final mask inside found boxes (40 pixels needed); the fixed sector widened to hold them +3 hue, the floor lowered to the 5th percentile −20, never under 60, a hue end moving at most 10; the color step re-run with the widened ranges; its new pixels painted where free (step 4, brightness ≥ 25); flood guard 0.03; step 7 | yes |
| `F_all_lopo` | `F_all` with `match` chosen **leave one place out** from {0.35, 0.5, 0.65}: for each held place, the value with the highest (found placements − 2 x boxes not on their barrel − 100 x boxes on clean empty frames) on the ordinary frames of the other places; tie → 0.5, then the smaller | yes |
| `F_all_m035`, `F_all_m065` | `F_all` with `match` 0.35 / 0.65: what the fit chooses from. Judged and printed as sensitivity, **not** eligible | no |

The fitted number is only `match` (the others are taken from stage 11 or selfcal, or set here before any run).

## How it is judged

- `judge.compare` (the standard pass rule, `results/baseline/margins.json`: found +5.70 / −4.75, any place −1.00,
  boxes not on their barrel +6.17 / −1.60, cluttered empty +3.60, a box on a clean empty frame fails), every arm
  against today's default on the 261 ordinary train frames (219 placements, 10 places). `F_all_lopo` with `lopo=True`.
- **Best arm:** among the eligible arms that are not FAIL and add no box on any empty frame, the most found
  (placements); within 0.5 of each other, fewer boxes not on their barrel; then the order of the table. If none is
  eligible: none is best, and that is the answer.
- **Never-regress:** `gate.compare` against `results/baseline/baseline.json` for the best arm (for `F_all_lopo`: the
  `match` most folds chose). Also for `F_all` if it is not the best (report).
- **Pictures:** for the best arm and `F_all`, every frame where an added box changes a barrel or adds a box not on its
  barrel: a contact sheet (the photo, today's boxes thin, stage 12's boxes thick, the truth boxes dotted white). I
  look at every one and write what they show in ENTRY.md.
- **Miss groups:** every barrel gained is looked up in `results/2026-12-02_miss_causes/misses.csv` (its group, at the
  four hard places), else "not in the miss list" (a place that list did not cover).
- **Time:** per frame, the time of today's path and the extra time of stage 12, both measured in this same run
  (the laptop is shared with three other experiment runs today: only the ratio means something).

## What would count as what

- PASS (+5.71 or more, nothing worse): worth a walkthrough with Tanush; it is main code if adopted.
- NO CLEAR DIFFERENCE with gains: reported with every changed barrel; not proposed for adoption on its own.
- FAIL: reported with the clause that failed and the pictures of the boxes it got wrong.
- Not done here: no number is changed after the judged run. A second round, if any, gets its own PREREG addendum.
