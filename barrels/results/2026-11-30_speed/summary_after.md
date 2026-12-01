# Stage times, pipeline.detect_frame, 154 ordinary train frames (3 reps, median kept)

Machine: Apple M1 Pro, Python 3.13.9, numpy 2.5.3. Boxes identical to an untimed run: yes.

| stage | mean ms | median ms | 90th pct ms | worst ms | share of total |
|---|---|---|---|---|---|
| color step (segment) | 11.9 | 11.8 | 12.4 | 23.1 | 15 % |
| det:sandwiches | 9.0 | 8.9 | 9.1 | 14.3 | 11 % |
| det:find_pieces | 4.7 | 3.2 | 10.2 | 31.4 | 6 % |
| det:find_stripes | 7.9 | 6.7 | 18.2 | 33.2 | 10 % |
| det:boxes_from_stripes | 0.3 | 0.2 | 0.7 | 2.2 | 0 % |
| det:closeup_pieces | 0.0 | 0.0 | 0.0 | 0.1 | 0 % |
| det:drop_seen_through (5) | 1.5 | 0.0 | 5.9 | 28.6 | 2 % |
| det:caps_behind | 4.1 | 3.3 | 6.2 | 34.0 | 5 % |
| det:post_pairs | 0.0 | 0.0 | 0.1 | 0.2 | 0 % |
| det:half_stripes | 1.8 | 1.6 | 2.3 | 6.3 | 2 % |
| det:drop_seen_through (9) | 1.6 | 0.0 | 5.9 | 29.3 | 2 % |
| det:drop_single_reading | 0.0 | 0.0 | 0.0 | 0.1 | 0 % |
| contrast:respond | 24.3 | 24.2 | 25.5 | 51.4 | 30 % |
| contrast:find | 2.4 | 2.4 | 2.8 | 3.5 | 3 % |
| contrast:features | 0.9 | 0.0 | 4.1 | 4.6 | 1 % |
| contrast:measure | 0.2 | 0.0 | 1.0 | 1.7 | 0 % |
| contrast:paint | 0.4 | 0.0 | 1.2 | 5.7 | 0 % |
| contrast:detector re-run | 9.5 | 0.0 | 51.2 | 89.1 | 12 % |
| contrast (stage 11) total | 37.9 | 26.9 | 84.2 | 125.3 | 47 % |
| TOTAL detect_frame | 81.3 | 68.5 | 129.4 | 198.9 | 100 % |

Slowest frame: 4A8B_overheaddim_palewood_core_01 (199 ms).
