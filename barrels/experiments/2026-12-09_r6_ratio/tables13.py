"""R6 part 0, the tables (``python measure13.py tables``). Reads barrels.csv, candidates.csv, tables_px.csv, traps.json
(this folder) and results/2026-12-09_r6_ratio/pixels.npz; writes TABLES.md and numbers.json. MEASURING ONLY.

Every definition is PREREG.md's. Brightness 1 is left out of every number the stop conditions use."""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PIX = ROOT / "results" / "2026-12-09_r6_ratio" / "pixels.npz"
COLORS = ("orange", "blue")
SKIP_PIX: set = set()
LAMPLIT = ("lamp", "mixed")


def read(name):
    rows = list(csv.DictReader(open(HERE / name)))
    for r in rows:
        for k, v in list(r.items()):
            if v in ("True", "False"):
                r[k] = v == "True"
            else:
                try:
                    r[k] = float(v) if v != "" else None
                except ValueError:
                    pass
    return rows


def angdiff(a, b):
    d = abs((a - b + 180.0) % 360.0 - 180.0)
    return d


def unit_mean_angle(rows):
    v = np.array([[r["a"] / r["len"], r["b"] / r["len"]] for r in rows])
    m = v.mean(0)
    return math.degrees(math.atan2(m[1], m[0]))


def pct(x, q):
    return float(np.percentile(x, q)) if len(x) else float("nan")


def f(x, n=1):
    return "-" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{n}f}"


def refs(B, conds=("window_light",), exclude_place=None):
    out = {}
    for c in COLORS:
        rows = [r for r in B if r["clean"] and r["color"] == c and r["condition"] in conds and r["place"] != exclude_place]
        out[c] = unit_mean_angle(rows)
    return out


def err_of(r, ref):
    return angdiff(r["ang"], ref[r["color"]])


# ---------------------------------------------------------------- rank 1

