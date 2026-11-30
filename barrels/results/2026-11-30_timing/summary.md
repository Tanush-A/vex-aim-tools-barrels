# Stage times, pipeline.detect_frame, 154 ordinary train frames (3 reps, median kept)

Machine: Apple M1 Pro, Python 3.13.9, numpy 2.5.3. Boxes identical to an untimed run: yes.

| stage | mean ms | median ms | 90th pct ms | worst ms | share of total |
|---|---|---|---|---|---|
| color step (segment) | 12.0 | 11.7 | 12.6 | 27.7 | 11 % |
| det:sandwiches | 8.9 | 8.7 | 9.1 | 13.8 | 8 % |
| det:find_pieces | 15.5 | 6.3 | 44.6 | 97.1 | 15 % |
| det:find_stripes | 7.8 | 6.6 | 18.0 | 33.0 | 7 % |
| det:boxes_from_stripes | 0.3 | 0.2 | 0.7 | 2.3 | 0 % |
| det:closeup_pieces | 0.0 | 0.0 | 0.0 | 0.1 | 0 % |
| det:drop_seen_through (5) | 1.5 | 0.0 | 5.8 | 28.2 | 1 % |
| det:caps_behind | 4.0 | 3.2 | 6.2 | 34.9 | 4 % |
| det:post_pairs | 0.0 | 0.0 | 0.1 | 0.2 | 0 % |
| det:half_stripes | 1.7 | 1.6 | 2.2 | 6.5 | 2 % |
| det:drop_seen_through (9) | 1.5 | 0.0 | 6.1 | 27.8 | 1 % |
| det:drop_single_reading | 0.0 | 0.0 | 0.0 | 0.1 | 0 % |
| contrast:respond | 32.8 | 32.4 | 34.1 | 67.1 | 31 % |
| contrast:find | 2.5 | 2.5 | 2.9 | 3.9 | 2 % |
| contrast:features | 0.9 | 0.0 | 4.0 | 4.7 | 1 % |
| contrast:measure | 0.2 | 0.0 | 1.0 | 1.7 | 0 % |
| contrast:paint | 0.4 | 0.0 | 1.3 | 5.8 | 0 % |
| contrast:detector re-run | 13.1 | 0.0 | 61.2 | 125.4 | 12 % |
| contrast (stage 11) total | 50.3 | 35.3 | 105.6 | 169.1 | 48 % |
| TOTAL detect_frame | 105.3 | 86.0 | 167.8 | 287.5 | 100 % |

Slowest frame: 4A8B_lampmid3_bathtile_core_01 (287 ms).
