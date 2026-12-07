# Retrieval eval: `best+rerank-minilm+alias+blend@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.66 | 0.83 | 0.89 | 0.92 | 0.92 | 0.77 |
| exact | 22 | 0.82 | 0.95 | 1.00 | 1.00 | 1.00 | 0.88 |
| abbrev | 17 | 0.82 | 0.88 | 0.94 | 0.94 | 0.94 | 0.86 |
| lay | 26 | 0.50 | 0.73 | 0.77 | 0.85 | 0.85 | 0.60 |
| specific | 11 | 0.64 | 0.82 | 0.91 | 0.91 | 0.91 | 0.70 |
| combo | 10 | 0.45 | 0.75 | 0.85 | 0.95 | 0.95 | 0.88 |

Latency per query: mean 408 ms, p95 570 ms (CPU)

## Misses at k=5 (17 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041K, S72.041A, S72.041P |
| n006 | abbrev | s/p stent | Z95.5 | Z98.818, Z98.810, Z98.3 |
| n017 | lay | stomach flu | A08.4 | K31.89, K31.9, K31.0 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.140D |
| n020 | lay | blood clot in left leg deep veins | I82.402 | I82.4Y2, I82.4Z2, I82.5Z2 |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXD, S14.9XXA, S14.4XXD |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, E06.0 |
| n025 | abbrev | CHF | I50.9 | I50.23, I50.42, I50.22 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I13.0, I11.9 |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I12.9, I13.0, I13.10 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.22, E10.22, E11.29 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, E11.622, L97.311 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.200, K35.210, K35.32 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.221D, S61.221S, S61.211D |
| n045 | lay | left ear infection | H66.92 | H60.92, H60.392, H68.002 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M79.601, M79.604 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, G30.0, F03.B18 |
