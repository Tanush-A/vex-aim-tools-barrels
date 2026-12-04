"""A page of every train frame, two arms side by side (the saved boxes of quick.py), for looking: normal light first,
then harsh light, then the three dimmest wood sets (not a target, 2026-12-04). Thick boxes: the detector's, in the
barrel's color. Thin white: the true barrels. A red inner line: a wrong box. Pictures given with --extra (not in our
data, no labels) come first, run live through both arms.

    python gallery.py base N10 OUTDIR --names today new --extra a.png b.png"""
import argparse, json, sys
from collections import Counter, defaultdict
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A
from barrels import counting as ct, judge as jg, pipeline as pl
from barrels.detect_types import Barrel
R = Path(__file__).resolve().parents[2] / "results" / "2026-12-04_color"
NORMAL = ["window_light", "campus_light", "window_abpwhite", "both_abpgray", "window_glass"]
DIM1 = ["lampcool1_wood", "lampmid1_wood", "lampwarm1_wood"]
NOTE = {"window_light": "home, white table, daylight", "campus_light": "campus study room, white table",
        "window_abpwhite": "campus, white table, daylight, the heavy occlusion set", "both_abpgray": "campus, glossy gray table, daylight",
        "window_glass": "home, glossy glass table, daylight", "window_black": "home, black table, daylight glare",
        "overheaddim_palewood": "campus, pale wood, weak ceiling light"}
COL = {1: (0, 140, 255), 2: (255, 120, 0)}


def note(c):
    if c in NOTE:
        return NOTE[c]
    k = c[4:].split("_")
    surf = {"wood": "wood desk", "bathtile": "bathroom tile", "glass": "glass table", "ottoman": "black ottoman"}[k[1]]
    return f"desk lamp only, {''.join(ch for ch in k[0] if ch.isalpha())} light, brightness {''.join(ch for ch in k[0] if ch.isdigit())} of 6, {surf}"


