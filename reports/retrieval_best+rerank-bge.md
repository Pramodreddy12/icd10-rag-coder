# Retrieval eval: `best+rerank-bge`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.41 | 0.60 | 0.72 | 0.87 | 0.94 | 0.52 |
| exact | 22 | 0.73 | 0.95 | 1.00 | 1.00 | 1.00 | 0.82 |
| abbrev | 17 | 0.35 | 0.71 | 0.88 | 0.94 | 1.00 | 0.49 |
| lay | 26 | 0.15 | 0.23 | 0.42 | 0.69 | 0.85 | 0.22 |
| specific | 11 | 0.55 | 0.73 | 0.73 | 0.91 | 0.91 | 0.61 |
| combo | 10 | 0.30 | 0.50 | 0.55 | 0.90 | 1.00 | 0.57 |

Latency per query: mean 1343 ms, p95 1895 ms (CPU)

## Misses at k=5 (36 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n002 | abbrev | UTI | N39.0 | Z87.440, N99.531, N99.521 |
| n003 | lay | heart attack | I21.9 | I51.9, I50.89, R00.8 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041C, S72.041J, S72.041G |
| n005 | lay | kidney stones | N20.0 | N28.1, Z52.4, N26.2 |
| n006 | abbrev | s/p stent | Z95.5 | Z98.811, Z98.3, Z94.84 |
| n008 | lay | strep throat | J02.0 | R04.1, R07.0, R09.A2 |
| n010 | lay | acid reflux | K21.9 | E87.29, P78.83, N13.8 |
| n011 | lay | hay fever | J30.1 | A78, A96.2, A79.0 |
| n012 | lay | right tennis elbow | M77.11 | M24.521, M25.421, M24.021 |
| n013 | lay | athlete's foot | B35.3 | M21.371, M21.372, M21.379 |
| n014 | lay | cold sore | B00.1 | P80.0, L50.2, H57.11 |
| n015 | lay | hives | L50.9 | R53.81, A08.8, L73.2 |
| n016 | lay | bladder infection, painful urination, no blood in urine | N30.90 | R39.82, S37.20XA, S37.20XD |
| n017 | lay | stomach flu | A08.4 | R10.0, K31.0, K94.22 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.140S, S33.140A, S33.140D |
| n020 | lay | blood clot in left leg deep veins | I82.402 | M79.605, S85.412A, S85.412S |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXA, S14.4XXA, L02.12 |
| n025 | abbrev | CHF | I50.9 | I50.32, I50.22, I50.31 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I50.89, I50.83 |
| n029 | combo | type 1 diabetic in DKA | E10.10 | E10.69, E10.8, E10.44 |
| n030 | combo | T2DM with diabetic peripheral neuropathy | E11.42 | E11.69, E11.8, E11.49 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | E11.9, E11.620, E11.628 |
| n034 | abbrev | UTI | N39.0 | Z87.440, N99.531, N99.521 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.30, K35.200, K35.31 |
| n038 | specific | right ankle sprain | S93.401A | M25.371, S93.421D, S93.411S |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.3, E66.811, Z68.32 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | Z72.0, Z57.31, O99.335 |
| n045 | lay | left ear infection | H66.92 | H83.02, H91.12, H93.12 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M10.321, M79.676 |
| n050 | specific | right hand at night, positive Phalen - carpal tunnel syndrome | G56.01 | M25.841, M67.843, M24.241 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.A2, F03.92 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | E66.3, O99.215, E66.2 |
| n064 | abbrev | PE, no right heart strain | I26.99 | I27.9, I27.82, S25.401A |
| n066 | lay | stroke | I63.9 | I63.89, I67.89, G46.4 |
| n073 | lay | clinical flu | J11.1 | B66.8, B54, J11.89 |
| n074 | lay | chickenpox | B01.9 | D86.3, A93.0, B01.12 |
