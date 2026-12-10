"""R2: frame averaging as a wrapper around ANY detector version (EXPERIMENT ONLY).

A spec key ``"favg"`` reaches here through ``experiments/2026-12-04_color/arms.py`` (``make``):

    "favg": 4                                   four frames, guarded, the mean picture (the main arm)
    "favg": {"k": 4, "guard": false}            unguarded
    "favg": {"k": 4, "mode": "logratio"}        no pixel changed: the mean of stage 11's channel, to stage 11 only

``wrap(detect, avg)`` returns ``detect2(frame, hints=())`` with the same call as every version. It keeps the last k
frames it was given (``barrels.frameavg.FrameAverager``); a new ``make`` is a new, empty buffer, and
``detect2.reset()`` empties it (the live caller does that when the robot moves; the guard does it on a scene change).
"""
from __future__ import annotations

from barrels import contrast as cn, frameavg as fa, pipeline as pl


def config(avg) -> fa.AvgConfig:
    if isinstance(avg, int):
        return fa.AvgConfig(k=avg)
    return fa.AvgConfig(**avg)


def wrap(detect, avg):
    cfg = config(avg)
    A = fa.FrameAverager(cfg)

    if cfg.mode == "pixels":
        def detect2(frame, hints=()):
            return detect(pl.Frame.from_image(A.push(frame.bgr)), hints)
    elif cfg.mode == "logratio":
        def detect2(frame, hints=()):
            chan = A.push(frame.bgr)
            rgb = frame.rgb
            keep = cn.channel

            def channel(x, offset=8.0):            # stage 11 reads the mean channel when it reads this frame
                if x is rgb and offset == cfg.offset:
                    return chan
                return keep(x, offset)
            cn.channel = channel
            try:
                return detect(frame, hints)
            finally:
                cn.channel = keep
    else:
        raise ValueError(f"unknown avg mode {cfg.mode!r}")
    detect2.reset = A.reset
    detect2.averager = A
    return detect2
