# Retrieval eval: `best+rerank-medcpt+alias+blend@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.66 | 0.88 | 0.91 | 0.92 | 0.92 | 0.78 |
| exact | 22 | 0.73 | 0.95 | 1.00 | 1.00 | 1.00 | 0.81 |
| abbrev | 17 | 0.76 | 0.94 | 0.94 | 0.94 | 0.94 | 0.84 |
| lay | 26 | 0.58 | 0.81 | 0.81 | 0.85 | 0.85 | 0.66 |
| specific | 11 | 0.73 | 0.82 | 0.91 | 0.91 | 0.91 | 0.78 |
| combo | 10 | 0.45 | 0.85 | 0.90 | 0.95 | 0.95 | 0.90 |

Latency per query: mean 845 ms, p95 1314 ms (CPU)

## Misses at k=5 (12 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041A, S72.041P, S72.041S |
| n006 | abbrev | s/p stent | Z95.5 | Z93.2, Z98.3, Z93.0 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.141S |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXD, S14.9XXA, S14.4XXD |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, R94.6 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I11.9, I13.2 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, E11.622, L97.211 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.200, K35.32, K35.210 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.221A, S61.221S, S61.311A |
| n045 | lay | left ear infection | H66.92 | H60.92, H60.02, H60.91 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M79.604, M25.571 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B18, F03.918 |
