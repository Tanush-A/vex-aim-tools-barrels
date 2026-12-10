"""Flicker on still frames: the measure, and the flicker clause of the never-regress check (2026-12-09).

Live, boxes come and go and jump on a scene that does not move. The detector is off while the robot moves (Dave,
2026-12-04), so flicker is judged on still frames only. The yardstick (first built as an experiment,
``experiments/2026-12-03_flicker/metric.py``):

    every train frame is played as 11 frames: the photo itself, then the same photo "re-shot" 10 times with
    camera-like noise (one gain from 0.97..1.03 for the frame, Gaussian noise of sigma 2 per channel; seeds 1..10).

Nothing in the scene changes between the 11 runs, so every difference between their boxes is flicker. The noise is
the one the noise floor of the margins uses (``experiments/2026-12-01_noise_contrast``). It changes the measurement,
never the detector: the detector still never changes a pixel.

**Raw** = the detector's own boxes in the 11 runs. Per true barrel (the labels):

- *steady*: found (the strict rule) in every run. *Flickering*: found in some runs and not in others. *Ever found*:
  in at least one. The measure is the **share** flickering / ever found, so a detector that finds more barrels is
  not punished for it; and **steady** itself may not drop, so a detector cannot pass by losing its shaky barrels.
- *edge move*: over the runs in which a box of its color is on the barrel, some edge of that box moves by more than
  10 % of the barrel's true height. A share of the barrels that have such a box in two runs or more.
- *stray boxes that come and go*: boxes on no barrel, followed over the runs (same color, one on the other = the
  same stray box); counted when the stray box is in some runs and not in all.

**Shown** = the same 11 runs fed in order to the live tracker (``tracker.Tracker``, shown after 3 of the last 4
frames); runs 1 to 3 warm it up, runs 4 to 11 are read. Per true barrel: its shown box *goes on or off*, of the barrels
ever shown; its shown box *jumps* (an edge moves over 10 % of the true height from one run to the next), of the
barrels shown in two runs in a row.

**The clause** (``compare``): six measures, each against the stored flicker baseline
(``results/baseline/flicker.json``, written by ``report.py --save-baseline``) with its own margin
(``results/baseline/flicker_margins.json``, measured by ``experiments/2026-12-09_flicker_gate/margins.py``: how far
today's own numbers move under changes that mean nothing). A measure is WORSE when it is worse than the baseline by
more than its margin; one WORSE measure fails the clause. The conditions named ``not_gated`` in the margins file (lamp
brightness 1, out of scope since 2026-12-09) are run and printed and do not decide.

In the order the data flows:

1. ``noisy``            a frame re-shot.
2. ``replay``           a detector on a list of frames, the tracker fed in order -> raw boxes and shown boxes per run.
3. ``frame_flicker``    one frame's runs against its labels -> one plain record (pure: lists of boxes in, numbers out).
4. ``measure``          steps 1 to 3 for every frame, in worker processes. ``ArmDetect``: a ``report.Arm`` as a detector
   a worker can build.
5. ``summarize``        records -> the numbers. ``gated``: the records that decide.
6. ``snapshot`` / ``save_baseline`` / ``load_baseline``, ``load_margins``: the stored run and the margins.
7. ``compare``          stored run against this run -> ``FlickerResult``; ``format_flicker`` prints it;
   ``FlickerResult.clause`` hands it to ``gate.format_gate``.

What it cannot see is written in ``docs/EVAL.md`` (the flicker clause): the noise is synthetic, the scene and the
camera are still, and a wrong box that never moves is not flicker.
"""
from __future__ import annotations

import dataclasses
import json
import time
import zlib
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import counting as ct
from . import tracker as trk
from .io import PKG_ROOT

BASELINE_DIR = PKG_ROOT / "results" / "baseline"
FLICKER_PATH = BASELINE_DIR / "flicker.json"                # the stored flicker run (written by --save-baseline, committed)
MARGINS_PATH = BASELINE_DIR / "flicker_margins.json"        # the measured margins (experiments/2026-12-09_flicker_gate/margins.py)
VERSION = 1
GAIN, SIGMA = 0.03, 2.0             # the photo re-shot: one gain from 1 +- GAIN for the frame, Gaussian noise of SIGMA per channel
SEEDS = tuple(range(1, 11))         # ten re-shots; with the photo itself: 11 runs
WARMUP = 3                          # the tracker shows a barrel after 3 frames: runs 1..3 warm it up, the shown measures read the rest
EDGE_MOVE = 0.10                    # a box edge "moves" / a shown box "jumps" when it moves more than this share of the true height
NOT_GATED = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")   # lamp brightness 1: out of scope for now (Tanush 2026-12-09)
FRAME_KEYS = ("stem", "runs", "clean", "found", "on", "edge", "shown", "changes", "jumps", "pairs", "strays", "shown_strays",
              "found_runs", "extra_runs")
