# Retrieval eval: `semantic+index`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.45 | 0.67 | 0.72 | 0.77 | 0.83 | 0.58 |
| exact | 22 | 0.77 | 0.91 | 0.95 | 1.00 | 1.00 | 0.85 |
| abbrev | 17 | 0.24 | 0.24 | 0.29 | 0.29 | 0.35 | 0.25 |
| lay | 26 | 0.27 | 0.65 | 0.69 | 0.85 | 0.92 | 0.43 |
| specific | 11 | 0.73 | 0.91 | 0.91 | 0.91 | 1.00 | 0.80 |
| combo | 10 | 0.30 | 0.70 | 0.75 | 0.75 | 0.85 | 0.72 |

Latency per query: mean 122 ms, p95 132 ms (CPU)

## Misses at k=5 (30 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n001 | exact | essential hypertension | I10 | O10.011, O10.03, I15.9 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041S, M84.359A, S72.041P |
| n005 | lay | kidney stones | N20.0 | N13.2, N28.89, N17.2 |
| n006 | abbrev | HTN | I10 | E03.8, E89.0, E03.9 |
| n006 | abbrev | HLD | E78.5 | H21.03, E03.8, E23.0 |
| n006 | abbrev | CAD | I25.10 | N21.1, N20.9, H04.511 |
| n006 | abbrev | s/p stent | Z95.5 | T82.856S, T82.856D, T82.855S |
| n013 | lay | athlete's foot | B35.3 | S96.209D, S96.909D, S96.209S |
| n017 | lay | stomach flu | A08.4 | J10.2, J11.2, J09.X3 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.141S |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXD, S14.9XXA, S14.9XXS |
| n024 | abbrev | AFib | I48.91 | I48.19, I48.20, I48.0 |
| n025 | abbrev | CHF | I50.9 | R82.0, J84.10, Q99.9 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | E03.8, R09.02, E78.010 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.22, N18.30, E11.29 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, L97.511, L97.401 |
| n036 | exact | acute appendicitis without perforation | K35.80 | S31.131S, K35.32, S31.131A |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.35, Z68.34 |
| n045 | lay | left ear infection | H66.92 | H60.02, H60.92, H68.002 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M10.471, M10.271, M10.371 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B18, F03.918 |
| n060 | abbrev | OSA | G47.33 | S72.009R, I78.0, S72.009C |
| n062 | abbrev | RA | M06.9 | M05.60, M05.69, M12.30 |
| n063 | abbrev | ESRD | N18.6 | K22.89, N13.739, N13.729 |
| n064 | abbrev | PE, no right heart strain | I26.99 | S76.111S, D75.9, S76.111A |
| n065 | abbrev | TIA | G45.9 | H40.023, H40.013, H40.011 |
| n067 | abbrev | URI | J06.9 | N34.2, E72.20, Z93.6 |
| n068 | abbrev | AKI | N17.9 | M86.131, M86.031, M86.139 |
| n073 | lay | clinical flu | J11.1 | J11.08, J11.00, J10.00 |
| n074 | lay | chickenpox | B01.9 | B08.010, B04, B08.60 |
