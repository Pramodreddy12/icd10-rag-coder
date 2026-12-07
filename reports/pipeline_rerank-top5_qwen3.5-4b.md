# Pipeline eval: `rerank-top5` ({'n_candidates': 5, 'use_reranker': True})

Model: `qwen3.5:4b`. 74 notes, 93 gold codes, 97 predicted.

| precision | recall | F1 | exact notes | negation errors | rejected | abstentions |
|---|---|---|---|---|---|---|
| 0.60 | 0.62 | 0.61 | 35/74 | 2 | 4 | 1 |

Recall by tag: abbrev 0.65, combo 0.53, exact 0.77, lay 0.54, specific 0.64

Seconds per note: mean 6.6, p95 13.3 (cached LLM calls are near-instant). LLM calls: 0 new, 145 cached; tokens in/out: 0 / 0.

## Notes with errors

| note | missed (gold not predicted) | extra (predicted not gold) | extracted concepts |
|---|---|---|---|
| n001 | E11.65 | E11.9 | type 2 diabetes; essential hypertension |
| n004 | S72.001A | S72.041A | displaced fracture of right femoral neck |
| n005 |  | R10.A2 | passing kidney stones; severe left flank pain; CT confirms 4 mm stone in left kidney |
| n006 | E78.5, Z95.5 | Z98.61 | HTN; HLD; CAD; s/p stent |
| n010 | K21.9 | R12 | heartburn |
| n011 | J30.1 | J30.9 | hay fever |
| n014 | B00.1 | A68.9 | recurrent cold sore |
| n016 | N30.90 | N30.00 | bladder infection |
| n017 | A08.4 | R11.10, R19.7 | vomiting; watery diarrhea; Mild dehydration |
| n018 | M51.26 |  | slipped disc at L4-L5 |
| n019 | M25.461 | M25.40 | knee swelling |
| n021 |  | G56.91 | pinched nerve in neck; numbness down right arm |
| n022 | H60.331 | H60.90 | right ear pain; discharge |
| n024 | I48.91 | R00.2 | palpitations; AFib with RVR |
| n025 | I50.9 | I50.23 | CHF |
| n026 | I11.0 | I10 | HTN; CHF |
| n027 | I12.9 | I10 | hypertension; CKD stage 4 |
| n028 | E11.22, N18.32 | N18.30 | type 2 diabetes; diabetic CKD stage 3b; on insulin |
| n029 |  | E10.9 | type 1 diabetic; DKA |
| n030 | E11.42 | E11.40, E11.9 | T2DM; diabetic peripheral neuropathy |
| n031 | E11.621 | E11.9 | T2DM; ulcer on the right heel limited to skin breakdown |
| n032 |  | Z76.0 | mild intermittent asthma; uses albuterol twice a month |
| n033 | J45.41 | J45.40, J45.901 | moderate persistent asthma; acute exacerbation |
| n034 | N39.0 | I95.9, R40.2243, R50.9 | confused; febrile; hypotensive; blood and urine cultures grow E. coli; Sepsis due to E. coli from UTI |
| n036 | K35.80 | K35.890 | acute appendicitis |
| n037 | S61.211A |  |  |
| n042 | F17.210 |  | obesity; BMI 36.4 |
| n043 | F10.20 | F10.229 | alcohol dependence |
| n045 | H66.92 | H66.005 | left ear infection |
| n047 |  | R05.9, R50.9 | positive COVID-19 PCR; fever; cough |
| n049 | M10.071 | M10.9 | gout attack |
| n053 | F33.2 | F33.9 | recurrent major depression |
| n055 | F02.80 |  | late onset Alzheimer's dementia |
| n056 | G20.A1 | G20.A2 | Parkinson's disease |
| n057 | L89.152 | L89.892 | stage 2 pressure ulcer |
| n059 | Z00.00 |  |  |
| n064 | I26.99 | I26.90 | PE |
| n066 |  | G81.90 | stroke; left-sided weakness |
| n069 | Z76.0 |  |  |

## Negation errors

- n006 | I25.10 | 67F ... and CAD s/p stent, here for medication review. No chest pain.
- n043 | F10.229 | 51M with alcohol dependence, last drink yesterday, no withdrawal signs.

## Rejected by validator

- n006 | E78.5 | evidence not found in note
- n018 | M51.29 | not among the retrieved candidates
- n024 | I48.91 | evidence not found in note
- n028 | E11.22 | not among the retrieved candidates

## Abstentions

- n018 | slipped disc at L4-L5 | The candidate codes provided (S33.14*) are for 'Dislocation' or 'Subluxation' of the lumbar vertebrae. The clinical note explicitly states a 'slipped disc', which is medically defined as a herniated nucleus pulposus (M51.29), not a dislocation or subluxation of the vertebral body itself. Therefore, none of the provided candidate codes accurately represent the documented condition.
