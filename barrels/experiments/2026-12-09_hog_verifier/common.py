"""Shared parts of the HOG verifier experiment (R6 rank 5, 2026-12-09). EXPERIMENT ONLY; numbers fixed in PREREG.md.

The detector versions are run from a detached worktree of ``wip/exp-r4-half`` (commit 6339508), which holds every
version by name (``experiments/versions``). Its ``src`` goes first on ``sys.path``; the judge and the counting there
are byte-identical to ``barrels`` (checked 2026-12-09: only contrast, detector, pipeline, stage12, tracker, camview
and worldmap_bridge differ, all behind switches that are off by default).
"""
from __future__ import annotations

import json
import os
import sys
import zlib
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WT = HERE.parents[2]                                         # this worktree
VROOT = Path(os.environ.get("HOG_VERSIONS_ROOT", WT / "tmp" / "r4" / "barrels"))   # wip/exp-r4-half @ 6339508
VERSIONS_COMMIT = "6339508"
sys.path.insert(0, str(VROOT / "src"))
import barrels  # noqa: E402

assert str(Path(barrels.__file__).resolve()).startswith(str(WT)), barrels.__file__

import cv2  # noqa: E402
from barrels import conditions as cnd, counting as ct, geometry as geo, io, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

OUT = WT / "barrels" / "results" / "2026-12-09_hog_verifier"
CACHE = OUT / "cache"
VERSIONS = ("today", "today_H0", "N10S1", "N10S1_H0")
SEEDS = (0, 1, 2, 3, 4, 5, 6)                               # 0 = the clean photo
CAM = geo.AIM_4A8B6118_BOXFIT

# ---- the numbers of PREREG.md
MARGIN = 0.20          # crop margin, share of the box's width (left, right) and height (top, bottom)
PATCH = 40             # resized patch, pixels
CELL = 4               # cell size, pixels
NBINS = 9              # unsigned orientation bins
CLIP = 0.2             # L2-Hys clip
LAMBDA = 0.1           # regularisation, times the mean diagonal of the background covariance
N_RANDOM = 10          # random boxes per training frame
RAND_IOU = 0.3         # a random box may overlap a labelled barrel at most this much
PCT = 1.0              # threshold = this percentile of the training true boxes' scores
TRUE_STATES = (ct.FOUND, ct.OFF)


def versions_module():
    p = str(VROOT / "experiments" / "versions")
    if p not in sys.path:
        sys.path.insert(0, p)
    import versions as V
    return V


def metric_module():
    p = str(VROOT / "experiments" / "2026-12-03_flicker")
    if p not in sys.path:
        sys.path.insert(0, p)
    import metric as M
    return M


def is_b1(stem: str) -> bool:
    t = ct.parse_name(stem)
    return t["light"].startswith("lamp") and t["light"].endswith("1")


def light_of(stem: str) -> str:
    """window / overhead / mixed / lampcool / lampmid / lampwarm."""
    tag = ct.parse_name(stem)["light"]
    if tag.startswith("lamp"):
        return tag.rstrip("0123456789")
    return cnd.info(ct.condition_of(stem)).light


def ordinary_stems() -> list[str]:
    st = jg.train_frames()[cnd.ORDINARY]
    assert not any("robot_snap" in s for s in st)
    return sorted(st)


def in_scope(stems) -> list[str]:
    return [s for s in stems if not is_b1(s)]


# ---- the features

