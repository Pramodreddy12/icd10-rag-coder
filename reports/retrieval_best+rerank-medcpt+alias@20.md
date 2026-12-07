# Retrieval eval: `best+rerank-medcpt+alias@20`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.55 | 0.83 | 0.90 | 0.92 | 0.92 | 0.71 |
| exact | 22 | 0.64 | 0.82 | 0.91 | 1.00 | 1.00 | 0.72 |
| abbrev | 17 | 0.59 | 0.94 | 0.94 | 0.94 | 0.94 | 0.74 |
| lay | 26 | 0.46 | 0.77 | 0.85 | 0.85 | 0.85 | 0.59 |
| specific | 11 | 0.73 | 0.82 | 0.91 | 0.91 | 0.91 | 0.78 |
| combo | 10 | 0.35 | 0.80 | 0.95 | 0.95 | 0.95 | 0.85 |

Latency per query: mean 842 ms, p95 1325 ms (CPU)

## Misses at k=5 (17 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n001 | exact | essential hypertension | I10 | O10.019, O10.011, O10.013 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041R, S72.041P, S72.041A |
| n006 | abbrev | s/p stent | Z95.5 | Z98.3, Z98.61, Z98.62 |
| n014 | lay | cold sore | B00.1 | X31.XXXD, P80.0, J00 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.141S |
| n021 | lay | pinched nerve in neck | M54.12 | G58.9, S14.4XXD, S14.4XXA |
| n023 | lay | low thyroid | E03.9 | E07.9, R94.6, E01.8 |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I13.2, I11.9 |
| n027 | combo | hypertension and CKD stage 4 | I12.9, N18.4 | I12.9, I13.10, I13.0 |
| n036 | exact | acute appendicitis without perforation | K35.80 | K35.200, K35.210, K35.32 |
| n037 | specific | cut left index finger on a kitchen knife, 2 cm laceration, no foreign body, nail intact | S61.211A | S61.311A, S61.311D, S61.311S |
| n040 | exact | migraine without aura, not intractable | G43.009 | G43.709, G43.109, G43.001 |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.37, Z68.35 |
| n043 | exact | alcohol dependence | F10.20 | F10.229, F10.220, F10.239 |
| n045 | lay | left ear infection | H66.92 | H60.02, H60.92, H68.002 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M79.674, M79.604, M79.671 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, G30.0, F03.918 |
