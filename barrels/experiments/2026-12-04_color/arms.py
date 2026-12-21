"""The arms of the color + logic block (2026-12-04): today, the stack S3F, and changes to the color windows and to
detector logic, as ``detect(frame) -> list[Barrel]``. EXPERIMENT ONLY. An arm is a dict:

- ``stack``: None (today's ``pipeline.detect_frame`` path) or (corr_mode, edge, stage12) as experiments/2026-12-02_stack;
- ``det``: DetConfig fields changed (e.g. ``edge_mix``);
- ``color``: the color windows changed: ``o_hi`` (orange hue high end, today 13), ``o_lo`` (3), ``o_s`` (orange S floor,
  140), ``b_lo`` (blue hue low end, 103), ``b_hi`` (119), ``b_s`` (blue S floor, 113).
"""
from __future__ import annotations

import copy
import dataclasses

import cv2
import numpy as np
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-02_stack"))
import stack  # noqa: E402
sys.path.insert(0, str(HERE))
import colorx  # noqa: E402

from barrels import boxfit as bf, contrast as cn, detector as det, geometry as geo, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
S3 = ("K", True, True)
F = {"edge_mix": 0.25}

_DETECT_FRAME = pl.detect_frame   # taken at import: check.py's gate replaces pl.detect_frame by a version, which would call itself (2026-12-09)
ARMS: dict[str, dict] = {"base": {}, "S3F": {"stack": S3, "det": F}}
for h in (15, 16, 18, 20, 22):
    ARMS[f"O{h}"] = {"color": {"o_hi": h}}
for h in (100, 97, 95, 92):
    ARMS[f"B{h}"] = {"color": {"b_lo": h}}
for s in (100, 90, 70, 50):
    ARMS[f"BS{s}"] = {"color": {"b_s": s}}
for s in (120, 100):
    ARMS[f"OS{s}"] = {"color": {"o_s": s}}


WIN = {"O20": {"o_hi": 20}, "B95": {"b_lo": 95}, "BS60": {"b_s": 60}, "ALL": {"o_hi": 20, "b_lo": 95, "b_s": 60},
       "ALL2": {"o_hi": 22, "o_s": 120, "b_lo": 92, "b_s": 50}}
for w, win in WIN.items():
    ARMS[f"Z{w}"] = {"sized": {"win": win}}
    ARMS[f"S3F_Z{w}"] = {"stack": S3, "det": F, "sized": {"win": win}}
for md in ("weak", "nodown"):
    for w in ("ALL", "B95", "BS60", "O20"):
        ARMS[f"Z{w}_{md}"] = {"sized": {"win": WIN[w], "mode": md}}
        ARMS[f"S3F_Z{w}_{md}"] = {"stack": S3, "det": F, "sized": {"win": WIN[w], "mode": md}}
for L in (3, 6):
    for fl in (0.0, 0.4):
        for w in ("ALL", "O20", "B95", "BS60"):
            ARMS[f"Z{w}_L{L}f{int(fl*10)}"] = {"sized": {"win": WIN[w], "mode": "nodown", "link": L, "fill": fl}}
for L in (3, 6, 10):
    for fl in (0.3, 0.5):
        ARMS[f"ZALL_L{L}f{int(fl*10)}"] = {"sized": {"win": WIN["ALL"], "mode": "nodown", "link": L, "fill": fl}}
ARMS["ZALL_L10f4"] = {"sized": {"win": WIN["ALL"], "mode": "nodown", "link": 10, "fill": 0.4}}
for k in ("ALL_L3f0", "ALL_L3f4", "ALL_L6f4", "ALL_L6f3", "ALL_L6f5", "ALL_L10f4", "ALL_L10f3", "ALL_L3f5"):
    ARMS[f"S3F_Z{k}"] = {**ARMS[f"Z{k}"], "stack": S3, "det": F}