EPS = 1e-9
SAME, BETTER, WITHIN, WORSE = "same", "better", "worse, within the margin", "WORSE"


# ---------------------------------------------------------------- 1. the photo re-shot

def noisy(frame, seed: int, stem: str):
    """The frame as a second shot of the same scene would give it: every pixel times one gain drawn from
    1 - GAIN .. 1 + GAIN for the whole frame, plus Gaussian noise of SIGMA per channel, rounded and clipped to 0..255.
    Seeded by the seed and the frame's name, so run k of a frame is the same picture for every detector. A new
    ``pipeline.Frame``; the frame handed in is not touched."""
    from . import pipeline as pl
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- 2. a detector on the runs, the tracker fed in order

def replay(detect, frames, track: trk.TrackConfig | None = None, hints: bool = False) -> tuple[list, list]:
    """(raw boxes per frame, shown boxes per frame). ``detect(frame) -> list[Barrel]`` is called on each frame in
    order and its boxes go to one ``tracker.Tracker`` (``track``: its numbers, the live default when None); what the
    tracker returns is what the live view would show on that frame. ``hints=True`` is for a live setup only: the
    detector is then called as ``detect(frame, hints=boxes)`` with the boxes shown on the frame before."""
    tr = trk.Tracker(track or trk.TrackConfig())
    shown: list = []
    raw_all, shown_all = [], []
    for f in frames:
        raw = list(detect(f, hints=tuple(b.bbox for b in shown)) if hints else detect(f))
        shown = tr.update(raw)
        raw_all.append(raw)
        shown_all.append(shown)
    return raw_all, shown_all


# ---------------------------------------------------------------- 3. one frame: its runs against its labels

def box_on(boxes: list, g) -> tuple | None:
    """The box among ``boxes`` that is on true barrel ``g``: the same color, and at least half of the smaller of the
    two boxes inside the other (``counting.ON_SHARE``); when several are, the one with the largest such share. None
    when there is none. The strict rule is not asked: a box that is on the barrel and fails it is still its box."""
    on = [b for b in boxes if b.color == g.color and ct.on_share(b.bbox, g.bbox) >= ct.ON_SHARE]
    return max(on, key=lambda b: ct.on_share(b.bbox, g.bbox)).bbox if on else None


def edge_step(a: tuple, b: tuple) -> int:
    """The largest move of any of the four edges between two boxes, in pixels."""
    return max(abs(a[k] - b[k]) for k in range(4))


def stray_runs(boxes_per_run: list[list]) -> list[int]:
    """Boxes on no barrel, followed over the runs. Two of them (of different runs or the same) are the same stray box
    when they have the same color and one is on the other (``counting.is_on``, against the first box seen of that
    stray). Returns, per distinct stray box, the number of runs it is in."""
    strays: list[tuple] = []                        # (the first box seen, the runs it is in)
    for r, boxes in enumerate(boxes_per_run):
        for b in boxes:
            for first, runs in strays:
                if first.color == b.color and ct.is_on(first, b):
                    runs.add(r)
                    break
            else:
                strays.append((b, {r}))
    return [len(runs) for _, runs in strays]


