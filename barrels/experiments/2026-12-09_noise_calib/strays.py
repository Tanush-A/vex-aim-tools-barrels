"""Stray boxes that come and go (gated frames), by the scene kind of the calibrated model and by place: today, C1s,
N10S1_live and C1 under both noises (stored flicker runs only).  python strays.py > results/.../strays_by_scene.md"""
import json
from pathlib import Path
from barrels import flicker as fk, counting as ct
R = Path(__file__).resolve().parents[2] / 'results' / '2026-12-09_noise_calib'
sc = json.loads((R / 'scenes.json').read_text())
runs = {'today old': fk.load_baseline()['frames'], 'today cal': fk.load_baseline(R / 'baseline_cal/flicker.json')['frames']}
for v in ('C1s', 'N10S1_live', 'C1'):
    for k in ('old', 'cal'):
        runs[f'{v} {k}'] = json.loads((R / f'versions_{k}/{v}/flicker.json').read_text())['snapshot']['frames']
for name, fr in runs.items():
    g = [r for r in fr if fk.is_gated(r['stem'])]
    by = {}
    for r in g:
        by.setdefault(sc[r['stem']]['scene'], []).append(r)
    pl = {}
    for r in g:
        pl.setdefault(ct.place_of(r['stem']), []).append(r)
    s = {k: fk.summarize(v)['strays_blinking'] for k, v in by.items()}
    p = {k: fk.summarize(v)['strays_blinking'] for k, v in sorted(pl.items())}
    print(f"{name:16s} strays {fk.summarize(g)['strays_blinking']:3d}  by scene {s}  by place {p}")