C1 = ARMS["ZALL_L6f4"]["sized"]
LOGIC = {"H": {"x_horizon_clip": True}, "C2": {"x_closeup_two": 0.5}, "J10": {"x_join_span": 1.0}, "J09": {"x_join_span": 0.9}}
for k, d in LOGIC.items():
    ARMS[k] = {"det": d}
    ARMS[f"S3FC_{k}"] = {"stack": S3, "det": {**F, **d}, "sized": C1}
ARMS["S3FC"] = {"stack": S3, "det": F, "sized": C1}
LOGIC["C2"] = {"x_closeup_two": 0.4}
CON = {"P": {"x_pass_mean": True}, "P3": {"x_pass_mean": True, "width_share": 0.3}, "K25": {"x_low_keep": 0.25},
       "K0": {"x_low_keep": 0.05}, "PK": {"x_pass_mean": True, "x_low_keep": 0.25}}
for k, c in CON.items():
    ARMS[k] = {"contrast": c}
    ARMS[f"S3FC_{k}"] = {"stack": S3, "det": F, "sized": C1, "contrast": c}
for k, gcfg in {"G": {}, "Gs": {"share": 0.65, "body_min": 0.7}, "Gl": {"share": 0.4}}.items():
    ARMS[f"S3FC_{k}"] = {"stack": S3, "det": F, "sized": C1, "gray": gcfg}
ARMS["NEW"] = {"stack": S3, "det": {**F, "x_horizon_clip": True, "x_closeup_two": 0.4}, "sized": C1, "yield": True}
for v in (0.2, 0.3, 0.4):
    ARMS[f"SF{int(v*10)}"] = {"det": {"x_stripe_fill": v}}
    ARMS[f"NEW_SF{int(v*10)}"] = {**ARMS["NEW"], "det": {**ARMS["NEW"]["det"], "x_stripe_fill": v}}
C10 = {"win": WIN["ALL"], "mode": "nodown", "link": 10, "fill": 0.4}
for nm, kw in {"": {}, "k24": {"k_w": 2.4}, "k24h12": {"k_w": 2.4, "k_h": 1.2}, "L15": {"link": 15}}.items():
    ARMS[f"S3F_C10{nm}"] = {"stack": S3, "det": F, "sized": {**C10, **kw}}
XL = {"x_horizon_clip": True, "x_closeup_two": 0.4}
ARMS["N10"] = {"stack": S3, "det": {**F, **XL}, "sized": C10, "yield": True}
ARMS["N10J"] = {**ARMS["N10"], "det": {**F, **XL, "x_join_cut": True}}
ARMS["N10P"] = {**ARMS["N10"], "contrast": {"x_pass_mean": True}}
ARMS["N10H"] = {**ARMS["N10"], "hints": True}
ARMS["N10JH"] = {**ARMS["N10J"], "hints": True}
ARMS["S3FH"] = {"stack": S3, "det": F, "hints": True}
ARMS["N10HT"] = {**ARMS["N10H"], "track": {"hold": 3}}
ARMS["N10HT2"] = {**ARMS["N10H"], "track": {"hold": 3, "ema": 0.5}}
ARMS["N10HT3"] = {**ARMS["N10H"], "track": {"hold": 3, "ema": 0.5, "match_on": 0.5}}
ARMS["N10HT4"] = {**ARMS["N10H"], "track": {"hold": 3, "match_on": 0.5}}
ARMS["N10H2"] = {**ARMS["N10"], "hints": 2}             # hints also in the color patches and stage 12
ARMS["N10H2T"] = {**ARMS["N10H2"], "track": {"hold": 3}}
ARMS["N10JHT"] = {**ARMS["N10JH"], "track": {"hold": 3}}
ARMS["JC"] = {"det": {"x_join_cut": True}}
for k, v in {"S1": 0.1, "S2": 0.2}.items():
    ARMS[k] = {"det": {"x_side_mix": v}}
    ARMS[f"F1b{k}"] = {"det": {**F, "x_side_mix": v}}
    ARMS[f"N10{k}"] = {**ARMS["N10"], "det": {**ARMS["N10"]["det"], "x_side_mix": v}}
    ARMS[f"N10{k}H"] = {**ARMS[f"N10{k}"], "hints": True}
    ARMS[f"N10{k}HT"] = {**ARMS[f"N10{k}"], "hints": True, "track": {"hold": 3}}
    ARMS[f"N10{k}H2"] = {**ARMS[f"N10{k}"], "hints": 2}                              # hints also in the color patches and stage 12
    ARMS[f"N10{k}H2T"] = {**ARMS[f"N10{k}"], "hints": 2, "track": {"hold": 3}}
