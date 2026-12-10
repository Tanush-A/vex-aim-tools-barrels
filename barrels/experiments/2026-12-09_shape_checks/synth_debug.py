"""Synthetic pictures only (no project frame): print every number of the checks for a drawn barrel."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tests"))
import numpy as np  # noqa: E402
from test_shape_checks import render, CAM, sc, ORANGE, BLUE  # noqa: E402

for d in (120.0, 250.0, 450.0):
    for color in (ORANGE, BLUE):
        rgb, pl = render(d, 300, color)
        m = sc.measure(sc.maps(rgb), (pl.cx - pl.W / 2, pl.top, pl.cx + pl.W / 2, pl.bottom), color, CAM)
        print(d, color, f"W {m['W']:.1f} H {m['H']:.1f}")
        print("  s  ", {k: None if m['s_' + k] is None else round(m['s_' + k], 2) for k in sc.PARTS})
        print("  dec", {k: None if m['dec_' + k] is None else round(m['dec_' + k], 2) for k in sc.PARTS})
        print("  other", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in m.items() if not k.startswith(('s_', 'dec_', 'm_'))})
rgb = np.clip(np.full((480, 640, 3), 150.0) + np.random.default_rng(1).normal(0, 2, (480, 640, 3)), 0, 255).astype(np.uint8)
mp = sc.maps(rgb)
print("flat: gmag max", mp.gmag.max(), np.percentile(mp.gmag, 99.9))
m = sc.measure(mp, (280, 120, 330, 175), ORANGE, CAM)
print({k: m['s_' + k] for k in sc.PARTS})
