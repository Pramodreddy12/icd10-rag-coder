# Retrieval eval: `best+rerank-minilm+alias@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.60 | 0.78 | 0.87 | 0.92 | 0.92 | 0.71 |
| exact | 22 | 0.82 | 0.91 | 0.95 | 1.00 | 1.00 | 0.86 |
| abbrev | 17 | 0.76 | 0.88 | 0.88 | 0.94 | 0.94 | 0.80 |
| lay | 26 | 0.42 | 0.62 | 0.77 | 0.85 | 0.85 | 0.52 |
| specific | 11 | 0.55 | 0.82 | 0.91 | 0.91 | 0.91 | 0.65 |
| combo | 10 | 0.40 | 0.75 | 0.85 | 0.95 | 0.95 | 0.82 |

Latency per query: mean 411 ms, p95 574 ms (CPU)

## Misses at k=5 (21 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041K, S72.041R, S72.041G |
| n006 | abbrev | s/p stent | Z95.5 | Z98.810, Z98.82, Z98.3 |
| n017 | lay | stomach flu | A08.4 | K31.9, K31.89, K31.0 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.140D |
| n020 | lay | blood clot in left leg deep veins | I82.402 | I82.4Z2, I82.4Y2, I82.5Z2 |
| n021 | lay | pinched nerve in neck | M54.12 | G58.9, S14.4XXD, S14.9XXD |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, E06.0 |
| n025 | abbrev | CHF | I50.9 | I50.31, I50.32, I50.22 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I13.0, I13.2 |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I13.0, I12.9, I13.10 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, E11.622, L97.421 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.200, K35.31, K35.210 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.311D, S61.211D, S61.221D |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.37, Z68.35 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | Z77.22, Z57.31, O99.334 |
| n045 | lay | left ear infection | H66.92 | H60.92, H73.22, H68.002 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M10.371, M79.604 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, G30.0, F01.50 |
| n069 | lay | medication refill | Z76.0 | Z91.148, Z91.128, T88.7XXS |
| n071 | exact | Acute bronchitis | J20.9 | J20.1, J20.2, J20.0 |
| n073 | lay | clinical flu | J11.1 | J11.2, J11.81, J09.X3 |