for k, bl in {"M3": ("median", 3), "M5": ("median", 5), "G3": ("gauss", 3), "G5": ("gauss", 5)}.items():
    ARMS[f"base{k}"] = {"blur": bl}
    ARMS[f"N10{k}"] = {**ARMS["N10"], "blur": bl}
    ARMS[f"N10{k}H"] = {**ARMS["N10"], "blur": bl, "hints": True}
    ARMS[f"N10{k}HT"] = {**ARMS["N10"], "blur": bl, "hints": True, "track": {"hold": 3}}
for k, v in {"Y2": "occl", "Y3": "all", "Y4": "all2"}.items():
    ARMS[f"N10{k}"] = {**ARMS["N10"], "yield": v}
    ARMS[f"N10{k}H"] = {**ARMS["N10"], "yield": v, "hints": True}
    ARMS[f"N10{k}HT"] = {**ARMS["N10"], "yield": v, "hints": True, "track": {"hold": 3}}
ARMS["S3FC_Y"] = {"stack": S3, "det": F, "sized": C1, "yield": True}
ARMS["ZALLk2"] = {"sized": {"win": WIN["ALL"], "k_w": 2.2, "k_h": 1.6}}


def model_for(color: dict):
    m = pl.default_model()
    if not color:
        return m
    m = copy.deepcopy(m)
    ob, bb = m.boxes[ORANGE], m.boxes[BLUE]
    sh = pl.HUE_SHIFT[ORANGE]
    olo, ohi = list(ob.lo), list(ob.hi)
    blo, bhi = list(bb.lo), list(bb.hi)
    if "o_hi" in color: ohi[0] = color["o_hi"] + sh
    if "o_lo" in color: olo[0] = color["o_lo"] + sh
    if "o_s" in color: olo[1] = color["o_s"]
    if "b_lo" in color: blo[0] = color["b_lo"]
    if "b_hi" in color: bhi[0] = color["b_hi"]
    if "b_s" in color: blo[1] = color["b_s"]
    m.boxes = {ORANGE: dataclasses.replace(ob, lo=type(ob.lo)(olo) if not isinstance(ob.lo, list) else olo, hi=type(ob.hi)(ohi) if not isinstance(ob.hi, list) else ohi),
               BLUE: dataclasses.replace(bb, lo=type(bb.lo)(blo) if not isinstance(bb.lo, list) else blo, hi=type(bb.hi)(bhi) if not isinstance(bb.hi, list) else bhi)}
    return m


def _blur(frame, blur):
    """The picture the color step reads, smoothed (``blur`` = ("median" | "gauss", k) or None): camera noise flips the
    pixels that sit at a color threshold; a k x k smoothing takes most of it out. Nothing else reads this picture."""
    if not blur:
        return frame
    kind, k = blur
    img = np.ascontiguousarray(frame.bgr)
    return pl.Frame.from_image(cv2.medianBlur(img, k) if kind == "median" else cv2.GaussianBlur(img, (k, k), 0))