def frame_flicker(stem: str, raw: list[list], shown: list[list], gts: list, clean: bool = True) -> dict:
    """One frame: the boxes of its n runs (``raw[k]``: the detector's on run k; ``shown[k]``: the tracker's after
    run k) against its true barrels -> one record of plain numbers (what ``flicker.json`` stores, one per line).

    Per true barrel, in label order: ``found`` the runs with a strict hit; ``on`` the runs with a box of its color on
    it; ``edge`` the largest range of any edge of that box over those runs, as a share of the true height; and over the
    shown runs (after the first ``WARMUP``): ``shown`` the runs it is shown in, ``changes`` how often that goes on or
    off from one run to the next, ``pairs`` the times it is shown twice in a row, ``jumps`` in how many of those an edge
    moves more than ``EDGE_MOVE`` of the true height.
    Per frame: ``strays`` / ``shown_strays`` per distinct box on no barrel the runs it is in (``stray_runs``);
    ``found_runs`` / ``extra_runs`` per run the strict hits and the boxes not on their barrel (the gate's counts)."""
    n = len(raw)
    if len(shown) != n or n < WARMUP + 2:
        raise ValueError(f"{stem}: {n} runs of raw boxes and {len(shown)} of shown boxes; need the same number, at least {WARMUP + 2}")
    counts = [ct.classify_frame(stem, r, gts, clean) for r in raw]
    late = shown[WARMUP:]
    rec = {"stem": stem, "runs": n, "clean": bool(clean), "found": [], "on": [], "edge": [], "shown": [], "changes": [], "jumps": [], "pairs": []}
    for gi, g in enumerate(gts):
        height = g.bbox[3] - g.bbox[1]
        boxes = [b for b in (box_on(r, g) for r in raw) if b is not None]
        sb = [box_on(s, g) for s in late]
        both = [(a, b) for a, b in zip(sb, sb[1:]) if a is not None and b is not None]
        rec["found"].append(sum(1 for c in counts if c.gt[gi] == ct.FOUND))
        rec["on"].append(len(boxes))
        rec["edge"].append(round(float(np.ptp(np.array(boxes), axis=0).max()) / height, 4) if len(boxes) > 1 else 0.0)
        rec["shown"].append(sum(1 for b in sb if b is not None))
        rec["changes"].append(sum(1 for a, b in zip(sb, sb[1:]) if (a is None) != (b is None)))
        rec["pairs"].append(len(both))
        rec["jumps"].append(sum(1 for a, b in both if edge_step(a, b) > EDGE_MOVE * height))
    rec["strays"] = stray_runs([[b for b, s in zip(r, c.boxes) if s == ct.NOTHING] for r, c in zip(raw, counts)])
    rec["shown_strays"] = stray_runs([[b for b, s in zip(r, ct.classify_frame(stem, r, gts, clean).boxes) if s == ct.NOTHING] for r in late])
    rec["found_runs"] = [c.n_gt(ct.FOUND) for c in counts]
    rec["extra_runs"] = [c.extra for c in counts]
    return rec


# ---------------------------------------------------------------- 4. every frame, in worker processes

@dataclass(frozen=True)
class ArmDetect:
    """A ``report.Arm`` as a detector a worker process can build. Called with nothing, it loads the arm's color model
    and returns ``detect(frame) -> boxes``: ``pipeline.detect_frame`` with the arm's model, ``DetConfig`` and contrast
    switch. The model file as it is on every frame, home included (what the robot runs): the leave-one-scene-out re-fit
    of the home counts is about a color model meeting frames it was not fit on, not about flicker."""
    arm: object

    def __call__(self):
        from . import geometry as geo, pipeline as pl, worldmap_bridge as wb
        cam = geo.AIM_4A8B6118_BOXFIT
        model = wb.BarrelDetectorHook.load(self.arm.model_path, cam=cam).model
        dcfg, contrast = self.arm.det_config(), self.arm.contrast

        def detect(frame) -> list:
            return pl.detect_frame(frame, model, cam, dcfg, contrast=contrast)
        return detect


def detect_frame_replaced() -> bool:
    """``pipeline.detect_frame`` was swapped for another function in this process (an experiment trying a detector that
    is not an arm: ``experiments/versions/check.py``). Worker processes would not see the swap, so ``report.py --gate``
    then replays in this process."""
    from . import pipeline as pl
    return getattr(pl.detect_frame, "__module__", None) != pl.__name__


def gate_stems() -> list[str]:
    """The frames the flicker clause is run on: every train frame of an ordinary condition (``judge.train_frames``;
    Dave's frames and the test frames are not among them)."""
    from . import conditions as cnd, judge as jg
    return sorted(jg.train_frames()[cnd.ORDINARY])


def reshot(frame, seed: int, stem: str, noise: str = "old"):
    """``noisy`` (noise "old", the default) or another photo noise model of ``camnoise`` ("cal": the calibrated one of
    experiments/2026-12-09_noise_calib, an option only)."""
    if noise == "old":
        return noisy(frame, seed, stem)
    from . import camnoise
    return camnoise.noisy(frame, seed, stem, noise)


def noise_description(noise: str = "old") -> dict:
    """What a stored run records as its noise; the old model's is what it always was."""
    if noise == "old":
        return {"gain": GAIN, "sigma": SIGMA}
    from . import camnoise
    return camnoise.describe(noise)


