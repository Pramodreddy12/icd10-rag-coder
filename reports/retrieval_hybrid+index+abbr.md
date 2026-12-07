# Retrieval eval: `hybrid+index+abbr`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.62 | 0.85 | 0.89 | 0.92 | 0.94 | 0.76 |
| exact | 22 | 0.86 | 1.00 | 1.00 | 1.00 | 1.00 | 0.91 |
| abbrev | 17 | 0.76 | 0.94 | 0.94 | 0.94 | 1.00 | 0.84 |
| lay | 26 | 0.42 | 0.69 | 0.81 | 0.85 | 0.85 | 0.56 |
| specific | 11 | 0.55 | 0.91 | 0.91 | 0.91 | 0.91 | 0.67 |
| combo | 10 | 0.45 | 0.70 | 0.75 | 0.95 | 1.00 | 0.88 |

Latency per query: mean 224 ms, p95 368 ms (CPU)

## Misses at k=5 (16 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n004 | specific | displaced fracture of right femoral neck | S72.001A | M84.359A, M84.359D, M84.359G |
| n006 | abbrev | s/p stent | Z95.5 | Z93.2, Z93.3, Z98.818 |
| n014 | lay | cold sore | B00.1 | J00, P80.0, D59.12 |
| n017 | lay | stomach flu | A08.4 | K31.89, K31.9, K31.0 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.141S |
| n020 | lay | blood clot in left leg deep veins | I82.402 | I82.4Y2, I82.4Z2, I82.4Z9 |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXA, S14.9XXD, S14.9XXS |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, E06.9 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I11.9, I50.43 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.22, E10.22, E13.22 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, E11.622, L97.211 |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.9, E88.82, E66.09 |
| n045 | lay | left ear infection | H66.92 | H60.92, H60.02, H60.90 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M25.571, M79.674, M79.601 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B18, F03.918 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | E66.01, E66.2, E66.9 |