def _r5(spec: dict):
    """R5 (2026-12-09): a spec with ``"addonly"`` (the base pass's boxes kept, other passes only add) is built by
    experiments/2026-12-09_r5_addonly/addonly.py. None for every other spec (unless that file's disk memo is asked
    for with the environment variable R5_MEMO: long experiment runs only)."""
    import os
    if "addonly" not in spec and not os.environ.get("R5_MEMO"):
        return None
    if "r5_addonly" not in sys.modules:
        import importlib.util
        sp = importlib.util.spec_from_file_location("r5_addonly", HERE.parent / "2026-12-09_r5_addonly" / "addonly.py")
        sys.modules["r5_addonly"] = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(sys.modules["r5_addonly"])
    return sys.modules["r5_addonly"].hook(spec, make)


def _r2_maskx():
    if "r2_maskx" not in sys.modules:
        import importlib.util
        sp = importlib.util.spec_from_file_location("r2_maskx", HERE.parent / "2026-12-09_r2_mask" / "maskx.py")
        sys.modules["r2_maskx"] = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(sys.modules["r2_maskx"])
    return sys.modules["r2_maskx"]


def make(arm: str | dict):
    spec = ARMS[arm] if isinstance(arm, str) else arm
    if spec.get("favg"):                    # R2 (2026-12-09): frame averaging around any arm (key "favg"; "avg" is R2 mask's median wrapper in versions.py) (experiments/2026-12-09_r2_average)
        sys.path.insert(0, str(HERE.parent / "2026-12-09_r2_average"))
        import avgwrap  # noqa: E402
        return avgwrap.wrap(make({k: v for k, v in spec.items() if k != "favg"}), spec["favg"])
    r5 = _r5(spec)
    if r5 is not None:
        return r5
    dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    state = {}

    def detect(frame, hints=(), trace=None):     # trace: a dict that gets the mask after each step (stack.run); None changes nothing
        if "model" not in state:
            state["model"] = model_for(spec.get("color", {}))
        m = state["model"]
        hints = tuple(hints) if spec.get("hints") else ()      # the live hysteresis (F2) only in an arm that asks for it
        seg = None
        xm = spec.get("x_mask")                 # R2 (2026-12-09): a steadier color step (experiments/2026-12-09_r2_mask/maskx.py)
        segfn = (lambda fr, mdl: _r2_maskx().segment(fr, mdl, xm, state.setdefault("x_mem", {}))) if xm else None
        if spec.get("still_gentle"):           # M5a (2026-12-20): a gentler still camera (experiments/2026-12-20_m5a_still_camera/gentle.py)
            if "m5a_segfn" not in state:
                corrected = bool(spec.get("stack") and spec["stack"][0])
                state["m5a_segfn"] = _m5a().hook(spec, state, stack.corr.exposure_then_half_gray if corrected else None)
            segfn = state["m5a_segfn"]
        if "sized" in spec:
            if "wide" not in state:
                state["wide"] = model_for(spec["sized"]["win"])
            kw = {k: v for k, v in spec["sized"].items() if k not in ("win", "table")}
            seg = lambda fr: colorx.sized(_blur(fr, spec.get("blur")), m, state["wide"], CAM, hints=hints if spec.get("hints") == 2 else (), segment=segfn, **kw)
            if spec["sized"].get("table"):      # L-g (2026-12-12): the wide windows only when the table read from the bottom rows says the frame is safe
                px = segfn or (lambda f, mdl: pl.segment(f, mdl)[0])
                seg = _tablegate().gate(seg, lambda fr: px(_blur(fr, spec.get("blur")), m), lambda fr: px(_blur(fr, spec.get("blur")), state["wide"]),
                                        spec["sized"]["table"], CAM, dcfg)
        elif spec.get("blur"):
            seg = lambda fr: pl.segment(_blur(fr, spec["blur"]), m)[0]
        elif xm:
            seg = lambda fr: segfn(fr, m)
        if spec.get("table_far"):               # M1a (2026-12-20): a wider window only on pixels far from the table's own colors (barrels.tablefar)
            if "tf_wide" not in state:
                state["tf_wide"] = model_for(spec["table_far"]["win"])
            px_tf = segfn or (lambda f, mdl: pl.segment(f, mdl)[0])
            seg = _table_far(seg if seg is not None else (lambda fr: px_tf(fr, m)), lambda fr: px_tf(_blur(fr, spec.get("blur")), m),
                             lambda fr: px_tf(_blur(fr, spec.get("blur")), state["tf_wide"]), spec["table_far"], dcfg)
        if (spec.get("warm") or {}).get("where") == "color":   # M1b (2026-12-20): blue under lamp light, painted in the color step (read off the photo itself)
            from barrels import warmcolor
            seg = (lambda s0: lambda fr: warmcolor.paint(frame, s0(fr) if s0 is not None else pl.segment(fr, m)[0], warmcolor.from_spec(spec["warm"]), CAM, m))(seg)
        d = dcfg
        if spec.get("cutout"):                                 # R3 (2026-12-09): experiments/2026-12-09_r3_cutout/cutout.py
            seg, d = _cutout().prepare(frame, spec["cutout"], m, CAM, dcfg, ccfg, seg, corrected=bool(spec.get("stack") and spec["stack"][0]))
        if trace is not None and seg is not None:
            trace["seg_step"] = "sized" if "sized" in spec else "blur"
        s12_make = None
        if spec.get("s12_persist"):                 # 2026-12-10_c1s_strays: stage 12 through the still camera (persist.py)
            import functools
            p = spec["s12_persist"]
            s12_make = functools.partial(_persist().Persist12, mem=state.setdefault("s12_mem", {}), k=int(p["k"]), level=p["level"])
        if spec.get("s12_solid") is not None:       # 2026-12-12_lb_specks: stage 12 paints only solid clumps (solid.py); {} = measure only
            import functools
            assert not spec.get("s12_persist"), "s12_solid and s12_persist each put their own Stage12 in: they are not composed"
            s12_make = functools.partial(_solid().Solid12, rule=spec["s12_solid"])
        if spec.get("s12_noise") is not None:       # 2026-12-20_m3_stage12_noise: stage 12 in noise units (noise12.py); {} = measure only.
            import functools                        # One Stage12 does both: its own pixel rule first, then s12_solid's clump rule (if the spec has it)
            assert not spec.get("s12_persist"), "s12_noise and s12_persist each put their own Stage12 in: they are not composed"
            s12_make = functools.partial(_noise12().Noise12, rule=spec["s12_noise"], solid=spec.get("s12_solid"))
        if spec.get("stack") or trace is not None:   # traced, an arm without a stack runs stack.run with every piece off: pipeline.detect_frame's boxes
            return stack.run(frame, *(spec.get("stack") or (None, False, False)), model=m, cam=CAM, det_cfg=d, hints=hints, seg=seg, ccfg=ccfg,
                             yield_closeups=spec.get("yield", False), gray=spec.get("gray"), deep_hints=spec.get("hints") == 2, trace=trace,
                             s12_make=s12_make)
        return _DETECT_FRAME(frame, m, CAM, d, mask=seg(frame) if seg else None, contrast_cfg=ccfg, hints=hints)
    detect.state = state                        # what the arm remembers between frames (x_mem: the sticky color step, R2)
    w = detect
    if spec.get("shape"):           # EXPERIMENT shape checks (2026-12-09, experiments/2026-12-09_shape_checks): only removes boxes
        from barrels import shape_checks
        w = shape_checks.wrap(detect, spec, make, CAM)
    elif spec.get("body") is not None:
        w = _with_body(detect, spec, dcfg, ccfg)
    if spec.get("warm") and spec["warm"].get("where", "pass") == "pass":     # M1b (2026-12-20): LAST, after the version's whole answer; adds only
        w = _with_warm(w, spec, dcfg)
    if w is detect:
        return _with_photo(detect, dcfg)
    w.state = state
    return _with_photo(w, dcfg)


