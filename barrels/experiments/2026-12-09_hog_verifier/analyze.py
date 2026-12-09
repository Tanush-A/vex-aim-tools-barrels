#!/usr/bin/env python3
"""Steps 2, 3 and 5 of PREREG.md on the stored boxes (no judged verdict here):

- the leave-one-place-out templates (saved for the judged runs) and the all-places template (its picture);
- held-out-place AUC against within-place AUC per place: the first stop condition;
- what each version loses and keeps under the leave-one-place-out templates (clean photos), with the threshold's
  sensitivity (0.5th / 2nd percentile, information only);
- leave-one-light-out AUC (light only, and light plus arrangement);
- the two learning curves.

    python analyze.py [--skip-curves]   -> results/2026-12-09_hog_verifier/analyze.md, analyze.json, fits_lopo.npz, template.png, curves.png
"""
from __future__ import annotations

import argparse
import json

import numpy as np

import common as C
import data as D


def lopo_fits(stems):
    pl = D.places(stems)
    return {p: D.fit([s for s in stems if C.ct.place_of(s) != p]) for p in pl}


def within_place(stems, place):
    ss = [s for s in stems if C.ct.place_of(s) == place]
    arrs = sorted({C.ct.arrangement_of(s) for s in ss})
    halves = [[s for s in ss if arrs.index(C.ct.arrangement_of(s)) % 2 == h] for h in (0, 1)]
    if not all(halves):
        return float("nan"), float("nan")
    pos_s, neg_s, hard_s = [], [], []
    for h in (0, 1):
        test = halves[h]
        train = [s for s in stems if s not in set(test)]
        f = D.fit(train)
        pos, neg, hard = D.eval_sets(test)
        pos_s.append(pos @ f.w); neg_s.append(neg @ f.w); hard_s.append(hard @ f.w)
    pos, neg, hard = (np.concatenate(x) for x in (pos_s, neg_s, hard_s))
    return C.auc(pos, neg), (C.auc(pos, hard) if len(hard) >= 5 else float("nan"))


def removal(stems, fits, pct=None) -> dict:
    """Per version and place: boxes by state, and how many the verifier removes (clean photos)."""
    out = {}
    for vi, v in enumerate(C.VERSIONS):
        rows = {}
        for s in stems:
            p = C.ct.place_of(s)
            f = fits[p]
            t = f.t if pct is None else pct[p]
            q = D.props(s, 0, vi)
            sc = q["f"] @ f.w if len(q["f"]) else np.zeros(0)
            r = rows.setdefault(p, {k: 0 for k in ("true", "true_removed", "nothing", "nothing_removed", "second", "second_removed", "wrong", "wrong_removed")})
            for st, x in zip(q["state"], sc):
                k = "true" if st in C.TRUE_STATES else {C.ct.NOTHING: "nothing", C.ct.SECOND: "second", C.ct.WRONG: "wrong"}[st]
                r[k] += 1
                r[k + "_removed"] += int(x < t)
        tot = {k: sum(r[k] for r in rows.values()) for k in next(iter(rows.values()))}
        rows = dict(sorted(rows.items()))
        rows["ALL"] = tot
        out[v] = rows
    return out


def pct_thresholds(stems, fits, pct) -> dict:
    out = {}
    for p, f in fits.items():
        train = C.in_scope([s for s in stems if C.ct.place_of(s) != p])
        T = np.concatenate([D.pieces(s)["true_all"] for s in train])
        out[p] = float(np.percentile(T @ f.w, pct))
    return out


def lolo(stems, strict: bool):
    res = {}
    for L in sorted({C.light_of(s) for s in stems}):
        test = [s for s in stems if C.light_of(s) == L]
        train = [s for s in stems if C.light_of(s) != L]
        if strict:
            held = {C.ct.arrangement_of(s) for s in test}
            train = [s for s in train if C.ct.arrangement_of(s) not in held]
        if not train:
            res[L] = {"auc": float("nan"), "n_train": 0}
            continue
        f = D.fit(train)
        a, ah, npos, nhard = D.score_auc(f, test)
        res[L] = {"auc": a, "auc_hard": ah, "n_pos": npos, "n_hard": nhard, "n_train_frames": len(train), "n_test_frames": len(test)}
    return res