def frame_record(detect, stem: str, seeds=SEEDS, track: trk.TrackConfig | None = None, hints: bool = False, labels_dir=None,
                 noise: str = "old") -> dict:
    """One TRAIN frame end to end: read it (``judge.load_frame`` refuses any other frame), play it as 1 + len(seeds)
    frames, measure (``frame_flicker``)."""
    from . import judge as jg
    frame = jg.load_frame(stem)
    gts, clean = ct.load_gts([stem], labels_dir)
    raw, shown = replay(detect, [frame] + [reshot(frame, s, stem, noise) for s in seeds], track, hints)
    return frame_flicker(stem, raw, shown, gts[stem], clean[stem])


_W: dict = {}       # a worker process's detector and settings (set once by _init)


def _init(make_detect, seeds, track, hints, labels_dir, noise="old") -> None:
    import cv2
    cv2.setNumThreads(1)            # one core per worker: the workers are the parallelism
    _W.update(detect=make_detect(), seeds=seeds, track=track, hints=hints, labels_dir=labels_dir, noise=noise)


def _one(stem: str) -> dict:
    return frame_record(_W["detect"], stem, _W["seeds"], _W["track"], _W["hints"], _W["labels_dir"], _W["noise"])


def measure(make_detect, stems, seeds=SEEDS, jobs: int = 4, track: trk.TrackConfig | None = None, hints: bool = False,
            labels_dir=None, noise: str = "old") -> dict[str, dict]:
    """stem -> its record (``frame_flicker``), for every frame of ``stems``. Train frames only: anything else is
    refused before an image is opened.

    ``make_detect``: called with nothing, once per process, it returns ``detect(frame) -> list[Barrel]`` (``ArmDetect``
    for an arm; ``functools.partial(make, name)`` for an experiment's detector). With ``jobs`` > 1 it is sent to
    worker processes, so it must be something pickle can send (a module-level function, a partial of one, a
    dataclass); the workers import the code afresh and do not see anything swapped in this process. ``jobs`` <= 1
    runs here, in this process. ``track``, ``hints``: see ``replay``. ``noise``: "old" (the default, ``noisy``) or
    "cal" (``camnoise``, an option for experiments/2026-12-09_noise_calib)."""
    from multiprocessing import Pool
    from . import judge as jg
    stems, seeds = list(stems), tuple(seeds)
    jg.require_train(stems)
    if jobs <= 1 or len(stems) < 2:
        detect = make_detect()
        return {s: frame_record(detect, s, seeds, track, hints, labels_dir, noise) for s in stems}
    out: dict[str, dict] = {}
    with Pool(jobs, initializer=_init, initargs=(make_detect, seeds, track, hints, labels_dir, noise)) as pool:
        for rec in pool.imap_unordered(_one, stems, chunksize=2):
            out[rec["stem"]] = rec
    return {s: out[s] for s in stems}


# ---------------------------------------------------------------- 5. records -> the numbers

@dataclass(frozen=True)
class Measure:
    """One gated number. A share names the two counts it is made of (``num`` of ``den``)."""
    key: str
    kind: str                       # "raw" | "shown"
    name: str
    short: str
    higher_is_better: bool = False
    num: str = ""
    den: str = ""

    @property
    def is_share(self) -> bool:
        return bool(self.den)


MEASURES = (
    Measure("steady", "raw", "barrels found in every run (steady)", "steady barrels", higher_is_better=True),
    Measure("share", "raw", "barrels that flicker (found in some runs, not all), of those ever found", "flickering share", num="flickering", den="ever_found"),
    Measure("edge_share", "raw", "barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs", "edge moves", num="edge_moves", den="boxes_compared"),
    Measure("strays_blinking", "raw", "boxes on no barrel that come and go", "stray boxes that come and go"),
    Measure("shown_onoff_share", "shown", "barrels whose shown box goes on or off, of those ever shown", "shown on/off", num="shown_unsteady", den="shown_barrels"),
    Measure("shown_jump_share", "shown", "barrels whose shown box jumps over 10 %, of those shown twice in a row", "shown jumps", num="shown_jumpy", den="shown_twice"),
)


def _share(a: int, b: int) -> float:
    return a / b if b else 0.0


