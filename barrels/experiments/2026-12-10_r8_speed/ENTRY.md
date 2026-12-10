# R8, measuring step: time per frame of the candidates (2026-12-10)

Measuring only; nothing changed. `time_versions.py`: all 261 non-test train frames, one process, OpenCV's default
threads, machine quiet (load about 4). A version that remembers frames is timed on a still scene: reset, the photo
twice, the third call timed. Profile: C1s on 80 frames (`results/2026-12-10_r8_speed/profile_C1s.txt`).

| version | mean ms | median | 90th percentile | max | frames a second |
|---|---|---|---|---|---|
| today | 79 | 69 | 121 | 198 | 12.6 |
| R1 | 219 | 228 | 349 | 454 | 4.6 |
| C1 | 293 | 307 | 434 | 557 | 3.4 |
| C1s | 298 | 311 | 436 | 578 | 3.4 |
| C1s_bx | 297 | 310 | 439 | 541 | 3.4 |

Where C1s's time goes, per frame under the profiler (281 ms): stage 12 about 95 ms (its painting step 76 ms, the
colour distance alone 50 ms); stage 11's contrast response about 86 ms, because it is computed 4 times on the same
picture (the stack, the body proposer's second detect, the cutout, the half check); the detector about 52 ms; the cutout
36 ms; the body proposer 26 ms; the median of 3 frames 10 ms.

Takeaway: C1s is 3.8 times slower than today. The still camera's window of 3 frames then takes about 1 second to fill
once the robot stops. The first speed step is plain: compute stage 11's response once per picture and share it
(identical boxes by construction, about 60 ms). Then stage 12's colour distance. Not built: R8 is last, and the
candidate is not chosen yet.