def curves(stems) -> dict:
    pl = sorted(D.places(stems))
    inst = {}
    for n in (50, 100, 200, 400):
        vals, hv, short = [], [], 0
        for d in range(3):
            per, perh = [], []
            for p in pl:
                train = [s for s in stems if C.ct.place_of(s) != p]
                npos = sum(len(D.load(s)["gt_bb"]) for s in train)
                short += int(npos < n)
                f = D.fit(train, n_pos=n, rng=np.random.default_rng([d, n, pl.index(p)]))
                a, ah, _, _ = D.score_auc(f, [s for s in stems if C.ct.place_of(s) == p])
                per.append(a); perh.append(ah)
            vals.append(np.mean(per)); hv.append(np.nanmean(perh))
        inst[n] = {"auc": float(np.mean(vals)), "auc_sd_draws": float(np.std(vals)), "auc_hard": float(np.mean(hv)), "folds_short": short}
        print("instances", n, inst[n], flush=True)
    plc = {}
    for fixed in (None, 100):
        cur = {}
        for k in (3, 5, 7, 9):
            vals, hv = [], []
            for d in range(1 if k == 9 else 3):
                per, perh = [], []
                for i, p in enumerate(pl):
                    others = [q for q in pl if q != p]
                    pick = set(np.random.default_rng([d, k, i]).choice(others, k, replace=False))
                    train = [s for s in stems if C.ct.place_of(s) in pick]
                    f = D.fit(train, n_pos=fixed, rng=np.random.default_rng([d, k, i, 7]))
                    a, ah, _, _ = D.score_auc(f, [s for s in stems if C.ct.place_of(s) == p])
                    per.append(a); perh.append(ah)
                vals.append(np.mean(per)); hv.append(np.nanmean(perh))
            cur[k] = {"auc": float(np.mean(vals)), "auc_sd_draws": float(np.std(vals)), "auc_hard": float(np.mean(hv))}
            print("places", k, "fixed", fixed, cur[k], flush=True)
        plc["all_boxes" if fixed is None else f"fixed_{fixed}"] = cur
    return {"instances": inst, "places": plc}


