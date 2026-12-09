# R2, part "mask": why camera noise changes the color mask, and what steadies it (plan, 2026-12-09)

Written before the first judged run of each idea. Branch `wip/exp-r2-mask` (from `wip/versions`).
Train frames only. No test frame is opened. No new data. Dave's two frames are not read. No learned model.
Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is not a target: it is reported, never steered by.

## The question

Boxes flicker live on a still scene. Tanush: "why is the segmentation so easily changed with noise".
The working belief, not yet measured: each pixel is a hard yes or no at the hue and saturation limits; under lamp
light barrel pixels sit right on those limits; hue is jumpy on dim or weakly colored pixels.

## Part 1 and 2: measuring (no pass rule; these change nothing)

1. `still.py`: which of the six recordings are still, measured (camera shift by phase correlation, pixels changed).
2. `noise.py`: the real camera noise on the still stretches against the judge's synthetic noise (`metric.noisy`):
   size by brightness and channel, gain and white-balance drift, shape in space and in time, what it does to hue
   and saturation. `calib.py` + `realnoise.py`: if the synthetic noise has the wrong size or shape, a calibrated model
   for diagnosis. **The judge's noise is not changed.** Flicker is then reported under both.
3. `cause.py`: for the pixels inside the truth boxes, over the judge's 11 runs: the flicker rate by place and light,
   which limit says no, the distance to the nearest limit in noise units, how hue and saturation noise grow as chroma
   and brightness fall. For today's color step and for N10S1's (`colorx.sized`).
4. `split.py`: the 11 runs with noise only in the color step, and only in the rest: how much of the flicker of
   barrels comes through the mask at all.

## Part 3: fixes. One rule for all of them

Every fix is a version spec on three bases: `today`, `R1`, `N10S1` (`experiments/versions/specs/<base>_<fix>.json`),
judged with `python experiments/versions/check.py <base>_<fix> --base <base> --jobs 4` (pass rule on clean frames, six
noise seeds, flicker on still frames) and `check.py <base>_<fix>` for the gate.

**A fix WORKS on a base when all four hold:**

1. *Found does not drop.* No verdict FAIL (clean, six seeds). Found is not lower than the base's by more than one
   barrel (1.0), on the clean frames and on the mean of the six seeds.
2. *The gate passes.*
3. *No box on a clean empty frame:* none in the clean run and the six seeds; in the 11 flicker runs not more than the base.
4. *Flicker drops,* brightness 1 left out: the number of flickering barrels is lower than the base's by more than the
   square root of the base's number (what such a count moves by chance); shown on/off and shown jumps are not above
   the base's.

A fix that works on some bases only is reported as that. No arm is added or changed after its numbers are seen,
except to mend a bug (which would be said). Negative results are written down as they are.

## Fix (a): use the stillness (`tavg.py`, spec key `avg`)

**Fact used.** The detector is off while the robot moves (Dave), so k frames in a row show the same scene.
`noise.py` measured the real noise as nearly independent from frame to frame (a pixel's noise in two frames in a row is
0.03 to 0.13 alike; the mean of 3 real frames has 0.57 to 0.64 of one frame's noise, ideal 0.58).

**Hypothesis.** Reading the last k frames as one picture takes the noise at every pixel down by about the square
root of k, so fewer pixels cross a limit and fewer barrels flicker. It steadies everything that reads the picture
(the color step, stage 11, stage 12), not only one limit. It cannot fix a barrel whose box moves because of a hard
switch in the detector when the mask barely changes (another agent's part).

**Arms** (nothing fitted; k is the only number):

| arm | what |
|---|---|
| `med3` (the main arm) | each pixel and channel reads the middle value of its last 3 frames. A thing that moves in one frame leaves no ghost. Noise left: 0.67 of one frame |
| `avg3` | the plain mean of the last 3 frames. Noise left: 0.58. Only right when nothing moves |
| `med5`, `avg5` | the same over 5 frames (0.54 and 0.45): how much more a longer wait buys |

**How it is judged.**
- One still photo is one frame, and one frame is read unchanged. So the clean judge and the gate are the base's **by
  construction**. `selfcheck.py` asserts it; the clean row of `check.py` must show a change of exactly 0.
- Noise seeds: the base reads the re-shot copy of seed s; the fix reads k re-shot copies (seeds s, 1000 + s, ...) as
  one picture. `check.py` got a small hook for this (`still`).
- Flicker: the 11 runs are played in order through the wrapper, so run i reads the last k copies (the first runs read
  what there is so far, as a camera that has just stopped would).
- **Real frames** (`rec.py`), because averaging independent synthetic noise flatters the idea: the still stretches of
  the recordings found by `still.py`, with the fix on and off: raw gaps, one-frame boxes, shown on/off. And the six full
  recordings, four of which move, to see what it costs when the camera is not still.
- The replay again under the calibrated noise (`realnoise.py`), reported next to the judge's noise.

## Fix (b): pixel hysteresis (`maskx.py`, spec key `x_mask`, kind `hyst`)

**Mechanism.** The double threshold of Canny's edge detector. For every pixel and class, the distance to the nearest
limit in noise units: `z = (distance inside the limit) / (how much noise moves that reading at this pixel)`, with
hue moving by 40 x sigma / chroma, saturation by 255 x sigma / brightness, brightness by sigma (formulas from how hue
and saturation are computed; checked against the 11 runs in `cause.py`). `z >= 0` is exactly today's mask.
Pixels with `z >= hi` are seeds; pixels with `z >= lo` are kept when they hang together with a seed (8 neighbours).

**Numbers, none fitted on train frames:** sigma = 2.0 gray levels (the judge's noise; `noise.py` measured 1.2 to 1.6
on flat daylight pixels, 2.8 to 3.0 under the lamp). The gap is 2 noise units (two sigma).

| arm | seeds | kept when joined to a seed |
|---|---|---|
| `hystA` | today's mask (`z >= 0`) | up to 2 noise units outside (`z >= -2`). Never removes a pixel today paints |
| `hystB` | 1 unit inside (`z >= 1`) | up to 1 unit outside (`z >= -1`). The gap is centred on today's limit |

On N10S1 both of its per-pixel masks (today's windows and the wide windows) get the same rule; the patch rule on top
is unchanged.

**Hypothesis.** Where barrel pixels straddle a limit, today's mask is speckle that changes from run to run; with a
second, looser limit a weak pixel is decided by what it hangs on, so the patch stays whole while its seeds stay.
**Doubt, stated before the run:** a hard limit remains at `lo`; pixels there flip as before. The gain exists only where
fewer barrel pixels sit near `lo` than near today's limit. `hystA` paints more (the table next to a barrel, where it
is within 2 noise units): stray boxes or merged blobs are possible. `hystB` drops lone weak pixels: far barrels may
lose paint. If the two arms differ, picking one is a choice made on the train frames, and it will be said.

## Fix (c): what the measurements of part 2 point to

Added below, before its first judged run.
