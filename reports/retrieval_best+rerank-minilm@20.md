# Retrieval eval: `best+rerank-minilm@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.42 | 0.67 | 0.76 | 0.92 | 0.92 | 0.56 |
| exact | 22 | 0.59 | 0.86 | 0.91 | 1.00 | 1.00 | 0.72 |
| abbrev | 17 | 0.59 | 0.82 | 0.88 | 0.94 | 0.94 | 0.68 |
| lay | 26 | 0.12 | 0.35 | 0.50 | 0.85 | 0.85 | 0.23 |
| specific | 11 | 0.55 | 0.73 | 0.82 | 0.91 | 0.91 | 0.62 |
| combo | 10 | 0.45 | 0.80 | 0.85 | 0.95 | 0.95 | 0.80 |

Latency per query: mean 289 ms, p95 440 ms (CPU)

## Misses at k=5 (30 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | S26.90XD, I50.9, S26.90XS |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041K, S72.041R, S72.041G |
| n005 | lay | kidney stones | N20.0 | N19, N17.2, Q61.5 |
| n006 | abbrev | s/p stent | Z95.5 | Z98.3, T82.856D, T82.856A |
| n010 | lay | acid reflux | K21.9 | N13.70, N13.721, N11.0 |
| n011 | lay | hay fever | J30.1 | A96.2, A75.3, A68.1 |
| n012 | lay | right tennis elbow | M77.11 | M24.021, M24.521, S59.901D |
| n013 | lay | athlete's foot | B35.3 | M21.371, S99.921S, S99.921D |
| n014 | lay | cold sore | B00.1 | P80.0, J00, L50.2 |
| n015 | lay | hives | L50.9 | Z91.030, L50.2, J30.1 |
| n016 | lay | bladder infection, painful urination, no blood in urine | N30.90 | R39.82, R36.0, O86.22 |
| n017 | lay | stomach flu | A08.4 | K31.9, K31.0, K31.89 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.140D |
| n021 | lay | pinched nerve in neck | M54.12 | S14.4XXD, S14.4XXA, S14.4XXS |
| n023 | lay | low thyroid | E03.9 | E07.89, E07.9, R94.6 |
| n025 | abbrev | CHF | I50.9 | I50.31, I50.21, I50.22 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I50.21, I50.22 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | E11.622, L97.411, L97.421 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.31, K35.200, K35.32 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.311D, S61.211D, S61.221D |
| n038 | specific | right ankle sprain | S93.401A | S93.411S, S93.411D, S93.401D |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.37, Z68.35 |
| n043 | exact | alcohol dependence | F10.20 | F10.24, F10.26, F10.288 |
| n045 | lay | left ear infection | H66.92 | H70.212, H73.002, H60.392 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M10.371, M10.271 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | F01.C0, F01.50, F03.C0 |
| n062 | abbrev | RA | M06.9 | M05.9, M05.60, M05.641 |
| n066 | lay | stroke | I63.9 | G46.3, Z82.3, G46.4 |
| n071 | exact | Acute bronchitis | J20.9 | J20.1, J20.5, J20.2 |
| n074 | lay | chickenpox | B01.9 | B08.010, B04, B08.62 |