def summarize(records) -> dict:
    """The numbers of a set of frame records. The six gated ones are ``MEASURES``; the rest is printed for
    information (and is what ``experiments/versions/check.py`` tabulates)."""
    records = list(records)
    runs = {r["runs"] for r in records}
    if len(runs) > 1:
        raise ValueError(f"records with different numbers of runs cannot be pooled: {sorted(runs)}")
    n = runs.pop() if runs else 1 + len(SEEDS)
    late = n - WARMUP

    def col(key: str) -> list:
        return [x for r in records for x in r[key]]
    found, on, edge, shown, pairs, jumps, changes = (col(k) for k in ("found", "on", "edge", "shown", "pairs", "jumps", "changes"))
    strays, shown_strays = col("strays"), col("shown_strays")
    ever, steady = sum(1 for x in found if x > 0), sum(1 for x in found if x == n)
    compared = sum(1 for x in on if x >= 2)
    moves = sum(1 for x, e in zip(on, edge) if x >= 2 and e > EDGE_MOVE)
    ever_shown = sum(1 for x in shown if x > 0)
    unsteady = sum(1 for x in shown if 0 < x < late)
    twice, jumpy = sum(1 for p in pairs if p > 0), sum(1 for j in jumps if j > 0)
    found_runs = np.array([r["found_runs"] for r in records]).sum(0) if records else np.zeros(n)
    extra_runs = np.array([r["extra_runs"] for r in records]).sum(0) if records else np.zeros(n)
    return {"frames": len(records), "runs": n, "barrels": len(found),
            "ever_found": ever, "steady": steady, "flickering": ever - steady, "share": _share(ever - steady, ever),
            "box_comes_and_goes": sum(1 for x in on if 0 < x < n),          # a box on the barrel in some runs, none in others
            "flips": sum(min(x, n - x) for x in found),                     # per barrel the smaller of found and not found
            "boxes_compared": compared, "edge_moves": moves, "edge_share": _share(moves, compared),
            "strays": len(strays), "strays_blinking": sum(1 for x in strays if x < n),
            "shown_barrels": ever_shown, "shown_unsteady": unsteady, "shown_onoff_share": _share(unsteady, ever_shown), "shown_changes": sum(changes),
            "shown_twice": twice, "shown_jumpy": jumpy, "shown_jump_share": _share(jumpy, twice), "shown_jumps": sum(jumps),
            "shown_strays": len(shown_strays), "shown_strays_blinking": sum(1 for x in shown_strays if x < late),
            "found_mean": float(found_runs.mean()), "found_min": int(found_runs.min()), "extra_mean": float(extra_runs.mean()),
            "clean_empty": int(sum(sum(r["extra_runs"]) for r in records if not r["found"] and r["clean"]))}


def is_gated(stem: str, not_gated=NOT_GATED) -> bool:
    return ct.condition_of(stem) not in not_gated


def gated(records, not_gated=NOT_GATED) -> list[dict]:
    """The records that decide: every frame whose condition (``{light}_{surface}``) is not on the ``not_gated`` list."""
    return [r for r in records if is_gated(r["stem"], not_gated)]


def floor(m: Measure, base: dict) -> float:
    """No margin is below one barrel: 1 for a count, one barrel's share of the baseline's denominator for a share."""
    return 1.0 / max(1, base[m.den]) if m.is_share else 1.0


# ---------------------------------------------------------------- 6. the stored run and the margins

def snapshot(records: dict[str, dict] | list[dict], made: str = "", git: str = "", arm: str = "", seeds=SEEDS,
             track: trk.TrackConfig | None = None, hints: bool = False, seconds: float | None = None, noise: str = "old") -> dict:
    """A measured run as plain data: how it was made (the runs, the noise, the tracker) and one record per frame."""
    frames = list(records.values()) if isinstance(records, dict) else list(records)
    return {"version": VERSION, "made": made, "git": git, "arm": arm, "runs": 1 + len(seeds), "seeds": list(seeds),
            "noise": noise_description(noise), "edge_move": EDGE_MOVE, "warmup": WARMUP,
            "tracker": dataclasses.asdict(track or trk.TrackConfig()), "hints": bool(hints),
            "seconds": None if seconds is None else round(float(seconds), 1),
            "frames": sorted(frames, key=lambda r: r["stem"])}


def validate(snap: dict) -> None:
    if not isinstance(snap, dict) or snap.get("version") != VERSION:
        raise ValueError(f"flicker baseline version must be {VERSION}, got {snap.get('version') if isinstance(snap, dict) else snap!r}")
    if not isinstance(snap.get("frames"), list):
        raise ValueError("flicker baseline needs a 'frames' list")
    for r in snap["frames"]:
        missing = [k for k in FRAME_KEYS if k not in r]
        if missing:
            raise ValueError(f"flicker baseline frame {r.get('stem', r)!r} lacks {missing}")
        if r["runs"] != snap.get("runs"):
            raise ValueError(f"flicker baseline frame {r['stem']}: {r['runs']} runs, the file says {snap.get('runs')}")
        if len({len(r[k]) for k in ("found", "on", "edge", "shown", "changes", "jumps", "pairs")}) != 1:
            raise ValueError(f"flicker baseline frame {r['stem']}: its per-barrel lists differ in length")


