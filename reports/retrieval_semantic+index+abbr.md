# Retrieval eval: `semantic+index+abbr`

| tag | n | recall@1 | recall@5 | recall@10 | recall@20 | recall@50 | MRR |
|---|---|---|---|---|---|---|---|
| **all** | 86 | 0.54 | 0.81 | 0.85 | 0.91 | 0.98 | 0.69 |
| exact | 22 | 0.77 | 0.91 | 0.95 | 1.00 | 1.00 | 0.85 |
| abbrev | 17 | 0.59 | 0.88 | 0.94 | 0.94 | 1.00 | 0.72 |
| lay | 26 | 0.27 | 0.65 | 0.69 | 0.85 | 0.92 | 0.43 |
| specific | 11 | 0.73 | 0.91 | 0.91 | 0.91 | 1.00 | 0.80 |
| combo | 10 | 0.45 | 0.80 | 0.85 | 0.85 | 1.00 | 0.88 |

Latency per query: mean 119 ms, p95 133 ms (CPU)

## Misses at k=5 (18 of 86)

| note | tag | mention | gold | top 3 retrieved |
|---|---|---|---|---|
| n001 | exact | essential hypertension | I10 | O10.011, O10.03, I15.9 |
| n004 | specific | displaced fracture of right femoral neck | S72.001A | S72.041S, M84.359A, S72.041P |
| n005 | lay | kidney stones | N20.0 | N13.2, N28.89, N17.2 |
| n006 | abbrev | CAD | I25.10 | I25.84, I25.709, I25.700 |
| n006 | abbrev | s/p stent | Z95.5 | Z98.61, Z98.62, Z95.820 |
| n013 | lay | athlete's foot | B35.3 | S96.209D, S96.909D, S96.209S |
| n017 | lay | stomach flu | A08.4 | J10.2, J11.2, J09.X3 |
| n018 | lay | slipped disc at L4-L5 | M51.26 | S33.141D, S33.141A, S33.141S |
| n021 | lay | pinched nerve in neck | M54.12 | S14.9XXD, S14.9XXA, S14.9XXS |
| n026 | combo | HTN and CHF | I11.0, I50.9 | I11.0, I13.0, I13.2 |
| n028 | combo | type 2 diabetes with diabetic CKD stage 3b | E11.22, N18.32 | E11.22, N18.30, E13.22 |
| n036 | exact | acute appendicitis without perforation | K35.80 | S31.131S, K35.32, S31.131A |
| n042 | combo | obesity, BMI 36.4 | E66.9, Z68.36 | Z68.36, Z68.35, Z68.34 |
| n045 | lay | left ear infection | H66.92 | H60.02, H60.92, H68.002 |
| n049 | lay | pain in right big toe, uric acid high - gout attack | M10.071 | M10.471, M10.271, M10.371 |
| n055 | combo | late onset Alzheimer's dementia, no behavioral disturbance | G30.1, F02.80 | G30.1, F03.B18, F03.918 |
| n073 | lay | clinical flu | J11.1 | J11.08, J11.00, J10.00 |
| n074 | lay | chickenpox | B01.9 | B08.010, B04, B08.60 |
