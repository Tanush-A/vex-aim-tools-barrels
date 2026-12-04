"""Stage 11 with the strength taken over the passing columns only (ContrastConfig.x_pass_mean; a barrel partly
hidden by something in front): the candidates it paints that today's stage 11 does not, on a true barrel or not, with
their numbers. Today's color step and stages 1-10. Measuring only."""
import dataclasses, sys
from multiprocessing import Pool
import numpy as np
from barrels import contrast as cn, detector as det, geometry as geo, judge as jg, pipeline as pl
CAM = geo.AIM_4A8B6118_BOXFIT
D, P = cn.ContrastConfig(), dataclasses.replace(cn.ContrastConfig(), x_pass_mean=True)


def work(stem):
    f = jg.load_frame(stem); gts = jg.load_truth([stem]).gts[stem]
    mask0 = pl.segment(f, pl.default_model())[0]
    b10 = det.detect(mask0, det.DetConfig(), CAM)
    _, cands = cn.contrast_mask(f.rgb, mask0, CAM, P, skip_boxes=tuple(b.bbox for b in b10))
    rd = cn.respond(f.rgb, CAM, D)
    out = []
    for c in cands:
        sd = float(rd.strength[c.color][c.row, c.x])
        if sd >= D.strength_min:
            continue                                   # today's stage 11 has it too
        on = any(g.color == c.color and cn._inside(g.bbox, c.x, c.row) for g in gts)
        off = [v for v in (c.info.get("off") or {}).values() if v is not None]
        out.append({"stem": stem, "color": c.color, "x": c.x, "row": c.row, "on": on, "painted": int(c.info.get("painted") or 0),
                    "reasons": c.info.get("reasons"), "share": float(rd.share[c.color][c.row, c.x]), "s_all": sd,
                    "s_pass": sd / max(1e-9, float(rd.share[c.color][c.row, c.x])), "orange": c.info.get("orange_part"), "d": c.info.get("d"),
                    "off_min": min(off) if off else None, "w": c.width})
    return out


if __name__ == "__main__":
    stems = sorted(jg.train_frames()["ordinary"])
    with Pool(8) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    f = lambda v: "  -  " if v is None else f"{v:5.2f}"
    for on in (True, False):
        sel = [r for r in rows if r["on"] == on and r["painted"]]
        print(f"== painted, {'on a barrel' if on else 'NOT on a barrel'}: {len(sel)}")
        for r in sorted(sel, key=lambda r: -r["s_pass"]):
            print(f"   {r['stem'][5:]:34s} c{r['color']} ({r['x']:3d},{r['row']:3d}) w {r['w']:5.0f} share {r['share']:.2f} s_all {r['s_all']:.2f} s_pass {r['s_pass']:.2f} orange {f(r['orange'])} d {f(r['d'])} off_min {f(r['off_min'])}")
    ref = [r for r in rows if not r["painted"]]
    print(f"== refused by the two checks: {sum(r['on'] for r in ref)} on a barrel, {sum(not r['on'] for r in ref)} not")
