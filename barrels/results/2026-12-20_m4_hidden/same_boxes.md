# M4, step 0: nothing existing moves (2026-12-20)

`find.py` was run on the three existing versions before the code change (`find.json`) and again after it
(`find.py --out find_after.json`, code at 589206a5; the second file was compared and deleted, it held the same boxes).
All 261 clean train photos, brightness 1 included.

| version | frames | frames whose boxes differ | found, the judge's (of 219) | found in scope | every barrel's state the same |
|---|---:|---:|---:|---:|---|
| Current | 261 | 0 | 168.08 -> 168.08 | 172.47 | yes |
| No-correction | 261 | 0 | 187.00 -> 187.00 | 192.50 | yes |
| With-correction | 261 | 0 | 192.61 -> 192.61 | 198.50 | yes |

The reference numbers of the brief (172.5, 192.5, 198.5 in scope; Current 168.08 of 219) are reproduced.
`check.py` also asserts on every run with base `today` that `today` equals `pipeline.detect_frame`.
