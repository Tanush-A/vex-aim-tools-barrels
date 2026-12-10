# Where the time goes: R1A (29 frames, cProfile; cumulative time per function, share of the whole)

A function's time includes what it calls (``stack.run`` is one whole pass; ``contrast_mask`` holds ``respond``, ``find``, ``measure``, ``paint``).
The profiler slows plain-Python loops more than numpy calls: read the shares, not the ms.

| function | calls per frame | ms per frame | share |
|---|---|---|---|
| stack.run | 2.0 | 3240.1 | 100 % |
| corr.exposure_then_half_gray | 1.0 | 158.2 | 5 % |
| pipeline.from_image | 1.0 | 69.3 | 2 % |
| pipeline.segment | 2.0 | 191.8 | 6 % |
| detector.detect | 3.1 | 861.3 | 27 % |
| contrast.contrast_mask | 2.0 | 380.5 | 12 % |
| contrast.respond | 4.0 | 777.9 | 24 % |
| contrast.find | 4.0 | 73.1 | 2 % |
| contrast.features | 0.5 | 8.4 | 0 % |
| contrast.measure | 1.0 | 2.6 | 0 % |
| contrast.paint | 1.0 | 3.3 | 0 % |
| gaps.edge_response | 2.0 | 304.9 | 9 % |
| stage12.run | 2.0 | 1070.0 | 33 % |
| stage12.paint_feat | 1.1 | 769.9 | 24 % |
| stage12.guard | 0.2 | 3.4 | 0 % |
| addonly.merge | 1.0 | 0.2 | 0 % |
| whole version | 1 | 3243.1 | 100 % |
