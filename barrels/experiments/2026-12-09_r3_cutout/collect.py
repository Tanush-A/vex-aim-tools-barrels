"""The result tables of R3 from results/versions/<name>/ (judge_vs_<base>.json, gate.md, flicker.json), as markdown.
``python collect.py R3_today R3_R1 R3_N10S1 [--more R3c_today,...]``. Reads only."""
import argparse
import json
from pathlib import Path

R = Path(__file__).resolve().parents[2] / "results" / "versions"
FL = [("flickering", "flickering"), ("ever_found", "ever found"), ("share", "share"), ("edge_moves_over_10", "edges moving over 10 %"),
      ("shown_onoff", "shown on/off"), ("shown_jumps", "shown jumps"), ("found_mean", "found, mean of 11"), ("stray_mean", "off a barrel, mean"),
      ("clean_empty", "on clean empty frames, 11 runs")]


def base_of(n):
    return n.split("_", 1)[1]


def jrow(n, base):
    p = R / n / f"judge_vs_{base}.json"
    if not p.exists():
        return None
    j = json.loads(p.read_text())
    c, ns = j["clean"], j["noise"]
    d = [x["d_found"] for x in ns]
    return (f"| {n} | {base} | {c['verdict']} | {c['base_found']} → {c['found']} ({c['d_found']:+.2f}) | {c['gained']} / {c['lost']} | {c['base_extra']} → {c['extra']} | "
            f"{c['clean_empty']} | {c['base_cluttered_empty']} → {c['cluttered_empty']} | {min(d):+.2f} / {sum(d) / len(d):+.2f} / {max(d):+.2f} | "
            f"{', '.join(x['verdict'] for x in ns)} | {sum(x['base_extra'] for x in ns) / len(ns):.2f} → {sum(x['extra'] for x in ns) / len(ns):.2f} | {max(x['clean_empty'] for x in ns)} |"), j


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--more", default="")
    a = ap.parse_args()
    more = list(filter(None, a.more.split(",")))
    print("## The pass rule (clean frames and six photo-noise seeds)\n")
    print("| version | against | clean verdict | found of 219 | gained / lost | boxes off a barrel | on clean empty | on cluttered empty | seeds: min / mean / max change | seed verdicts | off a barrel, mean of seeds | clean empty, worst seed |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    keep = {}
    for n in a.names + more:
        for base in dict.fromkeys([base_of(n)] + (["today"] if n in a.names else [])):
            r = jrow(n, base)
            if r:
                print(r[0])
                keep[(n, base)] = r[1]
    print("\n## The gate (against the stored baseline of today)\n")
    for n in a.names:
        p = R / n / "gate.md"
        if p.exists():
            print(f"- {n}: " + "; ".join(l for l in p.read_text().splitlines() if l.startswith("RESULT")))
    print("\n## By place, clean frames (found per placement; boxes off a barrel)\n")
    for n in a.names:
        j = keep.get((n, base_of(n)))
        if not j:
            continue
        c = j["clean"]
        print(f"\n{n} against {base_of(n)}\n\n| place | found | boxes off a barrel | off a barrel, mean of six seeds |\n|---|---|---|---|")
        for p, (b, v) in c["places"].items():
            e = c.get("extra_places", {}).get(p, ["", ""])
            se = [x.get("extra_places", {}).get(p, [0, 0]) for x in j["noise"]]
            print(f"| {p} | {b} → {v} | {e[0]} → {e[1]} | {sum(x[0] for x in se) / len(se):.2f} → {sum(x[1] for x in se) / len(se):.2f} |")
    print("\n## Flicker on still frames, brightness 1 left out (11 runs a frame)\n")
    print("| version | " + " | ".join(t for _, t in FL) + " |")
    print("|" + "---|" * (len(FL) + 1))
    seen = []
    for n in a.names:
        for v in (base_of(n), n):
            p = R / v / "flicker.json"
            if v in seen or not p.exists():
                continue
            seen.append(v)
            s = json.loads(p.read_text())["summary"]["in_scope"]
            print(f"| {v} | " + " | ".join(str(s[k]) for k, _ in FL) + " |")


if __name__ == "__main__":
    main()