def picture(f, stems, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    nb, nc = C.PATCH // C.CELL - 1, C.PATCH // C.CELL

    def cells(v):
        B = v.reshape(nb, nb, 4, C.NBINS)
        H = np.zeros((nc, nc, C.NBINS))
        H[:-1, :-1] += B[:, :, 0]; H[:-1, 1:] += B[:, :, 1]; H[1:, :-1] += B[:, :, 2]; H[1:, 1:] += B[:, :, 3]
        return H
    pos = np.concatenate([D.pieces(s)["pos"] for s in C.in_scope(stems)])
    panels = [("mean barrel (HOG of the labelled boxes)", cells(pos.mean(0))),
              ("template: positive weights (edges it wants)", cells(np.maximum(f.w, 0))),
              ("template: negative weights (edges it counts against)", cells(np.maximum(-f.w, 0)))]
    fig, axs = plt.subplots(1, 3, figsize=(15, 5.4))
    for ax, (title, H) in zip(axs, panels):
        ax.set_facecolor("black")
        m = H.max() or 1
        for cy in range(nc):
            for cx in range(nc):
                for b in range(C.NBINS):
                    a = H[cy, cx, b] / m
                    if a < 0.05:
                        continue
                    th = np.radians(10 + 20 * b) + np.pi / 2          # the edge runs across its gradient
                    dx, dy = 0.45 * np.cos(th), 0.45 * np.sin(th)
                    ax.plot([cx + 0.5 - dx, cx + 0.5 + dx], [cy + 0.5 - dy, cy + 0.5 + dy], color=(1, 1, 1, min(1, a)), lw=1.6)
        lo, hi = C.MARGIN / (1 + 2 * C.MARGIN) * nc, (1 + C.MARGIN) / (1 + 2 * C.MARGIN) * nc
        ax.plot([lo, hi, hi, lo, lo], [lo, lo, hi, hi, lo], color="tab:orange", lw=1, ls="--")
        ax.set_xlim(0, nc); ax.set_ylim(nc, 0); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(title, fontsize=10)
    fig.suptitle("HOG verifier, template fitted on all in-scope train places (dashed: the detector's box; outside it the 20 % margin)", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def curve_picture(cv, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    xs = sorted(cv["instances"], key=int)
    axs[0].plot([int(x) for x in xs], [cv["instances"][x]["auc"] for x in xs], "o-", label="AUC (true vs nothing + random)")
    axs[0].plot([int(x) for x in xs], [cv["instances"][x]["auc_hard"] for x in xs], "s--", label="AUC-hard (true vs nothing)")
    axs[0].set_xscale("log"); axs[0].set_xlabel("labelled barrel boxes in training (plus mirrors)"); axs[0].set_ylabel("held-out-place AUC")
    axs[0].legend(fontsize=8); axs[0].set_title("instances (all training places)", fontsize=10)
    for key, st in (("all_boxes", "o-"), ("fixed_100", "s--")):
        c = cv["places"][key]
        ks = sorted(c, key=int)
        axs[1].plot([int(k) for k in ks], [c[k]["auc"] for k in ks], st, label=f"AUC, {key.replace('_', ' ')}")
    axs[1].set_xlabel("training places"); axs[1].legend(fontsize=8); axs[1].set_title("places", fontsize=10)
    fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-curves", action="store_true")
    a = ap.parse_args()
    allst = C.ordinary_stems()
    stems = C.in_scope(allst)
    res = {}
    fits = lopo_fits(allst)          # fit() drops brightness 1 itself
    np.savez(C.OUT / "fits_lopo.npz", **{f"w__{p}": f.w for p, f in fits.items()}, **{f"t__{p}": np.array(f.t) for p, f in fits.items()})
    fall = D.fit(allst)
    np.savez(C.OUT / "fit_all.npz", w=fall.w, t=np.array(fall.t))
    picture(fall, allst, C.OUT / "template.png")
    res["fits"] = {p: {"t": f.t, "n_pos": f.n_pos, "n_neg": f.n_neg, "n_true": f.n_true} for p, f in fits.items()} | {"ALL": {"t": fall.t, "n_pos": fall.n_pos, "n_neg": fall.n_neg, "n_true": fall.n_true}}
    print("fits done", flush=True)
    # stop condition 1
    auc_rows = {}
    for p in sorted(fits):
        test = [s for s in stems if C.ct.place_of(s) == p]
        ho, hoh, npos, nhard = D.score_auc(fits[p], test)
        wi, wih = within_place(stems, p)
        auc_rows[p] = {"heldout": ho, "heldout_hard": hoh, "within": wi, "within_hard": wih, "n_true": npos, "n_nothing": nhard, "gap": wi - ho}
        print(p, auc_rows[p], flush=True)
    gaps = [r["gap"] for r in auc_rows.values() if np.isfinite(r["gap"])]
    res["auc"] = auc_rows
    res["stop_gap"] = {"mean_gap": float(np.mean(gaps)), "places_with_within": len(gaps), "triggered": bool(np.mean(gaps) > 0.05)}
    print("STOP CHECK (mean within - heldout > 0.05):", res["stop_gap"], flush=True)
    # removal
    res["removal_in_scope"] = removal(stems, fits)
    res["removal_all"] = removal(allst, fits)
    res["sensitivity"] = {str(q): removal(stems, fits, pct_thresholds(allst, fits, q)) for q in (0.5, 2.0)}
    for v, r in res["removal_in_scope"].items():
        print(v, r["ALL"], flush=True)
    res["lolo"] = {"light_only": lolo(stems, False), "light_and_arrangement": lolo(stems, True)}
    print("lolo", json.dumps(res["lolo"], indent=0), flush=True)
    if not a.skip_curves:
        res["curves"] = curves(stems)
        curve_picture(res["curves"], C.OUT / "curves.png")
    (C.OUT / "analyze.json").write_text(json.dumps(res, indent=1, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
