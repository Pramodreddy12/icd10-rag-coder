# Retrieval eval: `hybrid+index`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.51 | 0.67 | 0.74 | 0.77 | 0.79 | 0.61 |
| exact | 22 | 0.86 | 1.00 | 1.00 | 1.00 | 1.00 | 0.91 |
| abbrev | 17 | 0.18 | 0.24 | 0.29 | 0.29 | 0.35 | 0.22 |
| lay | 26 | 0.46 | 0.69 | 0.81 | 0.85 | 0.85 | 0.58 |
| specific | 11 | 0.55 | 0.91 | 0.91 | 0.91 | 0.91 | 0.67 |
| combo | 10 | 0.35 | 0.40 | 0.55 | 0.75 | 0.80 | 0.65 |

Latency per query: mean 213 ms, p95 377 ms (CPU)

## Misses at k=5 (31 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n004 | specific | displaced fracture of right femoral neck | S72.001A | M84.359A, M84.359D, M84.359G |
| n006 | abbrev | HTN | I10 | E03.8, E89.0, E03.9 |
| n006 | abbrev | HLD | E78.5 | H21.03, E03.8, E23.0 |
| n006 | abbrev | CAD | I25.10 | N21.1, N20.9, H04.511 |
| n006 | abbrev | s/p stent | Z95.5 | T82.856S, T82.855S, T82.856D |
| n014 | lay | cold sore | B00.1 | J00, P80.0, D59.12 |
| n017 | lay | stomach flu | A08.4 | K31.89, K31.9, K31.0 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.141S |
| n020 | lay | blood clot in left leg deep veins | I82.402 | I82.4Y2, I82.4Z2, I82.4Z9 |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXA, S14.9XXD, S14.9XXS |
| n023 | lay | low thyroid | E03.9 | E07.9, E07.89, E06.9 |
| n024 | abbrev | AFib | I48.91 | I48.19, I48.20, I48.0 |
| n025 | abbrev | CHF | I50.9 | R82.0, J84.10, Q99.9 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | E03.8, R09.02, E78.010 |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I12.9, I13.0, I13.10 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E10.A2, E11.21, E11.36 |
| n029 | combo | type 1 diabetic in DKA | E10.10 | E10.42, E10.52, E10.620 |
| n030 | combo | T2DM with diabetic peripheral neuropathy | E11.42 | E11.40, E11.51, E13.40 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, L97.401, L97.511 |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.9, E88.82, E66.09 |
| n045 | lay | left ear infection | H66.92 | H60.92, H60.02, H60.90 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M25.571, M79.674, M79.601 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B18, F03.918 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | E66.01, E66.2, E66.9 |
| n060 | abbrev | OSA | G47.33 | S72.009R, I78.0, S72.009C |
| n062 | abbrev | RA | M06.9 | M05.60, M05.69, M12.30 |
| n063 | abbrev | ESRD | N18.6 | K22.89, N13.739, N13.729 |
| n064 | abbrev | PE, no right heart strain | I26.99 | I50.810, Q22.6, D75.9 |
| n065 | abbrev | TIA | G45.9 | H40.023, H40.013, H40.011 |
| n067 | abbrev | URI | J06.9 | N34.2, E72.20, Z93.6 |
| n068 | abbrev | AKI | N17.9 | M86.131, M86.031, M86.139 |
