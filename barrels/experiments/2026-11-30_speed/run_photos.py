"""Every non-test train frame through pipeline.detect_frame (contrast on): boxes + contrast log. usage: <src> <out.json>"""
import sys, json, hashlib; sys.path.insert(0, sys.argv[1])
from barrels import pipeline as pl, judge as jg
assert pl.__file__.startswith(sys.argv[1])
fr = jg.train_frames(); stems = fr["ordinary"] + fr["extreme"] + fr["excluded"]; jg.require_train(stems)
res = {}
for st in stems:
    log = []
    b = pl.detect_frame(jg.load_frame(st), log=log)
    res[st] = {"boxes": [[int(p.color), [int(v) for v in p.bbox], sorted(p.flags), p.source, round(float(p.confidence), 6)] for p in b],
               "log": json.loads(json.dumps(log, default=str))}
json.dump(res, open(sys.argv[2], "w"))
print(len(res), "frames", sum(len(v["boxes"]) for v in res.values()), "boxes", hashlib.sha256(json.dumps({k: v["boxes"] for k, v in res.items()}, sort_keys=True).encode()).hexdigest()[:16])
