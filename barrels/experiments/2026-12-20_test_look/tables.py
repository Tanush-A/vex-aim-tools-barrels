#!/usr/bin/env python3
"""The tables of the 2026-12-20 test look, from numbers.json (opens no frame).

    python barrels/experiments/2026-12-20_test_look/tables.py [--dir DIR]

Writes tables.md beside numbers.json: the headline (brightness 1 out), the frames with a vendor file, per place with
normal and harsh light apart, how tight the boxes are, brightness 1 apart, and the lines of the plan's decision rule.
"photo" = the photo itself; "old noise" / "camera noise" = the mean of six re-shot copies under the judge's noise and
under the camera-matched noise, with the lowest and highest copy in brackets. The reading goes into summary.md by hand.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-20_test_look"
OURS = ("Current", "No-correction", "With-correction")
TIGHT = (("right_on", "right on"), ("slightly_off", "counts, slightly off"), ("too_far_off", "on the barrel, too far off to count"),
         ("wrong_color", "wrong color"), ("missed", "missed"))
MARGIN = {"found": -4.75, "place": -1.00, "extra": 6.17}      # results/baseline/margins.json, measured on the train frames


def g(x) -> str:
    return f"{x:g}" if isinstance(x, float) else str(x)


def noise(b: dict, n: str, key: str, how: str = "mean") -> str:
    v = [c[key] for c in b["noise"][n] if c is not None]
    if not v:
        return "–"
    if how == "max":
        return g(max(v))
    return f"{sum(v) / len(v):.2f} [{g(min(v))} to {g(max(v))}]"


def three(b: dict, key: str, how: str = "mean") -> str:
    return f"{g(b['clean'][key])} / {noise(b, 'old', key, how)} / {noise(b, 'cal', key, how)}" if "noise" in b else f"{g(b['clean'][key])} / – / –"


def empty(b: dict) -> str:
    c = b["clean"]
    if "noise" not in b:
        return f"{c['clean_empty']} + {g(c['cluttered_empty_w'])}"
    return (f"{c['clean_empty']} + {g(c['cluttered_empty_w'])} / {noise(b, 'old', 'clean_empty', 'max')} + {noise(b, 'old', 'cluttered_empty_w')} / "
            f"{noise(b, 'cal', 'clean_empty', 'max')} + {noise(b, 'cal', 'cluttered_empty_w')}")


def rows(blocks: dict, label: str = "") -> list[str]:
    out = []
    for arm, b in blocks.items():
        if b is None:
            continue
        c = b["clean"]
        out.append(f"| {label} | {c['frames']} | {c['placements']} | {arm} | {three(b, 'found_w')} | {c['found']} of {c['barrels']} | {c['off']} | {c['missed']} | "
                   f"{three(b, 'extra_w')} | {empty(b)} |")
        label = ""
    return out


HEAD = ["| group | frames | placements | version | found per placement: photo / old noise / camera noise | found per frame | on the barrel, too far off | missed | "
        "boxes off a barrel, per arrangement: photo / old noise / camera noise | boxes on empty frames, clean + cluttered: photo / old noise / camera noise |",
        "|---|---:|---:|---|---|---|---:|---:|---|---|"]


def tight_rows(blocks: dict, label: str) -> list[str]:
    out = []
    for arm, b in blocks.items():
        if b is None:
            continue
        t, n = b["tight"], sum(b["tight"].values())
        out.append(f"| {label} | {arm} | " + " | ".join(str(t[k]) for k, _ in TIGHT) + f" | {n} |")
        label = ""
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(OUT))
    d = Path(ap.parse_args().dir)
    N = json.loads((d / "numbers.json").read_text()); G = N["groups"]
    scope = "in scope (brightness 1 out)"
    L = [f"# The test look of 2026-12-20: tables ({N['split']} frames; code at {N['git']})", "",
         f"{N['frames']} frames, {N['in_scope']} in scope (brightness 1 out), {N['vendor_frames']} with a vendor file ({N['vendor_in_scope']} in scope). "
         "Three numbers in one cell: the photo itself / the mean of six re-shot copies under the judge's noise / the same under the camera-matched noise, "
         "lowest and highest copy in brackets. The vendor has no noise copies. Boxes on clean empty frames under noise: the worst of six copies.", "",
         "## 1. Headline: every frame in scope (brightness 1 out)", ""] + HEAD
    for name in (scope, "normal light", "harsh light"):
        if name in G["total"]:
            L += rows(G["total"][name]["all"], name)
    L += ["", "## 2. The frames with a vendor file, the vendor beside ours", ""] + HEAD
    for name in (scope, "normal light", "harsh light"):
        if name in G["total"] and G["total"][name]["vendor_frames"]:
            L += rows(G["total"][name]["vendor_frames"], name)
    L += ["", "## 3. Per place, normal and harsh light apart", "", "Every frame in scope; the vendor row counts only the frames of that group that have a vendor file (its frame count says how many).", ""] + HEAD
    for name, r in G["place_light"].items():
        L += rows(r["all"], name)
        if r["vendor_frames"] and r["vendor_frames"].get("vendor"):
            L += rows({"vendor": r["vendor_frames"]["vendor"]}, f"{name}, vendor frames")
    L += ["", "## 4. How tight the boxes are (the photo itself, per true barrel in view)", "",
          f"Right on: overlap at least {N['right_on']['iou']} and the bottom edge within {100 * N['right_on']['bottom_frac']:g} % of the barrel's height "
          f"(never less than {N['right_on']['bottom_min_px']:g} px). Counts, slightly off: the strict rule holds (overlap at least 0.5, bottom within a tenth) but not that. "
          "On the barrel, too far off: a box of its color sits on it and fails the strict rule. Wrong color: only a box of the other color sits on it.", "",
          "| group | version | " + " | ".join(t for _, t in TIGHT) + " | barrels |", "|---|---|" + "---:|" * (len(TIGHT) + 1)]
    for name in (scope, "normal light", "harsh light"):
        if name in G["total"]:
            L += tight_rows(G["total"][name]["all"], name)
    for name in (scope,):
        if G["total"][name]["vendor_frames"]:
            L += tight_rows(G["total"][name]["vendor_frames"], "frames with a vendor file, in scope")
    b1 = "brightness 1 (out of scope)"
    if b1 in G["total"] and any(G["total"][b1]["all"].values()):
        L += ["", "## 5. Brightness 1, reported apart (out of scope, in no number above)", ""] + HEAD + rows(G["total"][b1]["all"], b1)
    L += ["", "## 6. The plan's decision rule: each candidate against Current, the photo itself, in scope", "",
          f"Margins as measured on the train frames: found {MARGIN['found']} placements, any one place {MARGIN['place']}, boxes off a barrel +{MARGIN['extra']}, "
          "and no box on a clean empty frame.", "", "| candidate | found, Current → candidate | worst place (change) | boxes off a barrel, Current → candidate | boxes on clean empty frames | not worse than Current by the rule |", "|---|---|---|---|---|---|"]
    base = G["total"][scope]["all"]["Current"]["clean"]
    for arm in OURS[1:]:
        c = G["total"][scope]["all"][arm]["clean"]
        dp = {p: round(r["all"][arm]["clean"]["found_w"] - r["all"]["Current"]["clean"]["found_w"], 2) for p, r in G["place"].items()}
        wp = min(dp, key=dp.get)
        ok = (c["found_w"] - base["found_w"] >= MARGIN["found"] and dp[wp] >= MARGIN["place"] and c["extra_w"] - base["extra_w"] <= MARGIN["extra"]
              and c["clean_empty"] == 0)
        L.append(f"| {arm} | {g(base['found_w'])} → {g(c['found_w'])} of {c['placements']} ({c['found_w'] - base['found_w']:+.2f}) | {wp} ({dp[wp]:+.2f}) | "
                 f"{g(base['extra_w'])} → {g(c['extra_w'])} ({c['extra_w'] - base['extra_w']:+.2f}) | {c['clean_empty']} | {'yes' if ok else 'NO'} |")
    (d / "tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:14])); print(f"... {len(L)} lines -> {d / 'tables.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
