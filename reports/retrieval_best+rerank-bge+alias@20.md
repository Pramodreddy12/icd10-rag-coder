# Retrieval eval: `best+rerank-bge+alias@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.55 | 0.78 | 0.88 | 0.92 | 0.92 | 0.68 |
| exact | 22 | 0.82 | 0.91 | 0.95 | 1.00 | 1.00 | 0.86 |
| abbrev | 17 | 0.41 | 0.76 | 0.94 | 0.94 | 0.94 | 0.58 |
| lay | 26 | 0.54 | 0.69 | 0.77 | 0.85 | 0.85 | 0.63 |
| specific | 11 | 0.55 | 0.82 | 0.91 | 0.91 | 0.91 | 0.66 |
| combo | 10 | 0.20 | 0.70 | 0.90 | 0.95 | 0.95 | 0.59 |

Latency per query: mean 1046 ms, p95 1454 ms (CPU)

## Misses at k=5 (21 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n002 | abbrev | UTI | N39.0 | O07.38, N99.521, O86.29 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041G, S72.041F, S72.041D |
| n006 | abbrev | s/p stent | Z95.5 | Z98.84, Z98.810, Z98.52 |
| n016 | lay | bladder infection, painful urination, no blood in urine | N30.90 | S37.20XA, R36.0, R32 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141S, S33.141A, S33.141D |
| n020 | lay | blood clot in left leg deep veins | I82.402 | I82.90, I82.4Z2, I82.4Y2 |
| n021 | lay | pinched nerve in neck | M54.12 | G58.9, S14.9XXS, S14.9XXA |
| n025 | abbrev | CHF | I50.9 | I50.41, I50.43, I50.33 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I13.2, I13.0 |
| n030 | combo | T2DM with diabetic peripheral neuropathy | E11.42 | E11.40, E11.610, E11.49 |
| n034 | abbrev | UTI | N39.0 | O07.38, N99.521, O86.29 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.200, K35.30, K35.31 |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.89, O99.215, E66.9 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | Z72.0, Z57.31, P96.81 |
| n045 | lay | left ear infection | H66.92 | H68.002, H83.02, H73.22 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.604, M79.601, M79.671 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.90, G30.0 |
| n057 | specific | stage 2 pressure ulcer over sacrum | L89.152 | L89.142, L89.622, L89.132 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | Z68.42, Z68.34, Z68.35 |
| n071 | exact | Acute bronchitis | J20.9 | J20.5, J20.4, J20.1 |
| n073 | lay | clinical flu | J11.1 | J11.89, J11.81, J10.81 |