def _with_photo(fn, dcfg):
    """M4 (2026-12-20): a version whose ``det`` has ``x_side_photo`` hands the frame's photo to ``barrels.sidecut`` for
    the time the frame is read (every pass of stages 1-10 on it). Every other version: ``fn`` itself, untouched."""
    if dcfg.x_side_photo <= 0:
        return fn
    from barrels import sidecut

    def detect_photo(frame, hints=(), **kw):
        with sidecut.photo(frame.rgb):
            return fn(frame, hints, **kw)
    detect_photo.state = fn.state
    return detect_photo


def _with_warm(inner, spec, dcfg):
    """``warm`` with ``where = "pass"`` (2026-12-20_m1b_warm_color): the version's boxes, then ``warmcolor.add_pass``: blue
    paint read under lamp light goes into the version's own color mask, stages 1-10 run on it, and a box on no box of
    the version is added; nothing is moved or removed. ``warm`` is a dict of ``warmcolor.WarmConfig`` fields."""
    from barrels import warmcolor
    wcfg = warmcolor.from_spec(spec["warm"])
    base = {k: v for k, v in spec.items() if k != "warm"}

    def detect_warm(frame, hints=(), trace=None):
        boxes = inner(frame, hints) if trace is None else inner(frame, hints, trace=trace)
        if not (wcfg.light or wcfg.relative):
            return boxes
        info = {} if trace is not None else None
        out = warmcolor.add_pass(frame, color_mask(base, frame), boxes, wcfg, CAM, dcfg, model_for(spec.get("color", {})), info)
        if trace is not None:
            trace["warm"] = info
        return out
    return detect_warm