def crop_patch(gray: np.ndarray, bbox) -> np.ndarray:
    """The box with its margin, as a PATCH x PATCH float patch (edge pixels repeated outside the frame)."""
    x0, y0, x1, y1 = (float(v) for v in bbox)
    w, h = max(1.0, x1 - x0), max(1.0, y1 - y0)
    X0, X1 = int(round(x0 - MARGIN * w)), int(round(x1 + MARGIN * w))
    Y0, Y1 = int(round(y0 - MARGIN * h)), int(round(y1 + MARGIN * h))
    H, W = gray.shape
    pad = max(0, -X0, -Y0, X1 - W, Y1 - H)
    g = gray
    if pad:
        g = cv2.copyMakeBorder(gray, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    c = g[Y0 + pad:Y1 + pad, X0 + pad:X1 + pad]
    interp = cv2.INTER_AREA if (c.shape[0] > PATCH and c.shape[1] > PATCH) else cv2.INTER_LINEAR
    return cv2.resize(c, (PATCH, PATCH), interpolation=interp)


def gray_of(frame) -> np.ndarray:
    return cv2.cvtColor(np.ascontiguousarray(frame.bgr), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0


def hog(p: np.ndarray) -> np.ndarray:
    """HOG of one patch: [-1,0,1] gradients, 9 unsigned bins with linear votes, 4-px cells, 2x2 blocks stride 1, L2-Hys."""
    p = p.astype(np.float32)
    gx = np.zeros_like(p); gy = np.zeros_like(p)
    gx[:, 1:-1] = p[:, 2:] - p[:, :-2]
    gy[1:-1, :] = p[2:, :] - p[:-2, :]
    mag = np.hypot(gx, gy)
    ang = (np.degrees(np.arctan2(gy, gx)) % 180.0) / (180.0 / NBINS) - 0.5     # bin centres at 10, 30, ... degrees
    b0 = np.floor(ang).astype(int)
    f = ang - b0
    b0 %= NBINS
    b1 = (b0 + 1) % NBINS
    nc = PATCH // CELL
    cy, cx = np.divmod(np.arange(PATCH * PATCH), PATCH)
    cell = (cy // CELL) * nc + (cx // CELL)
    H = np.zeros(nc * nc * NBINS, np.float64)
    m = mag.ravel()
    np.add.at(H, cell * NBINS + b0.ravel(), m * (1 - f.ravel()))
    np.add.at(H, cell * NBINS + b1.ravel(), m * f.ravel())
    H = H.reshape(nc, nc, NBINS)
    blocks = np.concatenate([H[:-1, :-1], H[:-1, 1:], H[1:, :-1], H[1:, 1:]], axis=2)   # (9, 9, 36)
    v = blocks / np.sqrt((blocks ** 2).sum(2, keepdims=True) + 1e-6)
    v = np.minimum(v, CLIP)
    v = v / np.sqrt((v ** 2).sum(2, keepdims=True) + 1e-6)
    return v.ravel().astype(np.float32)


def feats(gray: np.ndarray, bboxes, mirror: bool = False) -> np.ndarray:
    out = []
    for b in bboxes:
        p = crop_patch(gray, b)
        out.append(hog(p[:, ::-1] if mirror else p))
    return np.array(out, np.float32).reshape(len(out), DIM)


DIM = (PATCH // CELL - 1) ** 2 * 4 * NBINS


# ---- random boxes

def random_boxes(stem: str, gts, shape, rows: tuple[float, float]) -> list[tuple]:
    rng = np.random.default_rng(zlib.crc32(("rand" + stem).encode()))
    H, W = shape[:2]
    out, tries = [], 0
    while len(out) < N_RANDOM and tries < 500:
        tries += 1
        yb = rng.uniform(*rows)
        w = CAM.expected_barrel_width_px(bottom_row=yb)
        h = CAM.expected_barrel_height_px(bottom_row=yb)
        if not (2 <= w < W - 1):
            continue
        x0 = rng.uniform(0, W - w)
        b = (int(round(x0)), int(round(yb - h)), int(round(x0 + w)), int(round(yb)))
        if any(_iou(b, g.bbox) > RAND_IOU for g in gts):
            continue
        out.append(b)
    return out


def _iou(a, b) -> float:
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


# ---- the template

def background(N: np.ndarray):
    """(mean, (S + lambda I)^-1, count) of the negatives: S their covariance, lambda = LAMBDA x mean diagonal of S."""
    mn = N.mean(0, dtype=np.float64)
    Z = N.astype(np.float64) - mn
    S = Z.T @ Z / max(1, len(N) - 1)
    lam = LAMBDA * float(np.mean(np.diag(S)))
    S[np.diag_indices_from(S)] += lam
    return mn, np.linalg.inv(S), len(N)


def fit_template(P: np.ndarray, N: np.ndarray) -> np.ndarray:
    """Hariharan, Malik, Ramanan 2012: w = (S + lambda I)^-1 (mean_pos - mean_neg), S = the negatives' covariance."""
    mn, Sinv, _ = background(N)
    return (Sinv @ (P.mean(0, dtype=np.float64) - mn)).astype(np.float32)


def auc(pos: np.ndarray, neg: np.ndarray) -> float:
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    allv = np.concatenate([pos, neg])
    order = np.argsort(allv, kind="mergesort")
    sv = allv[order]
    i = 0
    ranks = np.empty(len(allv))
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1                                   # ties share their mean rank
    rp_ = ranks[:len(pos)].sum()
    return float((rp_ - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def load_json(p: Path):
    return json.loads(Path(p).read_text())
