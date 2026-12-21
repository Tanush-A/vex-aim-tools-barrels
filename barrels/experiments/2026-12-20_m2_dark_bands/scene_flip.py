#!/usr/bin/env python3
"""M2, measuring only: does the noise model's scene class of a frame ("bright" or "dim", ``camnoise.scene``) survive a
re-shot copy of the photo? Every fifth in-scope train frame, two copies under each noise model. Prints a count of
(class of the clean photo, noise model, class of the copy).

Why it was asked: on the clean train photos every dark candidate that is not a barrel sits in a "bright" frame and every
dark missed barrel in a "dim" one, so "use the new reading in dim scenes only" looked like a rule. It is not one: a
re-shot copy of a bright frame reads as dim (38 of 38 under the judge's noise, 30 of 38 under the camera-matched noise),
so the rule would switch itself off in every noise copy. Result of 2026-12-20, in PREREG.md.

    python scene_flip.py
"""
from collections import Counter

from barrels import camnoise as cm, conditions as cnd, counting as ct, flicker as fk, judge as jg

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")

if __name__ == "__main__":
    stems = [s for s in sorted(jg.train_frames()[cnd.ORDINARY]) if ct.condition_of(s) not in DIM1][::5]
    out = Counter()
    for s in stems:
        f = jg.load_frame(s)
        k0 = cm.scene(f.bgr)
        for noise in ("old", "cal"):
            for seed in (1, 2):
                out[(k0, noise, cm.scene(fk.reshot(f, seed, s, noise).bgr))] += 1
    for k, v in sorted(out.items()):
        print(k, v)
