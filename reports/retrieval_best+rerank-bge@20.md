# Retrieval eval: `best+rerank-bge@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.43 | 0.73 | 0.84 | 0.92 | 0.92 | 0.57 |
| exact | 22 | 0.82 | 0.95 | 1.00 | 1.00 | 1.00 | 0.87 |
| abbrev | 17 | 0.35 | 0.88 | 0.88 | 0.94 | 0.94 | 0.53 |
| lay | 26 | 0.15 | 0.46 | 0.69 | 0.85 | 0.85 | 0.29 |
| specific | 11 | 0.55 | 0.82 | 0.82 | 0.91 | 0.91 | 0.64 |
| combo | 10 | 0.30 | 0.60 | 0.85 | 0.95 | 0.95 | 0.64 |

Latency per query: mean 622 ms, p95 892 ms (CPU)

## Misses at k=5 (25 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | I51.9, I50.89, I50.84 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041G, S72.041F, S72.041D |
| n006 | abbrev | s/p stent | Z95.5 | Z98.3, Z98.810, Z98.52 |
| n010 | lay | acid reflux | K21.9 | E87.29, P78.83, N13.8 |
| n011 | lay | hay fever | J30.1 | A78, A96.2, A79.0 |
| n012 | lay | right tennis elbow | M77.11 | M24.521, M24.021, M25.521 |
| n013 | lay | athlete's foot | B35.3 | M21.371, M21.372, M21.379 |
| n014 | lay | cold sore | B00.1 | P80.0, L50.2, J00 |
| n015 | lay | hives | L50.9 | Z91.030, E32.1, J66.8 |
| n016 | lay | bladder infection, painful urination, no blood in urine | N30.90 | R39.82, S37.20XA, S37.20XD |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.140S, S33.140A, S33.140D |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXA, S14.4XXA, S14.9XXS |
| n025 | abbrev | CHF | I50.9 | I50.32, I50.22, I50.31 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I50.83, I50.22 |
| n029 | combo | type 1 diabetic in DKA | E10.10 | E10.44, E10.11, E10.36 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | E11.620, E11.628, E11.622 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.30, K35.200, K35.31 |
| n038 | specific | right ankle sprain | S93.401A | S93.421D, S93.411S, S93.431A |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.811, O99.215, Z68.36 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | Z72.0, Z57.31, O99.335 |
| n045 | lay | left ear infection | H66.92 | H83.02, H70.212, H60.02 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M79.676, M10.371 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B2, F03.A18 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | O99.215, E66.2, E66.811 |
| n066 | lay | stroke | I63.9 | G46.4, Z82.3, G46.3 |
