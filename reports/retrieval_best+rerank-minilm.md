# Retrieval eval: `best+rerank-minilm`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.40 | 0.65 | 0.71 | 0.79 | 0.94 | 0.53 |
| exact | 22 | 0.59 | 0.82 | 0.86 | 1.00 | 1.00 | 0.70 |
| abbrev | 17 | 0.53 | 0.82 | 0.88 | 0.88 | 1.00 | 0.65 |
| lay | 26 | 0.12 | 0.31 | 0.38 | 0.46 | 0.85 | 0.19 |
| specific | 11 | 0.55 | 0.73 | 0.82 | 0.91 | 0.91 | 0.61 |
| combo | 10 | 0.35 | 0.75 | 0.80 | 0.90 | 1.00 | 0.73 |

Latency per query: mean 365 ms, p95 570 ms (CPU)

## Misses at k=5 (32 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | S26.90XD, I50.9, S26.90XA |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041K, S72.041R, S72.041G |
| n005 | lay | kidney stones | N20.0 | N28.0, N19, N17.2 |
| n006 | abbrev | s/p stent | Z95.5 | Z92.82, Z98.3, T82.856D |
| n010 | lay | acid reflux | K21.9 | N13.70, N13.731, N13.721 |
| n011 | lay | hay fever | J30.1 | A96.2, A96.0, A75.3 |
| n012 | lay | right tennis elbow | M77.11 | M24.621, M24.021, M24.521 |
| n013 | lay | athlete's foot | B35.3 | W21.39XD, W21.39XS, W21.39XA |
| n014 | lay | cold sore | B00.1 | P80.0, J00, L50.2 |
| n015 | lay | hives | L50.9 | L50.0, Z91.030, L50.2 |
| n016 | lay | bladder infection, painful urination, no blood in urine | N30.90 | R39.82, R36.0, O86.22 |
| n017 | lay | stomach flu | A08.4 | K31.9, K31.0, K31.89 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.140D |
| n021 | lay | pinched nerve in neck | M54.12 | S14.4XXD, S14.4XXA, S14.4XXS |
| n023 | lay | low thyroid | E03.9 | E07.89, E07.9, R94.6 |
| n025 | abbrev | CHF | I50.9 | I50.31, I50.21, I50.22 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I50.21, I50.31 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | E11.622, L97.411, L97.421 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.31, K35.200, K35.32 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.311D, S61.211D, S61.221D |
| n038 | specific | right ankle sprain | S93.401A | S93.411S, S93.411D, S93.401D |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.37, Z68.35 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | Z72.0, Z57.31, Z77.22 |
| n043 | exact | alcohol dependence | F10.20 | F10.24, F10.26, F10.288 |
| n045 | lay | left ear infection | H66.92 | H70.212, H73.002, H81.02 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M1A.3710, M10.371 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | F01.B0, F01.C0, F01.A0 |
| n062 | abbrev | RA | M06.9 | M05.69, M05.9, M05.60 |
| n066 | lay | stroke | I63.9 | G46.3, Z82.3, G46.4 |
| n071 | exact | Acute bronchitis | J20.9 | J20.1, J20.5, J20.2 |
| n072 | exact | headache | R51.9 | G44.201, G44.209, G44.229 |
| n074 | lay | chickenpox | B01.9 | B08.010, B04, B08.62 |
