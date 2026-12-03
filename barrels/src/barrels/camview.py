"""Our barrel boxes in Dave's camera viewer (viewer/cam_viewer.py), switched by its 'b' key (2026-11-29).

The viewer makes one ``BarrelOverlay`` when 'b' is pressed and drops it on the next press. While it lives, a
background thread runs the detector (``worldmap_bridge.BarrelDetectorHook.default()``: ``pipeline.detect_frame``, as
everywhere else) on each new camera frame, and ``draw`` puts the last boxes on the viewer's annotated picture
(yellow = orange barrel, green = blue, 2 px: the viewer shows its annotated picture at 65 % opacity). Since 2026-12-02
the boxes shown are steadied by ``tracker.Tracker`` (as in ``live/BarrelTracker.fsm``): a barrel shows after 3 of the
last 4 detector runs agree, stays through one missed run, and its box is the per-edge median of the last 3, so a box
that flickers on and off frame to frame (Tanush, live, 2026-12-02) does not blink. Display only: the detector's own
per-frame answer is unchanged and is in ``raw``. Drawing is cheap, so the viewer keeps its speed; the boxes lag the picture by
one detector run (about 0.1 to 0.25 s on the laptop).

Only the robot's ``camera_image`` and ``frame_count`` are read; nothing here imports aim_fsm.
"""
from __future__ import annotations

import threading
import time

import numpy as np

from . import detector as det, tracker as trk, worldmap_bridge as wb

THICKNESS = 2   # px; the live windows and the photo path keep 1 px


class BarrelOverlay:
    def __init__(self, robot, hook: wb.BarrelDetectorHook | None = None):
        self.robot = robot
        self.hook = hook or wb.BarrelDetectorHook.default()
        self.barrels: list = []                   # the barrels shown: what the last runs agree on (replaced whole)
        self.raw: list = []                       # the last detector run's own answer
        self.tracker = trk.Tracker()              # TrackConfig(): 3 of the last 4 runs, overlap >= 0.3, forget after 4 misses
        self._running = False
        self._thread: threading.Thread | None = None
        self._last_frame = None
        self._last_count = None

    def start(self) -> None:
        self.tracker.reset()
        self._running = True
        self._thread = threading.Thread(target=self._loop, name="barrel overlay", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._running = False
        self.barrels = []
        self.raw = []

    def _loop(self) -> None:
        while self._running:
            image = getattr(self.robot, "camera_image", None)
            count = getattr(self.robot, "frame_count", None)
            if image is None or (count is not None and count == self._last_frame):
                time.sleep(0.03)
                continue
            self._last_frame = count
            try:
                barrels = self.hook.on_image(np.asarray(image), hints=tuple(b.bbox for b in self.barrels))
            except Exception as e:                # noqa: BLE001 — a bad frame must not end the thread
                print(f"barrel boxes: the detector failed on a frame: {e}")
                time.sleep(0.2)
                continue
            if not self._running:
                break
            self.raw = barrels
            self.barrels = barrels = self.tracker.update(barrels)
            if len(barrels) != self._last_count:
                names = ", ".join(b.color_name for b in barrels) or "none"
                print(f"barrel boxes: {len(barrels)} barrel{'s' if len(barrels) != 1 else ''} ({names})")
                self._last_count = len(barrels)

    def draw(self, image_rgb: np.ndarray) -> np.ndarray:
        """The viewer's annotated RGB frame with our last boxes drawn on it."""
        barrels = self.barrels
        if not barrels:
            return image_rgb
        return det.draw(image_rgb[..., ::-1], barrels, thickness=THICKNESS)[..., ::-1].copy()


def measure_rate(robot, seconds: float = 20.0, hook: wb.BarrelDetectorHook | None = None) -> dict:
    """Live frame rate on the robot stream with the detector on every frame it can take (Dave, 2026-11-30). At the
    simple_cli prompt: ``from barrels import camview; camview.measure_rate(robot)``. Blocks for ``seconds``.

    One thread watches ``robot.frame_count`` (every 2 ms) and notes when each new frame arrives; this thread runs the
    detector on the newest frame again and again (as the viewer's 'b' overlay does). Prints and returns: the stream's
    frames per second, the detector's answers per second, the share of frames it skipped, and the lag = the time from a
    frame's arrival until its boxes are ready (median, 90th percentile, worst). The camera-to-laptop delay before a
    frame arrives is not included (it cannot be seen from here)."""
    hook = hook or wb.BarrelDetectorHook.default()
    arrivals: dict = {}
    stop = threading.Event()

    def watch():
        last = None
        while not stop.is_set():
            c = getattr(robot, "frame_count", None)
            if c is not None and c != last:
                arrivals[c] = time.perf_counter()
                last = c
            time.sleep(0.002)
    w = threading.Thread(target=watch, daemon=True)
    w.start()
    t0 = time.perf_counter()
    lags, runs, done = [], [], None
    while time.perf_counter() - t0 < seconds:
        c, image = getattr(robot, "frame_count", None), getattr(robot, "camera_image", None)
        if image is None or c is None or c == done or c not in arrivals:
            time.sleep(0.002)
            continue
        t = time.perf_counter()
        hook.on_image(np.asarray(image))
        end = time.perf_counter()
        runs.append(end - t)
        lags.append(end - arrivals[c])
        done = c
    stop.set()
    w.join()
    span = time.perf_counter() - t0
    n_frames = len(arrivals)
    if not runs:
        print("measure_rate: no frames arrived")
        return {}
    q = lambda v, p: float(np.percentile(np.array(v) * 1000, p))
    out = {"seconds": span, "stream_fps": n_frames / span, "detector_fps": len(runs) / span,
           "skipped_share": 1 - len(runs) / max(1, n_frames), "run_ms_median": q(runs, 50), "run_ms_p90": q(runs, 90),
           "lag_ms_median": q(lags, 50), "lag_ms_p90": q(lags, 90), "lag_ms_worst": q(lags, 100)}
    print(f"stream {out['stream_fps']:.1f} frames/s | detector {out['detector_fps']:.1f} answers/s "
          f"(skips {100 * out['skipped_share']:.0f} % of frames) | detector run {out['run_ms_median']:.0f} ms median, "
          f"{out['run_ms_p90']:.0f} ms p90 | lag from arrival to boxes {out['lag_ms_median']:.0f} ms median, "
          f"{out['lag_ms_p90']:.0f} ms p90, {out['lag_ms_worst']:.0f} ms worst")
    return out
