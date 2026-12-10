# R6 body: the checks (train frames; check.py; brightness 1 out of the flicker numbers)

found = placements found (of 219), clean photo. Seeds: verdict and change in found on photo-noise seeds 1-6.
Off a barrel = boxes not on their barrel (per arrangement). Empty = boxes on clean empty frames / with clutter.
Flicker (still frames, 11 runs, brightness 1 left out): share of flickering barrels, shown on/off, shown jumps: version (base).

| version | base | clean verdict | found | seeds | gate | flicker share | shown on/off | shown jumps | off a barrel | empty clean / clutter |
|---|---|---|---|---|---|---|---|---|---|---|
| today_q2p | today | PASS | 168.08 -> 174.24 (+6.17; 16 gained / 0 lost) | NCD +1.81, NCD +3.17, NCD +2.81, NCD +2.92, PASS +5.92, NCD +3.81 | PASS | 0.151 (0.1535) | 18 (17) | 90 (89) | 3.02 -> 3.02 | 0 / 0.0 -> 0.0 |
| today_q2g | today | FAIL | 168.08 -> 166.52 (-1.56; 3 gained / 23 lost) | FAIL -3.89, FAIL -3.78, FAIL -2.78, FAIL -2.53, FAIL -2.67, FAIL -2.67 | FAIL (2 protected set(s) worse by more than the margin (BATHROOM, WOODDESK). This change must not become the default as it is.) | 0.1526 (0.1535) | 20 (17) | 87 (89) | 3.02 -> 3.66 | 0 / 0.0 -> 1.0 |
| R1_q2p | R1 | PASS | 177.67 -> 184.33 (+6.67; 15 gained / 0 lost) | NCD +1.31, NCD +3.67, NCD +2.31, NCD +2.42, NCD +5.42, NCD +3.31 | PASS | 0.1124 (0.1108) | 22 (23) | 52 (51) | 3.72 -> 3.72 | 0 / 0.0 -> 0.0 |
| R1_q2g | R1 | FAIL | 177.67 -> 174.53 (-3.14; 1 gained / 26 lost) | FAIL -4.14, FAIL -2.14, FAIL -4.25, FAIL -1.03, FAIL -1.14, FAIL -1.25 | FAIL (1 protected set(s) worse by more than the margin (BATHROOM). This change must not become the default as it is.) | 0.1276 (0.1108) | 29 (23) | 52 (51) | 3.72 -> 4.61 | 0 / 0.0 -> 1.0 |
| N10S1_q2p | N10S1 | NO CLEAR DIFFERENCE | 189.17 -> 190.61 (+1.44; 8 gained / 0 lost) | NCD +0.86, NCD +3.22, NCD +1.86, NCD +0.86, NCD +0.97, NCD +0.86 | PASS | 0.1281 (0.1386) | 28 (31) | 61 (57) | 2.72 -> 2.72 | 0 / 0.45 -> 0.45 |
| N10S1_q2g | N10S1 | NO CLEAR DIFFERENCE | 189.17 -> 189.17 (+0.00; 2 gained / 2 lost) | NCD -0.22, NCD -1.00, NCD +0.89, NCD -1.22, NCD +2.89, NCD +2.89 | FAIL (1 protected set(s) worse by more than the margin (GLASS). This change must not become the default as it is.) | 0.1429 (0.1386) | 36 (31) | 57 (57) | 2.72 -> 4.83 | 0 / 0.45 -> 2.45 |
