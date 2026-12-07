# Retrieval eval: `best+rerank-bge+alias+blend@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.66 | 0.86 | 0.90 | 0.92 | 0.92 | 0.78 |
| exact | 22 | 0.82 | 0.95 | 1.00 | 1.00 | 1.00 | 0.89 |
| abbrev | 17 | 0.76 | 0.94 | 0.94 | 0.94 | 0.94 | 0.84 |
| lay | 26 | 0.58 | 0.73 | 0.77 | 0.85 | 0.85 | 0.65 |
| specific | 11 | 0.73 | 0.91 | 0.91 | 0.91 | 0.91 | 0.80 |
| combo | 10 | 0.30 | 0.80 | 0.90 | 0.95 | 0.95 | 0.78 |

Latency per query: mean 1040 ms, p95 1443 ms (CPU)

## Misses at k=5 (14 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041B, S72.041A, S72.041K |
| n006 | abbrev | s/p stent | Z95.5 | Z98.810, Z98.818, Z98.3 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141S, S33.141A |
| n020 | lay | blood clot in left leg deep veins | I82.402 | I82.4Y2, I82.4Z2, I82.4Z9 |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXA, S14.9XXS, S14.9XXD |
| n023 | lay | low thyroid | E03.9 | E07.9, E03.1, E89.0 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I50.43, I13.0 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.200, K35.210, K35.32 |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.9, E66.89, E66.09 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | J70.5, O99.331, P96.81 |
| n045 | lay | left ear infection | H66.92 | H60.92, H83.02, H60.392 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.604, M79.601, M79.674 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, G30.0, F03.B18 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | E66.01, E66.2, Z68.35 |
