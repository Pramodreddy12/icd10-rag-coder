# Retrieval eval: `semantic`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.40 | 0.59 | 0.65 | 0.71 | 0.77 | 0.51 |
| exact | 22 | 0.68 | 0.91 | 0.95 | 0.95 | 0.95 | 0.78 |
| abbrev | 17 | 0.12 | 0.29 | 0.29 | 0.35 | 0.35 | 0.16 |
| lay | 26 | 0.23 | 0.42 | 0.50 | 0.62 | 0.77 | 0.31 |
| specific | 11 | 0.64 | 0.82 | 0.91 | 0.91 | 1.00 | 0.73 |
| combo | 10 | 0.40 | 0.60 | 0.70 | 0.80 | 0.80 | 0.76 |

Latency per query: mean 59 ms, p95 75 ms (CPU)

## Misses at k=5 (37 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n003 | lay | heart attack | I21.9 | R07.1, I24.89, I46.8 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041S, S72.041P, S72.041A |
| n005 | lay | kidney stones | N20.0 | M10.38, M10.30, M10.39 |
| n006 | abbrev | HTN | I10 | E03.8, C85.21, E03.9 |
| n006 | abbrev | HLD | E78.5 | D47.Z1, H21.03, E23.0 |
| n006 | abbrev | CAD | I25.10 | N20.9, N21.1, T82.519S |
| n006 | abbrev | s/p stent | Z95.5 | T83.113D, T82.856S, T83.113S |
| n009 | lay | Shingles, no complications | B02.9 | S31.33XS, S31.833S, S11.13XS |
| n012 | lay | right tennis elbow | M77.11 | M25.521, M13.821, M25.321 |
| n013 | lay | athlete's foot | B35.3 | W21.39XD, W21.39XS, W21.39XA |
| n014 | lay | cold sore | B00.1 | T33.3XXS, T48.5X5D, T33.3XXD |
| n015 | lay | hives | L50.9 | Z91.030, J30.1, L50.8 |
| n017 | lay | stomach flu | A08.4 | J10.2, J11.2, J09.X3 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141S, S33.141A |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXD, S14.4XXD, S14.9XXA |
| n025 | abbrev | CHF | I50.9 | E84.9, R82.0, B43.9 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | P91.62, P91.60, P91.61 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.22, N18.30, E11.21 |
| n029 | combo | type 1 diabetic in DKA | E10.10 | E10.618, E10.610, E10.42 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, L97.511, L89.612 |
| n036 | exact | acute appendicitis without perforation | K35.80 | S31.131S, S31.131A, S31.134S |
| n038 | specific | right ankle sprain | S93.401A | S93.491S, S93.401S, S93.491D |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.35, Z68.18 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | Z72.0, T65.221D, T65.223D |
| n043 | exact | alcohol dependence | F10.20 | F10.288, F10.282, F10.29 |
| n045 | lay | left ear infection | H66.92 | H60.392, H60.02, H67.2 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M10.371, M10.361 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B18, F03.C0 |
| n060 | abbrev | OSA | G47.33 | S72.009R, S72.009C, S72.009F |
| n062 | abbrev | RA | M06.9 | M06.8A, M06.88, M05.60 |
| n063 | abbrev | ESRD | N18.6 | K22.89, N13.729, Q39.4 |
| n064 | abbrev | PE, no right heart strain | I26.99 | S76.111S, S76.111A, S86.011S |
| n065 | abbrev | TIA | G45.9 | S82.153P, S82.033S, S82.151P |
| n067 | abbrev | URI | J06.9 | Z93.6, Z43.6, N39.498 |
| n068 | abbrev | AKI | N17.9 | T84.614S, M86.131, Z97.11 |
| n073 | lay | clinical flu | J11.1 | J11.08, J10.00, J11.00 |
| n074 | lay | chickenpox | B01.9 | B08.010, B04, B08.62 |
