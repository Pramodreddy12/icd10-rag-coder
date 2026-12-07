# Retrieval eval: `best+rerank-medcpt`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.36 | 0.69 | 0.76 | 0.89 | 0.94 | 0.52 |
| exact | 22 | 0.55 | 0.86 | 0.95 | 1.00 | 1.00 | 0.69 |
| abbrev | 17 | 0.41 | 0.82 | 0.82 | 0.94 | 1.00 | 0.57 |
| lay | 26 | 0.19 | 0.42 | 0.46 | 0.73 | 0.85 | 0.29 |
| specific | 11 | 0.36 | 0.73 | 0.91 | 0.91 | 0.91 | 0.51 |
| combo | 10 | 0.30 | 0.70 | 0.80 | 0.95 | 1.00 | 0.68 |

Latency per query: mean 1034 ms, p95 1516 ms (CPU)

## Misses at k=5 (29 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | I24.9, I25.9, I51.9 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041R, S72.041P, S72.041C |
| n006 | abbrev | s/p stent | Z95.5 | Z98.3, Z92.82, Z98.61 |
| n008 | lay | strep throat | J02.0 | B95.0, S10.12XA, S10.12XD |
| n010 | lay | acid reflux | K21.9 | K21.01, T54.2X4D, K21.00 |
| n012 | lay | right tennis elbow | M77.11 | S59.901A, S59.901D, M13.821 |
| n013 | lay | athlete's foot | B35.3 | W21.39XA, S96.909D, S96.209A |
| n014 | lay | cold sore | B00.1 | X31.XXXA, X31.XXXD, X31.XXXS |
| n017 | lay | stomach flu | A08.4 | S36.30XD, S36.32XD, J11.2 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141A, S33.141S, S33.141D |
| n021 | lay | pinched nerve in neck | M54.12 | S14.4XXA, S14.4XXD, S14.8XXA |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, S11.15XA |
| n025 | abbrev | CHF | I50.9 | I50.20, I50.40, I50.22 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I50.20, I50.40, I13.0 |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I12.9, I13.0, I13.10 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | E11.622, E11.621, E08.622 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.891, K35.209, K35.890 |
| n039 | specific | no loss of consciousness - concussion | S06.0X0A | S06.0X9S, S06.0X1S, S06.0X0S |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.37, Z68.35 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | T65.221S, T59.811D, F17.213 |
| n043 | exact | alcohol dependence | F10.20 | F10.29, F10.288, F10.27 |
| n045 | lay | left ear infection | H66.92 | H61.322, H60.592, H68.002 |
| n047 | exact | COVID-19 | U07.1 | Z20.822, Z11.52, Z28.310 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M1A.2711, M1A.2710 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | F02.818, F03.918, F01.518 |
| n063 | specific | on hemodialysis | Z99.2 | Z49.31, Y84.1, T81.512A |
| n068 | abbrev | AKI | N17.9 | S37.009A, S37.009D, S37.001A |
| n069 | lay | medication refill | Z76.0 | T88.7XXD, T88.7XXA, Z91.128 |
| n074 | lay | chickenpox | B01.9 | T50.B15D, B08.03, B08.010 |