def save_baseline(snap: dict, path: Path | str = FLICKER_PATH) -> Path:
    """Write the snapshot, one frame per line so a change shows up as a one-line diff in git."""
    validate(snap)
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    head = {k: v for k, v in snap.items() if k != "frames"}
    path.write_text(json.dumps(head, indent=1)[:-2] + ',\n "frames": [\n' + ",\n".join("  " + json.dumps(r) for r in snap["frames"]) + "\n ]\n}\n")
    return path


def load_baseline(path: Path | str = FLICKER_PATH) -> dict:
    snap = json.loads(Path(path).read_text())
    validate(snap)
    return snap


@dataclass(frozen=True)
class Margins:
    """How far each measure may be worse than the baseline before the clause fails (``values``: measure key ->
    margin, in the measure's own unit: barrels, boxes, or a share as a fraction), and the conditions that do not
    decide. A measure without a stored margin gets the floor (one barrel)."""
    values: dict = field(default_factory=dict)
    not_gated: tuple = NOT_GATED
    source: str = "no flicker margins file: one barrel for every measure"

    def of(self, m: Measure, base: dict) -> float:
        return max(float(self.values.get(m.key, 0.0)), floor(m, base))


def load_margins(path: Path | str = MARGINS_PATH) -> Margins:
    """The margins from ``flicker_margins.json``. A missing file gives the floor for every measure, and says so."""
    path = Path(path)
    if not path.exists():
        return Margins()
    d = json.loads(path.read_text())
    m = d.get("margins")
    if d.get("version") != 1 or not isinstance(m, dict):
        raise ValueError(f"{path}: expected version 1 with a 'margins' block")
    unknown = sorted(set(m) - {x.key for x in MEASURES})
    if unknown:
        raise ValueError(f"{path}: margins for measures that do not exist: {unknown}")
    return Margins({k: float(v) for k, v in m.items()}, tuple(d.get("not_gated", NOT_GATED)), f"{path.name}, made {d.get('made', '?')} at git {d.get('git', '?')}")


# ---------------------------------------------------------------- 7. baseline against this run

@dataclass
class Row:
    """One measure in the baseline and in this run."""
    measure: Measure
    base: float
    now: float
    margin: float
    status: str                     # same | better | worse, within the margin | WORSE
    base_counts: tuple = ()         # a share: (num, den)
    now_counts: tuple = ()

    def describe(self) -> str:
        m = self.measure
        if m.is_share:
            d = 100 * (self.now - self.base)
            text = (f"{100 * self.base:.1f} % -> {100 * self.now:.1f} %" + (f" ({d:+.1f})" if abs(d) >= 0.05 else "")
                    + f"  [{self.base_counts[0]} of {self.base_counts[1]} -> {self.now_counts[0]} of {self.now_counts[1]}]; margin {100 * self.margin:.2f} points")
        else:
            d = self.now - self.base
            text = f"{self.base:.0f} -> {self.now:.0f}" + (f" ({d:+.0f})" if abs(d) > EPS else "") + f"; margin {self.margin:g}"
        return f"{text}: {self.status}"


def _status(m: Measure, base: float, now: float, margin: float) -> str:
    worse_by = (base - now) if m.higher_is_better else (now - base)
    if worse_by > margin + EPS:
        return WORSE
    return WITHIN if worse_by > EPS else BETTER if worse_by < -EPS else SAME


