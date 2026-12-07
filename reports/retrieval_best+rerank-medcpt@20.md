# Retrieval eval: `best+rerank-medcpt@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.42 | 0.72 | 0.83 | 0.92 | 0.92 | 0.58 |
| exact | 22 | 0.55 | 0.86 | 0.95 | 1.00 | 1.00 | 0.70 |
| abbrev | 17 | 0.47 | 0.82 | 0.82 | 0.94 | 0.94 | 0.62 |
| lay | 26 | 0.27 | 0.46 | 0.69 | 0.85 | 0.85 | 0.39 |
| specific | 11 | 0.45 | 0.82 | 0.91 | 0.91 | 0.91 | 0.59 |
| combo | 10 | 0.40 | 0.75 | 0.85 | 0.95 | 0.95 | 0.73 |

Latency per query: mean 521 ms, p95 743 ms (CPU)

## Misses at k=5 (26 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | I51.9, S26.90XD, S26.90XS |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041R, S72.041P, S72.041A |
| n006 | abbrev | s/p stent | Z95.5 | Z98.3, Z98.61, Z93.0 |
| n008 | lay | strep throat | J02.0 | J03.00, S10.11XA, S10.12XS |
| n010 | lay | acid reflux | K21.9 | K21.01, K21.00, N13.9 |
| n012 | lay | right tennis elbow | M77.11 | S59.901A, S59.901D, M13.821 |
| n013 | lay | athlete's foot | B35.3 | S96.909D, S96.209A, S96.209D |
| n014 | lay | cold sore | B00.1 | X31.XXXD, J00, T48.5X5D |
| n017 | lay | stomach flu | A08.4 | S36.30XD, J11.2, S36.30XA |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141A, S33.141S, S33.141D |
| n021 | lay | pinched nerve in neck | M54.12 | S14.4XXA, S14.4XXD, S14.8XXA |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, S19.84XS |
| n025 | abbrev | CHF | I50.9 | I50.20, I50.40, I50.22 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I50.20, I50.40, I13.0 |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I12.9, I13.0, I13.10 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.891, K35.209, K35.890 |
| n039 | specific | no loss of consciousness - concussion | S06.0X0A | S06.0X9S, S06.0X1S, S06.0X0S |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.37, Z68.35 |
| n043 | exact | alcohol dependence | F10.20 | F10.288, F10.27, F10.24 |
| n045 | lay | left ear infection | H66.92 | H61.322, H68.002, H60.02 |
| n047 | exact | COVID-19 | U07.1 | Z20.822, Z11.52, Z28.310 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M79.671, M10.441 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | F02.818, F03.918, F01.518 |
| n068 | abbrev | AKI | N17.9 | S37.009A, S37.009D, S37.001A |
| n069 | lay | medication refill | Z76.0 | T88.7XXD, T88.7XXA, Z91.128 |
| n074 | lay | chickenpox | B01.9 | B08.03, B08.010, B03 |