def _with_body(detect, spec, dcfg, ccfg):
    """``body`` (2026-12-09_r6_body, rule (a)): the version's boxes, then ``bodytable.propose`` adds a barrel whose body
    stands out from the table beside it and whose stripe passes a weaker floor; nothing is moved or removed. ``body``
    is a dict of ``bodytable.ProposeConfig`` fields ({} = its defaults). The paint goes into the version's own color mask."""
    from barrels import bodytable as bt
    pcfg = dataclasses.replace(bt.ProposeConfig(), **spec["body"])

    def detect_body(frame, hints=()):
        boxes = detect(frame, hints)
        return bt.propose(frame.rgb, color_mask(spec, frame), boxes, CAM, dcfg, pcfg, ccfg)
    return detect_body


def _table_far(base_seg, core_fn, wide_fn, rule: dict, dcfg):
    """M1a (2026-12-20, experiments/2026-12-20_m1a_table_far): the color step ``base_seg`` plus the pixels a wider window
    adds that are far from the table's own colors (``barrels.tablefar``), for a spec with ``"table_far"``:
    ``{"win": the wider window, "t": the distance in hue steps (0 = no table test), "patch": None or the numbers of
    colorx.sized}``. With ``patch`` the added pixels are kept only in barrel-sized patches (the patch rule of the
    2026-12-04 block, with ``base_seg``'s mask as its core). Adds only. ``seg.last``: what the last frame read."""
    from barrels import tablefar as tfar
    patch = rule.get("patch")

    def seg(fr):
        base = base_seg(fr)
        cand, seg.last = tfar.candidates(fr, base, core_fn, wide_fn, CAM, dcfg, float(rule.get("t", 0.0)))
        if cand is base or patch is None:
            return cand
        return colorx.sized(fr, False, True, CAM, segment=lambda f, wide: cand if wide else base, **patch)
    seg.last = {}
    return seg