@dataclass
class FlickerResult:
    rows: list[Row]                         # the six measures on the gated frames: these decide
    why: str                                # not empty: the two runs cannot be compared (and the clause fails)
    gated: tuple[dict, dict]                # the numbers on the gated frames: (baseline, this run)
    everything: tuple[dict, dict]           # ... on every frame, the not-gated conditions included: shown only
    places: dict                            # place -> (baseline, this run), gated frames: shown only
    lost_steady: list[str]                  # every barrel found in every run in the baseline and not in this run
    gained_steady: int                      # how many the other way
    margins: Margins
    baseline: dict                          # the stored snapshot's header
    current: dict
    notes: list[str] = field(default_factory=list)

    @property
    def worse(self) -> list[Row]:
        return [r for r in self.rows if r.status == WORSE]

    @property
    def passed(self) -> bool:
        return not self.why and not self.worse

    @property
    def lower(self) -> list[str]:
        """Every measure that is worse than the baseline at all, inside its margin or not: ``--save-baseline`` refuses
        to store such a run without ``--force``, so the reference cannot slide one margin at a time."""
        return ["flicker cannot be compared"] if self.why else [f"flicker: {r.measure.short}" for r in self.rows if r.status in (WITHIN, WORSE)]

    @property
    def reason(self) -> str:
        """Why the clause fails, in a few words ('' when it passes)."""
        if self.why:
            return f"flicker on still frames cannot be compared with the baseline ({self.why})"
        if self.worse:
            return f"flicker on still frames worse by more than its margin ({', '.join(r.measure.short for r in self.worse)})"
        return ""

    def clause(self):
        """This result as the gate's flicker clause (``gate.format_gate(..., flicker=...)``)."""
        from . import gate as gt
        return gt.FlickerClause(format_flicker(self), self.passed, self.reason, [r.measure.short for r in self.rows if r.status == WITHIN])


def skipped(why: str = "--no-flicker"):
    """The clause of a run that did not measure flicker: printed as NOT CHECKED, and the result line says so."""
    from . import gate as gt
    return gt.FlickerClause(f"FLICKER ON STILL FRAMES: NOT CHECKED ({why}). A quick run: it does not show that this detector passes the flicker clause.",
                            None, why)


def compare(baseline: dict, current: dict, margins: Margins | None = None) -> FlickerResult:
    """The stored flicker run against this run. Each of the six ``MEASURES`` is computed on the gated frames of both
    and judged against its margin. The two runs must be the same measurement (runs, seeds, noise, frames, the number of
    true barrels per frame); otherwise they cannot be compared and the clause fails until a new baseline is saved. A
    different tracker or hints (a live setup against the stored still run) is allowed and noted."""
    validate(baseline); validate(current)
    margins = margins or Margins()
    head = lambda s: {k: v for k, v in s.items() if k != "frames"}  # noqa: E731
    bf, cf = {r["stem"]: r for r in baseline["frames"]}, {r["stem"]: r for r in current["frames"]}
    why = ""
    for k in ("runs", "seeds", "noise", "edge_move", "warmup"):
        if baseline.get(k) != current.get(k):
            why = f"{k}: {baseline.get(k)} -> {current.get(k)}"
            break
    if not why and set(bf) != set(cf):
        why = f"{len(bf)} frames -> {len(cf)} frames"
    if not why:
        diff = [s for s in cf if len(bf[s]["found"]) != len(cf[s]["found"])]
        if diff:
            why = f"the labels of {len(diff)} frame(s) changed, {diff[0]} first"
    notes = []
    for k in ("tracker", "hints"):
        if baseline.get(k) != current.get(k):
            notes.append(f"this run's {k} ({current.get(k)}) is not the baseline's ({baseline.get(k)}): a live setup against the stored still run.")
    gb, gc = summarize(gated(bf.values(), margins.not_gated)), summarize(gated(cf.values(), margins.not_gated))
    rows = []
    for m in MEASURES:
        mg = margins.of(m, gb)
        rows.append(Row(m, gb[m.key], gc[m.key], mg, _status(m, gb[m.key], gc[m.key], mg),
                        (gb[m.num], gb[m.den]) if m.is_share else (), (gc[m.num], gc[m.den]) if m.is_share else ()))
    places: dict = {}
    lost, gained = [], 0
    if not why:
        by_place: dict[str, list[str]] = {}
        for s in sorted(cf):
            if is_gated(s, margins.not_gated):
                by_place.setdefault(ct.place_of(s), []).append(s)
        places = {p: (summarize(bf[s] for s in ss), summarize(cf[s] for s in ss)) for p, ss in by_place.items()}
        n = current["runs"]
        for s in sorted(cf):
            if not is_gated(s, margins.not_gated):
                continue
            for i, (x, y) in enumerate(zip(bf[s]["found"], cf[s]["found"])):
                if x == n and y < n:
                    lost.append(f"{s} #{i + 1}: found in {x} -> {y} of {n} runs")
                elif x < n and y == n:
                    gained += 1
    return FlickerResult(rows, why, (gb, gc), (summarize(bf.values()), summarize(cf.values())), places, lost, gained, margins,
                         head(baseline), head(current), notes)


