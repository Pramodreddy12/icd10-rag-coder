# Retrieval eval: `hybrid+abbr`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.38 | 0.65 | 0.72 | 0.84 | 0.91 | 0.53 |
| exact | 22 | 0.68 | 0.95 | 0.95 | 0.95 | 1.00 | 0.80 |
| abbrev | 17 | 0.53 | 0.71 | 0.76 | 0.94 | 0.94 | 0.60 |
| lay | 26 | 0.08 | 0.27 | 0.38 | 0.65 | 0.73 | 0.18 |
| specific | 11 | 0.36 | 0.82 | 0.91 | 0.91 | 1.00 | 0.55 |
| combo | 10 | 0.30 | 0.70 | 0.75 | 0.85 | 1.00 | 0.74 |

Latency per query: mean 121 ms, p95 238 ms (CPU)

## Misses at k=5 (33 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | I25.3, I50.89, I51.9 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041A, S72.041P, S72.041K |
| n005 | lay | kidney stones | N20.0 | N28.81, A18.11, M10.38 |
| n006 | abbrev | HTN | I10 | I16.0, K76.6, I15.8 |
| n006 | abbrev | CAD | I25.10 | I25.118, I25.728, I25.729 |
| n006 | abbrev | s/p stent | Z95.5 | Z93.2, Z93.0, Z93.3 |
| n009 | lay | Shingles, no complications | B02.9 | S31.33XS, O69.89X9, S31.833S |
| n010 | lay | acid reflux | K21.9 | N13.739, N13.71, N13.732 |
| n011 | lay | hay fever | J30.1 | R50.83, R50.9, A93.1 |
| n012 | lay | right tennis elbow | M77.11 | M25.521, M25.321, M24.021 |
| n013 | lay | athlete's foot | B35.3 | S96.229S, S96.829S, S96.902S |
| n014 | lay | cold sore | B00.1 | X31.XXXD, T48.5X5D, T48.5X5A |
| n015 | lay | hives | L50.9 | Z91.030, J30.1, L50.8 |
| n017 | lay | stomach flu | A08.4 | Z90.3, K31.0, K31.89 |
| n020 | lay | blood clot in left leg deep veins | I82.402 | S85.812S, S85.802S, S85.812D |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXD, S14.4XXD, S14.9XXA |
| n023 | lay | low thyroid | E03.9 | E07.9, E06.1, R94.6 |
| n025 | abbrev | CHF | I50.9 | I50.21, I50.22, I50.42 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I50.42, I50.41 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.22, I12.9, I12.0 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | E11.621, E11.622, E10.622 |
| n036 | exact | acute appendicitis without perforation | K35.80 | S31.131S, K35.890, S31.131A |
| n038 | specific | right ankle sprain | S93.401A | S93.491S, S93.401S, S93.411S |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.9, E66.811, E66.813 |
| n045 | lay | left ear infection | H66.92 | H60.392, H83.02, H61.322 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M79.671, M25.571 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | F01.C0, F03.C0, F03.A0 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | E66.01, E66.2, E66.9 |
| n062 | abbrev | RA | M06.9 | M05.9, M06.08, M05.851 |
| n066 | lay | stroke | I63.9 | Z82.3, G46.4, G46.3 |
| n069 | lay | medication refill | Z76.0 | Z91.148, Z91.128, Z91.141 |
| n073 | lay | clinical flu | J11.1 | J11.08, Z00.6, J10.00 |
| n074 | lay | chickenpox | B01.9 | B08.010, B04, B08.62 |
