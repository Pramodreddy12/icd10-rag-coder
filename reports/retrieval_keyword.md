# Retrieval eval: `keyword`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.20 | 0.35 | 0.38 | 0.45 | 0.53 | 0.30 |
| exact | 22 | 0.55 | 0.95 | 0.95 | 1.00 | 1.00 | 0.71 |
| abbrev | 17 | 0.00 | 0.06 | 0.06 | 0.06 | 0.06 | 0.03 |
| lay | 26 | 0.04 | 0.04 | 0.12 | 0.12 | 0.27 | 0.05 |
| specific | 11 | 0.27 | 0.45 | 0.55 | 0.73 | 0.82 | 0.38 |
| combo | 10 | 0.15 | 0.20 | 0.20 | 0.45 | 0.65 | 0.37 |

Latency per query: mean 57 ms, p95 149 ms (CPU)

## Misses at k=5 (58 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n001 | combo | type 2 diabetes, poorly controlled - fasting glucose 310 | E11.65 | E11.36, E11.44, E11.620 |
| n002 | abbrev | UTI | N39.0 |  |
| n003 | lay | heart attack | I21.9 | I11.0, I11.9, I50.814 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S92.111B, S92.111A, S52.131A |
| n005 | lay | kidney stones | N20.0 | I12.9, I13.0, I13.10 |
| n006 | abbrev | HTN | I10 |  |
| n006 | abbrev | HLD | E78.5 |  |
| n006 | abbrev | CAD | I25.10 |  |
| n006 | abbrev | s/p stent | Z95.5 | T83.123S, T82.855S, T82.856S |
| n007 | lay | COPD flare up | J44.1 |  |
| n008 | lay | strep throat | J02.0 | R07.0, R04.1, S10.11XS |
| n009 | lay | Shingles, no complications | B02.9 | O69.89X9, O69.89X1, O69.89X2 |
| n010 | lay | acid reflux | K21.9 | N13.71, N13.732, N13.731 |
| n011 | lay | hay fever | J30.1 | A78, A96.2, A79.0 |
| n012 | lay | right tennis elbow | M77.11 | M70.31, S53.031S, S53.031A |
| n013 | lay | athlete's foot | B35.3 | M21.372, M21.371, M21.379 |
| n014 | lay | cold sore | B00.1 | P80.0, L50.2, D59.12 |
| n015 | lay | hives | L50.9 |  |
| n016 | lay | bladder infection, painful urination, no blood in urine | N30.90 | R39.82, Z52.098, T80.22XS |
| n017 | lay | stomach flu | A08.4 | D13.1, K31.0, D00.2 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | H47.323, H47.313, Q14.2 |
| n020 | lay | blood clot in left leg deep veins | I82.402 | S85.812S, S85.412S, S85.312S |
| n021 | lay | pinched nerve in neck | M54.12 | S14.4XXS, S14.9XXS, S14.8XXS |
| n023 | lay | low thyroid | E03.9 | Z59.6, E72.03, E06.0 |
| n024 | abbrev | AFib | I48.91 |  |
| n025 | abbrev | CHF | I50.9 |  |
| n026 | combo | HTN and CHF | I11.0, I50.9 |  |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I12.9, I13.0, I13.10 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.36, E11.44, E11.620 |
| n028 | specific | on insulin | Z79.4 | E88.818, E88.819, T85.633S |
| n029 | combo | type 1 diabetic in DKA | E10.10 | E10.36, E10.44, E10.620 |
| n030 | combo | T2DM with diabetic peripheral neuropathy | E11.42 | E13.40, E10.40, E11.40 |
| n031 | combo | T2DM with ulcer on the right heel limited to skin breakdown | E11.621, L97.411 | L97.411, L97.211, L98.A311 |
| n034 | abbrev | UTI | N39.0 |  |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.890, K35.891, K35.30 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.321S, S61.221S, S61.311S |
| n038 | specific | right ankle sprain | S93.401A | S93.491S, M25.571, S93.421S |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | E66.9, H54.0X44, R29.704 |
| n042 | lay | smokes a pack of cigarettes a day | F17.210 | H53.11, Y93.G2, O99.334 |
| n045 | lay | left ear infection | H66.92 | H60.332, M95.12, H74.312 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M25.571, M25.551 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | F01.A0, F01.C0, F03.A0 |
| n057 | specific | stage 2 pressure ulcer over sacrum | L89.152 | L89.812, L89.892, L89.222 |
| n058 | combo | morbid obesity, BMI 43 | E66.01, Z68.41 | E66.2, E66.01, E66.9 |
| n059 | lay | annual physical, no complaints, exam normal | Z00.00 | Z72.3, Z78.1, Z02.84 |
| n060 | abbrev | OSA | G47.33 |  |
| n061 | abbrev | OA of right knee | M17.11 | M70.51, M23.41, M23.51 |
| n062 | abbrev | RA | M06.9 |  |
| n063 | abbrev | ESRD | N18.6 |  |
| n063 | specific | on hemodialysis | Z99.2 | I95.3, Z49.31, R88.0 |
| n064 | abbrev | PE, no right heart strain | I26.99 | I50.814, I50.811, I50.812 |
| n065 | abbrev | TIA | G45.9 | Z86.73 |
| n066 | lay | stroke | I63.9 | Z82.3, G46.4, G46.3 |
| n067 | abbrev | URI | J06.9 |  |
| n068 | abbrev | AKI | N17.9 |  |
| n069 | lay | medication refill | Z76.0 | F40.232, G47.01, O61.0 |
| n073 | lay | clinical flu | J11.1 | Z00.6 |
| n074 | lay | chickenpox | B01.9 |  |