def _noise12():
    """The module of experiment 2026-12-20_m3_stage12_noise (stage 12 in noise units), loaded only by a spec with
    ``"s12_noise"``."""
    import importlib.util
    if "m3_noise12" not in sys.modules:
        sp = importlib.util.spec_from_file_location("m3_noise12", HERE.parent / "2026-12-20_m3_stage12_noise" / "noise12.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["m3_noise12"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["m3_noise12"]


def _m5a():
    """The module of experiment M5a (a gentler still camera), loaded only by a spec with ``"still_gentle"``."""
    import importlib.util
    if "m5a_gentle" not in sys.modules:
        sp = importlib.util.spec_from_file_location("m5a_gentle", HERE.parent / "2026-12-20_m5a_still_camera" / "gentle.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["m5a_gentle"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["m5a_gentle"]


def _persist():
    """The module of experiment 2026-12-10_c1s_strays (stage 12 through the still camera), loaded only by a spec with
    ``"s12_persist"``."""
    import importlib.util
    if "c1s_persist" not in sys.modules:
        sp = importlib.util.spec_from_file_location("c1s_persist", HERE.parent / "2026-12-10_c1s_strays" / "persist.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["c1s_persist"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["c1s_persist"]


def _tablegate():
    """The module of experiment L-g (the wide windows gated by the table read from the bottom rows), loaded only by a spec
    whose ``"sized"`` has a ``"table"`` rule."""
    import importlib.util
    if "lg_tablegate" not in sys.modules:
        sp = importlib.util.spec_from_file_location("lg_tablegate", HERE.parent / "2026-12-12_lg_table" / "tablegate.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["lg_tablegate"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["lg_tablegate"]


def _solid():
    """The module of experiment 2026-12-12_lb_specks (stage 12 paints only solid clumps), loaded only by a spec with
    ``"s12_solid"``."""
    import importlib.util
    if "lb_solid" not in sys.modules:
        sp = importlib.util.spec_from_file_location("lb_solid", HERE.parent / "2026-12-12_lb_specks" / "solid.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["lb_solid"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["lb_solid"]


def _cutout():
    """The module of experiment R3 (cut a barrel out by its stripe), loaded only by a spec with ``"cutout"``."""
    import importlib.util
    if "r3_cutout" not in sys.modules:
        sp = importlib.util.spec_from_file_location("r3_cutout", HERE.parent / "2026-12-09_r3_cutout" / "cutout.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["r3_cutout"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["r3_cutout"]


def color_mask(arm, frame):
    """The color step's mask of an arm (what stages 1-10 read first): for looking, not for scoring."""
    import numpy as np
    spec = ARMS[arm] if isinstance(arm, str) else arm
    if (spec.get("warm") or {}).get("where") == "color":        # M1b: the same paint as in ``make`` (read off the photo itself)
        from barrels import warmcolor
        return warmcolor.paint(frame, color_mask({k: v for k, v in spec.items() if k != "warm"}, frame), warmcolor.from_spec(spec["warm"]), CAM,
                               model_for(spec.get("color", {})))
    m = model_for(spec.get("color", {}))
    fc = frame
    if spec.get("stack") and spec["stack"][0]:
        fc = pl.Frame.from_image(stack.corr.exposure_then_half_gray(np.asarray(frame.bgr)))
    fc = _blur(fc, spec.get("blur"))
    if "sized" in spec:
        kw = {k: v for k, v in spec["sized"].items() if k not in ("win", "table")}
        wide = model_for(spec["sized"]["win"])
        if spec["sized"].get("table"):          # L-g: the same gate as in ``make`` (no sticky memory here: for looking and for the body proposer's paint)
            dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
            mask = _tablegate().gate(lambda fr: colorx.sized(fr, m, wide, CAM, **kw), lambda fr: pl.segment(fr, m)[0], lambda fr: pl.segment(fr, wide)[0],
                                     spec["sized"]["table"], CAM, dcfg)(fc)
        else:
            mask = colorx.sized(fc, m, wide, CAM, **kw)
    else:
        mask = pl.segment(fc, m)[0]
    if spec.get("table_far"):                   # M1a: the same step as in ``make`` (no sticky memory here)
        dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
        wide_tf = model_for(spec["table_far"]["win"])
        mask = _table_far(lambda fr: mask, lambda fr: pl.segment(fr, m)[0], lambda fr: pl.segment(fr, wide_tf)[0], spec["table_far"], dcfg)(fc)
    return mask