def rank1(B, C, traps, L, J):
    ref = refs(B)
    J["ref_angle"] = ref
    J["ref_n"] = {c: sum(1 for r in B if r["clean"] and r["color"] == c and r["condition"] == "window_light") for c in COLORS}
    for r in B + C:
        r["err"] = err_of(r, ref) if r.get("ang") is not None and r.get("readable") else None
    L += ["## Rank 1: the stripe as a three-channel ratio", "",
          f"Daylight reference (home white, `window_light`, clean readable barrels): orange {ref['orange']:.1f} deg "
          f"(n {J['ref_n']['orange']}), blue {ref['blue']:.1f} deg (n {J['ref_n']['blue']}). The two differ by "
          f"{angdiff(ref['orange'], ref['blue']):.1f} deg (180 = exactly opposite). Angle error = the angle to the reference of the "
          "thing's own color (0 to 180 deg). Length = |v| in log units.", ""]
    # per condition, boxed barrels
    L += ["### Boxed barrels per condition (clean = not occluded, not at the frame's side, readable, predicted box matches)", "",
          "| condition | light | color | boxed | clean | not readable | angle error median | 90th pct | max | length median | 5th pct |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    conds = sorted({r["condition"] for r in B}, key=lambda c: (next(r["place"] for r in B if r["condition"] == c), c))
    for cd in conds:
        for c in COLORS:
            al = [r for r in B if r["condition"] == cd and r["color"] == c]
            if not al:
                continue
            cl = [r for r in al if r["clean"]]
            e = [r["err"] for r in cl]
            ln = [r["len"] for r in cl]
            nr = sum(1 for r in al if not r["readable"])
            lt = al[0]["light"] + (" (b1)" if al[0]["dim1"] else "")
            L.append(f"| {cd} | {lt} | {c} | {len(al)} | {len(cl)} | {nr} | {f(pct(e, 50))} | {f(pct(e, 90))} | {f(max(e) if e else None)} | {f(pct(ln, 50), 2)} | {f(pct(ln, 5), 2)} |")
    L.append("")
    # pooled
    def pool(sel):
        rows = [r for r in B if r["clean"] and sel(r)]
        e = [r["err"] for r in rows]
        return len(rows), pct(e, 50), pct(e, 90), pct(e, 95), (max(e) if e else float("nan"))
    L += ["### Boxed barrels pooled (clean, readable)", "", "| group | n | median | 90th pct | 95th pct | max |", "|---|---|---|---|---|---|"]
    groups = [("all, brightness 1 out", lambda r: not r["dim1"]), ("all, with brightness 1 (report only)", lambda r: True),
              ("lamp-lit (lamp, mixed), brightness 1 out", lambda r: r["light"] in LAMPLIT and not r["dim1"]),
              ("lamp-lit, with brightness 1 (report only)", lambda r: r["light"] in LAMPLIT),
              ("window", lambda r: r["light"] == "window"), ("overhead", lambda r: r["light"] == "overhead")]
    for c in COLORS:
        groups.append((f"lamp-lit, brightness 1 out, {c} only", (lambda cc: lambda r: r["light"] in LAMPLIT and not r["dim1"] and r["color"] == cc)(c)))
    for name, sel in groups:
        n, m, p90, p95, mx = pool(sel)
        L.append(f"| {name} | {n} | {f(m)} | {f(p90)} | {f(p95)} | {f(mx)} |")
    L.append("")
    S = pool(lambda r: r["light"] in LAMPLIT and not r["dim1"])[2]
    J["S"] = S
    # traps
    tk = {(t["stem"], int(t["cand"])): t["object"] for t in traps}
    T = []
    for r in C:
        o = tk.get((r["stem"], int(r["cand"])))
        if o:
            T.append(dict(r, object=o))
    L += ["### The traps (named by looking at their crops; each object once per frame, its strongest candidate)", "",
          "| object | frame | candidate color | strength | today's guards | angle error | length | a | b |", "|---|---|---|---|---|---|---|---|---|"]
    best = {}
    for r in T:
        k = (r["object"], r["stem"])
        if k not in best or r["strength"] > best[k]["strength"]:
            best[k] = r
    TB = sorted(best.values(), key=lambda r: (r["object"], r["stem"]))
    for r in TB:
        L.append(f"| {r['object']} | {r['stem'][5:]} | {r['color']} | {r['strength']:.2f} | {r['reasons'] or 'pass'} | {f(r['err'])} | {f(r['len'], 2)} | {f(r['a'], 2)} | {f(r['b'], 2)} |")
    te = [r["err"] for r in TB if r["err"] is not None]
    G = pct(te, 50)
    J["G"] = G
    J["traps"] = [{k: r[k] for k in ("object", "stem", "color", "strength", "err", "len", "reasons")} for r in TB]
    L.append("")
    # empty frames
    E = [r for r in C if r["negative"] and r["readable"]]
    for nm, sel in (("clean empty frames", lambda r: r["clean_frame"]), ("cluttered empty frames", lambda r: not r["clean_frame"])):
        rows = sorted([r for r in E if sel(r)], key=lambda r: -r["strength"])
        L += [f"### Stage 11 candidates (floor 0.6) on {nm}: {len(rows)}; brightness 1 frames marked (b1)", "",
              "| frame | color | strength | today's guards | angle error | length | below S? |", "|---|---|---|---|---|---|---|"]
        for r in rows:
            L.append(f"| {r['stem'][5:]}{' (b1)' if r['dim1'] else ''} | {r['color']} | {r['strength']:.2f} | {r['reasons'] or 'pass'} | {f(r['err'])} | {f(r['len'], 2)} | {'yes' if r['err'] < S else 'no'} |")
        L.append("")
    # all candidates by kind
    L += ["### Every stage 11 candidate at the floor 0.6, by kind (readable ones; brightness 1 out)", "",
          "| kind | strength | n | angle error median | 90th pct | share below S | length median |", "|---|---|---|---|---|---|---|"]
    for kind in ("on", "wrong", "off"):
        for st, sel in (("strong (1.15 and up)", lambda r: r["strong"]), ("weak (0.6 to 1.15)", lambda r: not r["strong"])):
            rows = [r for r in C if r["kind"] == kind and r["readable"] and not r["dim1"] and sel(r)]
            e = [r["err"] for r in rows]
            below = np.mean([x < S for x in e]) if e else float("nan")
            L.append(f"| {kind} a barrel | {st} | {len(rows)} | {f(pct(e, 50))} | {f(pct(e, 90))} | {f(below, 2)} | {f(pct([r['len'] for r in rows], 50), 2)} |")
    L.append("")
    # the stop
    fired = S >= G
    J["rank1_stop_fired"] = bool(fired)
    pk = [r for r in TB if "campus_light_neg_04" in r["stem"]]
    L += ["### Rank 1's stop condition (PREREG: stop if S >= G)", "",
          f"- S = 90th percentile of the angle error of clean readable boxed barrels at lamp-lit conditions, brightness 1 out: **{S:.1f} deg**.",
          f"- G = median angle error of the named traps ({len(te)} objects-in-frames): **{G:.1f} deg**.",
          f"- **{'FIRED: rank 1 stops' if fired else 'did not fire: part 1 may run'}.**",
          f"- The package (`campus_light_neg_04`): angle error {f(pk[0]['err']) if pk else '-'} deg, "
          f"{'inside' if pk and pk[0]['err'] < S else 'outside'} S.", ""]
    # info: the pre-registered T, L, in-sample on all places
    on = [r for r in C if r["kind"] == "on" and r["readable"] and not r["dim1"]]
    Tq = pct([r["err"] for r in on], 95)
    Lq = 0.5 * pct([r["len"] for r in on], 5)
    J["T_all"], J["L_all"] = Tq, Lq
    def passes(r):
        return r["err"] is not None and r["err"] <= Tq and r["len"] >= Lq
    L += [f"### For information: part 1's numbers fitted on all places (in-sample): T = {Tq:.1f} deg, L = {Lq:.3f}", "",
          "Nothing below was run through the detector: it counts candidates, not boxes. \"Today's guards\" = `orange_min`, "
          "`extent_top`, `extent_bottom` as `contrast.measure` reads them.", "",
          "| candidates (brightness 1 out) | n | pass the direction and length test | ... and today's guards too |", "|---|---|---|---|"]
    for name, sel in (("strong, on a barrel", lambda r: r["kind"] == "on" and r["strong"]), ("strong, off a barrel or wrong color", lambda r: r["kind"] != "on" and r["strong"]),
                      ("weak, on a barrel", lambda r: r["kind"] == "on" and not r["strong"]), ("weak, off a barrel or wrong color", lambda r: r["kind"] != "on" and not r["strong"]),
                      ("weak, off, on a clean empty frame", lambda r: r["kind"] != "on" and not r["strong"] and r["negative"] and r["clean_frame"]),
                      ("weak, off, on a cluttered empty frame", lambda r: r["kind"] != "on" and not r["strong"] and r["negative"] and not r["clean_frame"])):
        rows = [r for r in C if r["readable"] and not r["dim1"] and sel(r)]
        L.append(f"| {name} | {len(rows)} | {sum(passes(r) for r in rows)} | {sum(passes(r) and not r['reasons'] for r in rows)} |")
    L.append("")
    tk = {(t["stem"], int(t["cand"])): t["object"] for t in traps}
    rows = [r for r in C if r["kind"] != "on" and not r["strong"] and r["readable"] and not r["dim1"] and passes(r) and not r["reasons"]]
    L += ["Weak candidates off a barrel (or on one of the other color) that pass the direction and length test AND today's guards: "
          "what the rule would paint (in-sample, for information):", "",
          "| frame | kind | color | strength | angle error | length | object (if named) |", "|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["stem"]):
        L.append(f"| {r['stem'][5:]} | {r['kind']} | {r['color']} | {r['strength']:.2f} | {r['err']:.1f} | {r['len']:.2f} | {tk.get((r['stem'], int(r['cand'])), '')} |")
    L.append("")
    return S, G


# ---------------------------------------------------------------- rank 3

def lrg(R, G, B):
    return math.log(R / G), math.log(B / G)


def rank3(B, TP, L, J):
    pts = defaultdict(list)                  # (surface, condition) -> [(x, y)]
    meta = {}
    for r in B:
        if not r["clean"]:
            continue
        body = [(r["u_R"] + r["l_R"]) / 2, (r["u_G"] + r["l_G"]) / 2, (r["u_B"] + r["l_B"]) / 2]
        stripe = [r["s_R"], r["s_G"], r["s_B"]]
        orange, blue = (body, stripe) if r["color"] == "orange" else (stripe, body)
        pts[("orange", r["condition"])].append(lrg(*orange))
        pts[("blue", r["condition"])].append(lrg(*blue))
        meta[r["condition"]] = (r["place"], r["light"], r["dim1"])
    for r in TP:
        if r.get("R") and r.get("G") and r.get("B"):
            pts[("table", r["condition"])].append(lrg(r["R"], r["G"], r["B"]))
            meta.setdefault(r["condition"], (r["place"], r["light"], r["dim1"]))
    M = {k: np.mean(v, 0) for k, v in pts.items()}
    conds = sorted(meta, key=lambda c: (meta[c][0], c))
    L += ["## Rank 3: the light's line in the plane (x = log R/G, y = log B/G)", "",
          "Means per condition: paints from clean readable boxed barrels (log of band means), the table from each frame's median "
          "R, G, B in rows 240-479 outside the label boxes.", "",
          "| condition | place | light | orange paint (x, y) | n | blue paint (x, y) | n | table (x, y) | frames |", "|---|---|---|---|---|---|---|---|---|"]
    for c in conds:
        cells = []
        for s in ("orange", "blue", "table"):
            m = M.get((s, c))
            cells += [f"{m[0]:+.3f}, {m[1]:+.3f}" if m is not None else "-", str(len(pts.get((s, c), [])))]
        L.append(f"| {c} | {meta[c][0]} | {meta[c][1]}{' (b1)' if meta[c][2] else ''} | " + " | ".join(cells) + " |")
    L.append("")
    insc = [c for c in conds if not meta[c][2]]
    # centring
    cen = {}
    for s in ("orange", "blue"):
        cs = [c for c in insc if (s, c) in M]
        mu = np.mean([M[(s, c)] for c in cs], 0)
        for c in conds:
            if (s, c) in M:
                cen[(s, c)] = (M[(s, c)] - mu, meta[c][0])
    places = defaultdict(list)
    for c in insc:
        if ("table", c) in M:
            places[meta[c][0]].append(c)
    for p, cs in places.items():
        if len(cs) < 2:
            continue
        mu = np.mean([M[("table", c)] for c in cs], 0)
        for c in conds:
            if meta[c][0] == p and ("table", c) in M:
                cen[("table", c)] = (M[("table", c)] - mu, p)
    X = np.array([v for (s, c), (v, p) in cen.items() if not meta[c][2]])
    w, V = np.linalg.eigh(X.T @ X)
    d = V[:, np.argmax(w)]
    if d[0] < 0:
        d = -d
    nrm = np.array([-d[1], d[0]])
    J["line_dir"] = d.tolist()
    J["line_angle_deg"] = math.degrees(math.atan2(d[1], d[0]))

    def share(keys):
        P = np.array([cen[k][0] for k in keys])
        if len(P) == 0:
            return float("nan"), 0
        return float(((P @ d) ** 2).sum() / max((P ** 2).sum(), 1e-12)), len(P)
    pooled, npool = share([k for k in cen if not meta[k[1]][2]])
    rows = [("all surfaces pooled (the fit)", pooled, npool)]
    so = {}
    for s in ("orange", "blue", "table"):
        v, n = share([k for k in cen if k[0] == s and not meta[k[1]][2]])
        so[s] = v
        rows.append((f"{s}{' paint' if s != 'table' else 's (each centred on its place)'}, pooled over places", v, n))
    for s in ("orange", "blue"):              # per place: the paint centred on that place's own conditions
        for p in sorted({meta[c][0] for c in insc}):
            cs = [c for c in insc if meta[c][0] == p and (s, c) in M]
            if len(cs) < 2:
                continue
            P = np.array([M[(s, c)] for c in cs])
            P = P - P.mean(0)
            rows.append((f"{s} paint at {p} ({', '.join(cs)}); size of its movement (RMS from the place mean) {math.sqrt((P ** 2).sum(1).mean()):.3f}", float(((P @ d) ** 2).sum() / max((P ** 2).sum(), 1e-12)), len(cs)))
    for p, cs in places.items():
        if len(cs) >= 2:
            v, n = share([("table", c) for c in cs])
            rows.append((f"table at {p}", v, n))
    v, n = share([k for k in cen if meta[k[1]][2]])
    rows.append(("brightness 1 points (report only; centred with the in-scope means)", v, n))
    L += [f"### (a) The line, fitted on {npool} centred condition means (brightness 1 out): direction ({d[0]:+.3f}, {d[1]:+.3f}), "
          f"{J['line_angle_deg']:.1f} deg in the plane", "", "| what | share of its movement along the line | points |", "|---|---|---|"]
    L += [f"| {a} | {f(b, 3)} | {c} |" for a, b, c in rows]
    L.append("")
    # spread along / across
    L += ["Movement of the paints, in plane units (standard deviation of the condition means, brightness 1 out):", ""]
    for s in ("orange", "blue"):
        P = np.array([cen[(s, c)][0] for c in insc if (s, c) in cen])
        L.append(f"- {s} paint: along the line {np.std(P @ d):.3f}, across it {np.std(P @ nrm):.3f}")
    L.append("")
    # (b)
    ob = M[("blue", "window_light")] - M[("orange", "window_light")]
    ang_b = math.degrees(math.acos(abs(ob @ d) / np.linalg.norm(ob)))
    per = []
    for c in insc:
        if ("blue", c) in M and ("orange", c) in M:
            v = M[("blue", c)] - M[("orange", c)]
            per.append(math.degrees(math.acos(min(1.0, abs(v @ d) / np.linalg.norm(v)))))
    J["angle_line_vs_orange_to_blue_home"] = ang_b
    J["angle_line_vs_orange_to_blue_median"] = float(np.median(per))
    L += ["### (b) The line against the orange-to-blue direction", "",
          f"- Home daylight (`window_light`): blue paint minus orange paint is {np.linalg.norm(ob):.3f} long; its angle to the line is **{ang_b:.1f} deg** (the report guessed 13).",
          f"- Per condition (brightness 1 out): median {np.median(per):.1f} deg, range {min(per):.1f} to {max(per):.1f}.", ""]
    # (c)
    L += ["### (c) The coordinate ACROSS the line: orange paint against the wood table", "",
          "Per wood-desk condition: pixels as (log (R+8)/(G+8), log (B+8)/(G+8)) (the offset of `contrast.features`), projected on "
          "the normal of the line. Error = the smaller balanced error of the best single threshold (0 = apart, 0.5 = no separation). "
          "For comparison the same along the line, and the plain hue-like angle is not used. Means: orange paint and table, across.", "",
          "| condition | orange pixels | wood pixels | error across | error along | orange mean across | wood mean across |", "|---|---|---|---|---|---|---|"]
    P = np.load(PIX)
    by = defaultdict(lambda: {"orange": [], "table": []})
    stems_c = {}
    for r in B:
        stems_c[r["stem"]] = r["condition"]
    for r in TP:
        stems_c[r["stem"]] = r["condition"]
    for k in P.files:
        stem, s = k.split("|")
        if s == "orange" and stem in SKIP_PIX:
            continue
        if s in ("orange", "table") and stems_c.get(stem, "").endswith("_wood") and len(P[k]):
            by[stems_c[stem]][s].append(P[k])
    res = {}
    for c in sorted(by):
        o = np.concatenate(by[c]["orange"]) if by[c]["orange"] else np.zeros((0, 2))
        t = np.concatenate(by[c]["table"]) if by[c]["table"] else np.zeros((0, 2))
        if len(o) == 0 or len(t) == 0:
            continue
        e_n = best_err(o @ nrm, t @ nrm)
        e_d = best_err(o @ d, t @ d)
        res[c] = e_n
        L.append(f"| {c}{' (b1)' if c in ('lampcool1_wood', 'lampmid1_wood', 'lampwarm1_wood') else ''} | {len(o)} | {len(t)} | {e_n:.3f} | {e_d:.3f} | {np.mean(o @ nrm):+.3f} | {np.mean(t @ nrm):+.3f} |")
    J["wood_error_across"] = res
    L.append("")
    fired = pooled < 0.80 or so["orange"] < 0.70 or so["blue"] < 0.70
    J["rank3_shares"] = {"pooled": pooled, **so}
    J["rank3_stop_fired"] = bool(fired)
    L += ["### Rank 3's stop condition (PREREG: stop if pooled share < 0.80, or orange or blue paint share < 0.70)", "",
          f"- pooled {pooled:.3f}; orange paint {so['orange']:.3f}; blue paint {so['blue']:.3f}.",
          f"- **{'FIRED: rank 3 stops' if fired else 'did not fire'}.**", ""]


def best_err(a, b):
    """Balanced error of the best single threshold between two 1-D samples (either side)."""
    v = np.concatenate([a, b])
    lab = np.concatenate([np.ones(len(a)), np.zeros(len(b))])
    o = np.argsort(v, kind="stable")
    lab = lab[o]
    ca = np.concatenate([[0], np.cumsum(lab)]) / len(a)          # share of a at or below each cut
    cb = np.concatenate([[0], np.cumsum(1 - lab)]) / len(b)
    e1 = 0.5 * (ca + (1 - cb))                                    # a below the cut called b ... a above
    e2 = 0.5 * ((1 - ca) + cb)
    return float(min(e1.min(), e2.min()))


def main(variant: str = "fixed"):
    """``variant``: "prereg" = the clean barrels exactly as PREREG.md words them (a box touching the frame's SIDE is out);
    "fixed" (the default) = also a box touching the frame's top or bottom (close-ups cut by the frame: the predicted
    bands then sit on the wrong rows). The fix was made AFTER the first tables showed every large orange outlier to be
    such a close-up; both are written (TABLES_prereg.md, TABLES.md)."""
    B = read("barrels.csv")
    if variant == "fixed":
        for r in B:
            y0, y1 = [float(v) for v in str(r["bbox"]).split()][1::2]
            r["cut_tb"] = y0 <= 1 or y1 >= 479
            if r["clean"] and r["cut_tb"]:
                SKIP_PIX.add(r["stem"])          # its paint pixel samples hold a wrong band: the frame's samples are left out
            r["clean"] = bool(r["clean"] and not r["cut_tb"])
    C = read("candidates.csv")
    TP = read("tables_px.csv")
    traps = json.load(open(HERE / "traps.json"))
    L = [f"# R6 part 0: the measuring tables, variant `{variant}` (made by `measure13.py tables`; definitions in PREREG.md)", "",
         ("Variant `fixed`: a barrel whose box touches the frame's top or bottom is not clean (a close-up cut by the frame; its "
          "predicted bands sit on the wrong rows). This was decided AFTER the `prereg` tables showed it: see MEASURE.md." if variant == "fixed"
          else "Variant `prereg`: clean exactly as PREREG.md words it (only the frame's SIDES excluded). Close-ups cut by the frame's "
          "bottom are in, with their bands on the wrong rows: see MEASURE.md."), "",
         f"{len({r['stem'] for r in TP})} train frames, {len(B)} boxed barrels ({sum(1 for r in B if r['clean'])} clean and readable), "
         f"{len(C)} stage 11 candidates at the floor 0.6. (b1) = brightness 1, out of every fitted or stop number.", ""]
    J = {}
    rank1(B, C, traps, L, J)
    rank3(B, TP, L, J)
    tag = "" if variant == "fixed" else "_prereg"
    (HERE / f"TABLES{tag}.md").write_text("\n".join(L) + "\n")
    (HERE / f"numbers{tag}.json").write_text(json.dumps(J, indent=1, default=float))
    print("\n".join(L))