def format_flicker(res: FlickerResult, title: str = "FLICKER ON STILL FRAMES, baseline -> this run") -> str:
    b, c = res.gated
    ab, ac = res.everything
    cur, base = res.current, res.baseline
    took = f"; {cur['seconds']:.0f} s" if cur.get("seconds") else ""
    left = ", ".join(res.margins.not_gated) or "none"
    seeds = f" (seeds {min(cur['seeds'])}..{max(cur['seeds'])})" if cur.get("seeds") else ""
    out = [title,
           f"this run : {cur.get('arm', '?')}; git {cur.get('git', '?')}; {ac['frames']} frames x {cur.get('runs', '?')} runs{took}",
           f"baseline : saved {base.get('made', '?')} from git {base.get('git', '?')} ({base.get('arm', '?')})",
           f"Each train frame is played as {cur.get('runs', '?')} frames: the photo, then the photo re-shot with camera-like noise{seeds}. The scene",
           "never changes, so every difference between the runs is flicker. raw = the detector's own boxes in all runs; shown = what the live",
           f"tracker (3 of the last 4 frames) shows from run {WARMUP + 1} on. A measure fails when it is worse than the baseline by more than its margin.",
           f"Margins: {res.margins.source}. Decides on {c['frames']} frames; not gated: {left} ({ac['frames'] - c['frames']} frames, counted only in the",
           "\"every train frame\" line below).", ""]
    if res.why:
        out += [f"  CANNOT BE COMPARED: {res.why}. Save a new baseline (python barrels/tools/report.py --save-baseline) once this is intended.", ""]
    width = max(len(r.measure.name) for r in res.rows)
    for r in res.rows:
        out.append(f"  {r.measure.kind:5s} {r.measure.name:{width}s}  {r.describe()}")
    out += ["", "  for information (cannot fail), the same frames:",
            f"      found per run (per frame, strict): mean {b['found_mean']:.1f} -> {c['found_mean']:.1f}, worst run {b['found_min']} -> {c['found_min']};"
            f" boxes not on their barrel per run, mean {b['extra_mean']:.1f} -> {c['extra_mean']:.1f}",
            f"      of the flickering barrels, those whose box itself comes and goes (the others keep a box that passes the strict rule in some runs only):"
            f" {b['box_comes_and_goes']} -> {c['box_comes_and_goes']}",
            f"      shown: on/off changes {b['shown_changes']} -> {c['shown_changes']}, jumps {b['shown_jumps']} -> {c['shown_jumps']};"
            f" stray boxes ever shown {b['shown_strays']} -> {c['shown_strays']};"
            f" boxes on clean empty frames, all runs together {b['clean_empty']} -> {c['clean_empty']}",
            f"      every train frame, the not-gated conditions included: steady {ab['steady']} -> {ac['steady']}; flickering {ab['flickering']} of {ab['ever_found']}"
            f" -> {ac['flickering']} of {ac['ever_found']}; stray boxes that come and go {ab['strays_blinking']} -> {ac['strays_blinking']}"]
    if res.places:
        out.append("      by place, flickering of ever found: " + "; ".join(
            f"{p} {x['flickering']} of {x['ever_found']} -> {y['flickering']} of {y['ever_found']}" for p, (x, y) in res.places.items()))
    if not res.why:
        out.append(f"  barrels found in every run in the baseline and not in this run: {len(res.lost_steady)} (the other way: {res.gained_steady})")
        out.extend(f"      barrel  {x}" for x in res.lost_steady)
    out.extend(f"  Note: {n}" for n in res.notes)
    within = [r.measure.short for r in res.rows if r.status == WITHIN]
    if res.passed:
        out.append("  FLICKER: PASS. No measure is worse than the baseline by more than its margin."
                   + (f" Worse inside the margin: {', '.join(within)}." if within else ""))
    else:
        out.append(f"  FLICKER: FAIL. {res.reason[0].upper() + res.reason[1:]}.")
    return "\n".join(out)


def measure_snapshot(make_detect, arm: str = "", git: str = "", made: str = "", jobs: int = 4, seeds=SEEDS,
                     track: trk.TrackConfig | None = None, hints: bool = False, stems=None, noise: str = "old") -> dict:
    """``measure`` on the gate's frames (``gate_stems``), timed, as a ``snapshot``: what ``report.py --gate`` compares
    with the stored run and ``--save-baseline`` stores."""
    t0 = time.time()
    records = measure(make_detect, gate_stems() if stems is None else stems, seeds, jobs, track, hints,
                      **({} if noise == "old" else {"noise": noise}))      # the default call is exactly what it was
    return snapshot(records, made, git, arm, seeds, track, hints, seconds=time.time() - t0, noise=noise)
