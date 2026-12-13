# experiments/versions/

Every judged detector version, runnable by name. EXPERIMENT ONLY: nothing that runs by default imports this folder.

| file | what it is |
|---|---|
| `specs/<name>.json` | one version: a note in plain words, the experiment it comes from, its spec (an arm of `2026-12-04_color/arms.py`) |
| `versions.py` | `make(name)` gives `detect(frame) -> boxes`; `python versions.py` lists the names |
| `check.py` | one command that judges a version: the pass rule, six noise seeds, the gate, flicker on still frames |
| `gallery.py` | a page to look at every train frame, with a tab per version (below) |

## The gallery

```zsh
cd barrels
PYTHONPATH=$PWD/src python experiments/versions/gallery.py            # every version that is not a live variant
PYTHONPATH=$PWD/src python experiments/versions/gallery.py --versions today,R1 --jobs 4 --open
```

It writes `results/versions/gallery/index.html` and prints that path at the end. Open the file in a browser. The folder
holds the page, JPEG pictures in subfolders and `summary.md` (the counts per version, small enough to commit). The
page loads nothing from the web.

Options: `--versions a,b,c` (default: every spec without `hints` or `track`), `--live` (also the live variants; on a
still photo they equal their still version), `--out DIR`, `--jobs N` (default 4), `--fresh` (render every picture
again), `--no-spot`, `--limit N` (a smoke test on about N frames), `--open`.

**Second runs are quick.** A version's pictures are kept in `v/<name>-<hash of its spec>/`. A second run renders only
versions that are new or whose spec changed, and frames whose label changed. For a cached version six frames are run
again; if their boxes are not the cached ones (the code under the spec changed), the whole version is rendered again.
Rendering one version takes about a minute with four jobs.

### What the page shows

Tabs: one per version, `today` first. The sections: Dave's two frames (diagnosis only, no truth boxes; skipped when the
files are not in `~/Downloads`), normal light, harsh light, brightness 1 (collapsed, out of scope for now). Train
frames only: `judge.load_frame` refuses a test frame. Each row has three pictures.

1. **The version's boxes.** The boxes are those of `versions.make(name)(frame)`.

   | mark | meaning |
   |---|---|
   | thick orange or blue box | the detector's box, in the barrel's color |
   | thin green box | a true barrel (the hand label) |
   | red dashes, "missed" | a true barrel with no box on it |
   | red cross, "on no barrel" / "wrong color" / "second box" | a box that is not the one box on its barrel |
   | "loose" | a box on its barrel that fails the strict rule (overlap 0.5, bottom edge within a tenth) |

   Caption: "found a of n, b wrong". The counting is `counting.classify_frame`.

2. **The step view.** The photo dark and gray; every pixel of the final class mask in the color of the step that
   painted it first. Warm colors are the orange class, cool colors the blue class. The version's boxes are thin light
   outlines. The caption gives the pixels per step.

   | step | orange class | blue class |
   |---|---|---|
   | the fixed colors, on the original picture | orange | blue |
   | the fixed colors, on the corrected picture (image correction) | yellow | cyan |
   | the wider color windows, in barrel-sized patches | brown | teal |
   | stage 11, the stripe by contrast | red | violet |
   | the frame-edge rule | pink | green |
   | stage 11b, the stripe by structure (no registered version has it) | lime | slate |
   | stage 12, colors from this frame | cream | pale blue |
   | painted by an earlier step, not in the final mask | gray | gray |

   A tab's legend lists only the steps its version has. In a version with image correction, "the fixed colors, on the
   original picture" are the pixels the fixed colors paint on both pictures; gray are the pixels they paint on the
   original and no longer paint on the corrected one.

3. **The vendor detector's boxes** on the same photo, with the same marks, where `data/vendor/<stem>_vendor.json`
   exists (124 of the 261 train frames); otherwise the cell says there is no file.

**Comparing.** "Compare with" adds the other version's boxes as a fourth picture and marks every row where the two
versions' boxes differ. The mark says how: the counts differ (green: more found or fewer wrong; red: the opposite), or
the counts are the same and a box edge moved by so many pixels. Three checkboxes: only frames that are not perfect,
only frames where the two differ, only frames where their counts differ. The table at the top and the line beside each section give found per
frame, wrong boxes and perfect frames for the tab (and for the compared version). A click enlarges a picture; the
arrow keys then move between the pictures of a row and between rows; keys 1 to 9 change the tab. The address keeps the
choice, e.g. `index.html#v=R1&c=today&chg`.

### The trace (how the step view gets its masks)

`stack.run(..., trace={})` fills `trace["masks"]` with `(step name, class mask)` after each step, in the order the
steps ran. `arms.make(spec)` and `versions.make(name)` pass it on: `detect(frame, trace=t)`. With `trace=None` (the
default) nothing changes. A traced run of a version without a `stack` (`today`) goes through `stack.run` with no
correction, no edge rule and no stage 12; its boxes are `pipeline.detect_frame`'s.

The gallery never draws the traced run's boxes. It runs the version twice, untraced for the boxes and traced for the
masks, and writes on the row when the two runs' boxes differ. A version whose spec has a key the trace does not know
still gets its boxes; the tab then says which key, and the step view shows whatever masks the trace returned (or only
the color step's mask, as "no step view for this version"). A new step can join the step view by appending
`(name, mask)` to `trace["masks"]`; give it a name and two colors in `STEPS` of `gallery.py`.

**The pieces of the logic block of 2026-12-12 (added 2026-12-13).** Four of them keep nothing of their own paint, so
the gallery reads them through taps (`_tap` in `gallery.py`): for one traced run a tap stands in front of the real
function, calls it, keeps what it painted and is taken off again. No box changes; the row would say so if one did.

| spec key | what the step view shows |
|---|---|
| `det.x_overlap` (L-a, the already-there rule) | a white outline just outside a box the rule let in on an earlier box of the other color |
| `contrast.x_oneside_cut` (L-c, the one-sided stripe) | its paint (dark red; dark violet for the blue class), after stage 11's; an outline on a box on its stripe |
| `s12_solid` (L-b, stage 12 fits one barrel) | the paint the rule took away from stage 12, dim (dim brown; dim teal): it is in no mask |
| `contrast.x_asym` (L-f, the asymmetric pass) | its paint (olive; dark cyan), on top of the last step's mask; an outline on a box it added |
| `det.x_low_seam` (L-d2), `body.x_table` (L-g) | nothing: they move or refuse boxes and paint nothing |

Under the step view of such a version there is one more line: per piece, the boxes it added, changed or removed,
counted against the same version run without that piece on the same photo (`PIECES`, `pieces_of`, `box_diff`). One
worker renders every version of a photo, so a run two versions share (C1s is C1s_ov without its piece) is made once.

`summary.md` ends with two more tables: per version, on how many train photos the boxes drawn differ from the clean
boxes its experiment stored (`STORED`; expected 0) and how many rows have a note on the step view; and what each
piece did over the train photos.