def draw(bgr, boxes, gts, states):
    im = bgr.copy()
    for g in gts:
        cv2.rectangle(im, tuple(g.bbox[:2]), tuple(g.bbox[2:]), (255, 255, 255), 1)
    for b, s in zip(boxes, states):
        x0, y0, x1, y1 = b.bbox
        cv2.rectangle(im, (x0, y0), (x1, y1), COL.get(b.color, (0, 255, 0)), 4)
        if s not in ("found", "off"):
            cv2.rectangle(im, (x0 + 5, y0 + 5), (x1 - 5, y1 - 5), (0, 0, 255), 2)
    return cv2.resize(im, (320, 240), interpolation=cv2.INTER_AREA)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a"); ap.add_argument("b"); ap.add_argument("out")
    ap.add_argument("--names", nargs=2, default=None); ap.add_argument("--extra", nargs="*", default=[])
    a = ap.parse_args()
    arms = (a.a, a.b)
    names = dict(zip(arms, a.names or arms))
    out = Path(a.out); (out / "img").mkdir(parents=True, exist_ok=True)
    BX = {x: json.loads((R / f"boxes_{x}.json").read_text()) for x in arms}
    stems = sorted(BX[a.a]); truth = jg.load_truth(stems)
    rows = []
    for s in stems:
        f = jg.load_frame(s); gts = truth.gts[s]
        r = {"stem": s, "n": len(gts), "cond": next(iter(ct.group_stems([s], "condition")))}
        for x in arms:
            bs = [Barrel(color=c, bbox=tuple(b), confidence=1.0) for c, b, _ in BX[x][s]]
            fc = ct.classify_frame(s, bs, gts, truth.clean[s])
            cv2.imwrite(str(out / "img" / f"{s}_{x}.jpg"), draw(np.asarray(f.bgr), bs, gts, fc.boxes), [cv2.IMWRITE_JPEG_QUALITY, 80])
            r[x] = {"found": fc.n_gt("found"), "off": fc.n_gt("off"), "extra": fc.extra}
        rows.append(r)
    extra = ""
    for p in a.extra:
        bgr = cv2.imread(p); f = pl.Frame.from_image(bgr); nm = Path(p).stem; figs = ""
        for x in arms:
            bs = list(A.make(x)(f))
            cv2.imwrite(str(out / "img" / f"x_{nm}_{x}.jpg"), draw(bgr, bs, [], ["found"] * len(bs)), [cv2.IMWRITE_JPEG_QUALITY, 85])
            print(nm, x, [(b.color, b.bbox, b.source) for b in bs])
            figs += f"<figure><img src='img/x_{nm}_{x}.jpg'><figcaption>{names[x]}: {len(bs)} box{'es' if len(bs) != 1 else ''}</figcaption></figure>"
        extra += f"<div class='fr nok'><div class=name>{nm}</div><div class=pair>{figs}</div></div>"

    def res(r, x):
        v = r[x]; miss = r["n"] - v["found"] - v["off"]
        bits = [f'{v["found"]} of {r["n"]} found']
        if v["off"]: bits.append(f'{v["off"]} loose box')
        if miss: bits.append(f'<b class=bad>{miss} missed</b>')
        if v["extra"]: bits.append(f'<b class=bad>{v["extra"]} wrong box</b>')
        return ", ".join(bits)

    def perfect(r, x): return r[x]["found"] == r["n"] and r[x]["extra"] == 0
    by = defaultdict(list)
    for r in rows: by[r["cond"]].append(r)
    harsh = sorted(c for c in by if c not in NORMAL and c not in DIM1)

    def summary(conds):
        t = "<table class=sum><tr><th>condition</th><th>frames</th><th>barrels</th>" + "".join(f"<th>{names[x]}: found</th><th>{names[x]}: wrong boxes</th><th>{names[x]}: perfect frames</th>" for x in arms) + "</tr>"
        tot = Counter()
        for c in conds:
            rs = by[c]; n = sum(r["n"] for r in rs); tot.update(fr=len(rs), n=n)
            t += f"<tr><td><a href='#{c}'>{note(c)}</a></td><td>{len(rs)}</td><td>{n}</td>"
            for x in arms:
                fd, ex, pf = sum(r[x]["found"] for r in rs), sum(r[x]["extra"] for r in rs), sum(perfect(r, x) for r in rs)
                tot.update({f"f{x}": fd, f"e{x}": ex, f"p{x}": pf}); t += f"<td>{fd}</td><td>{ex}</td><td>{pf}</td>"
            t += "</tr>"
        t += f"<tr class=tot><td>all</td><td>{tot['fr']}</td><td>{tot['n']}</td>" + "".join(f"<td>{tot['f' + x]} ({100 * tot['f' + x] // max(1, tot['n'])}%)</td><td>{tot['e' + x]}</td><td>{tot['p' + x]}</td>" for x in arms) + "</tr></table>"
        return t

    def section(c):
        s = f"<h3 id='{c}'>{note(c)} <span class=tag>{c}</span></h3>"
        for r in by[c]:
            ok = all(perfect(r, x) for x in arms)
            changed = r[arms[0]] != r[arms[1]]
            s += (f"<div class='fr {'ok' if ok else 'nok'} {'chg' if changed else 'same'}'><div class=name>{r['stem']}</div><div class=pair>"
                  + "".join(f"<figure><img loading=lazy src='img/{r['stem']}_{x}.jpg'><figcaption>{names[x]}: {res(r, x)}</figcaption></figure>" for x in arms) + "</div></div>")
        return s
    page = f"""<!doctype html><html><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Barrel Gallery 2</title><style>
:root{{--bg:#fafaf8;--fg:#222;--mut:#777;--card:#fff;--line:#ddd;--bad:#c62828}}
@media (prefers-color-scheme:dark){{:root{{--bg:#161616;--fg:#eee;--mut:#999;--card:#222;--line:#333;--bad:#ff6b6b}}}}
body{{background:var(--bg);color:var(--fg);font:14px/1.45 -apple-system,system-ui,sans-serif;margin:0 auto;max-width:1100px;padding:16px}}
h2{{margin-top:40px;border-bottom:2px solid var(--line)}} .tag{{color:var(--mut);font-size:12px;font-weight:normal}}
table.sum{{border-collapse:collapse;margin:8px 0 16px;display:block;overflow-x:auto}} .sum td,.sum th{{border:1px solid var(--line);padding:4px 8px;text-align:right}} .sum td:first-child,.sum th:first-child{{text-align:left}} .tot{{font-weight:bold}}
.fr{{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:8px;margin:8px 0}} .nok{{border-left:4px solid var(--bad)}}
.name{{font-family:ui-monospace,monospace;font-size:12px;color:var(--mut)}} .pair{{display:flex;gap:8px;flex-wrap:wrap}}
figure{{margin:0;flex:1 1 300px}} img{{width:100%;max-width:480px;display:block;border-radius:4px}} figcaption{{font-size:13px;margin-top:2px}} .bad{{color:var(--bad)}}
.ctl{{position:sticky;top:0;background:var(--bg);padding:6px 0;z-index:2}} body.only .ok{{display:none}} body.chgonly .same{{display:none}}
</style></head><body>
<h1>Barrel detector, every train frame</h1>
<p>Left: {names[arms[0]]}. Right: {names[arms[1]]}. Thick boxes are the detector's, in the barrel's color. Thin white boxes are the true barrels. A red inner line marks a wrong box. A red left edge marks a frame where either version is not perfect.</p>
<div class=ctl><label><input type=checkbox onchange="document.body.classList.toggle('only',this.checked)"> only frames that are not perfect</label> &nbsp; <label><input type=checkbox onchange="document.body.classList.toggle('chgonly',this.checked)"> only frames where the two differ</label></div>
{'<h2>Pictures not in our data</h2><p>No labels. Never used to choose a number.</p>' + extra if extra else ''}
<h2>Normal light</h2>{summary(NORMAL)}{''.join(section(c) for c in NORMAL)}
<h2>Harsh light: lamps, dim, glare</h2>{summary(harsh)}{''.join(section(c) for c in harsh)}
<h2>The dimmest lamp setting (not a target for now)</h2>{summary(DIM1)}{''.join(section(c) for c in DIM1)}
</body></html>"""
    (out / "index.html").write_text(page)
    print("wrote", out / "index.html")


if __name__ == "__main__":
    main()
