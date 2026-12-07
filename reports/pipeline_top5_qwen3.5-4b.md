# Pipeline eval: `top5` ({'n_candidates': 5, 'use_reranker': False})

Model: `qwen3.5:4b`. 74 notes, 93 gold codes, 98 predicted.

| precision | recall | F1 | exact notes | negation errors | rejected | abstentions |
|---|---|---|---|---|---|---|
| 0.64 | 0.68 | 0.66 | 40/74 | 0 | 3 | 1 |

Recall by tag: abbrev 0.82, combo 0.59, exact 0.86, lay 0.50, specific 0.64

Seconds per note: mean 1.4, p95 3.5 (cached LLM calls are near-instant). LLM calls: 0 new, 145 cached; tokens in/out: 0 / 0.

## Notes with errors

| note | missed (gold not predicted) | extra (predicted not gold) | extracted concepts |
|---|---|---|---|
| n004 | S72.001A | M84.359A | displaced fracture of right femoral neck |
| n005 |  | R10.A2 | passing kidney stones; severe left flank pain; CT confirms 4 mm stone in left kidney |
| n006 | Z95.5 | Z98.61 | HTN; HLD; CAD; s/p stent |
| n008 | J02.0 | J02.9 | strep throat |
| n010 | K21.9 | R12 | heartburn |
| n011 | J30.1 | J30.9 | hay fever |
| n014 | B00.1 | J01.81 | recurrent cold sore |
| n016 | N30.90 | N30.00 | bladder infection |
| n017 | A08.4 | R11.10 | vomiting; watery diarrhea; Mild dehydration |
| n018 | M51.26 | S33.140D | slipped disc at L4-L5 |
| n019 | M25.461 | M25.451 | knee swelling |
| n021 |  | M79.601 | pinched nerve in neck; numbness down right arm |
| n022 | H60.331 | H60.91 | right ear pain; discharge |
| n024 |  | R00.2 | palpitations; AFib with RVR |
| n025 | I50.9 | I50.23 | CHF |
| n026 | I11.0 | I10 | HTN; CHF |
| n027 | I12.9 | I10 | hypertension; CKD stage 4 |
| n028 | E11.22, N18.32 | E11.21, N18.30 | type 2 diabetes; diabetic CKD stage 3b; on insulin |
| n030 |  | E11.40 | T2DM; diabetic peripheral neuropathy |
| n031 | E11.621 | E11.9 | T2DM; ulcer on the right heel limited to skin breakdown |
| n033 | J45.41 | J45.901 | moderate persistent asthma; acute exacerbation |
| n034 | N39.0 | I95.9, R40.2240, R50.9, R78.81 | confused; febrile; hypotensive; blood and urine cultures grow E. coli; Sepsis due to E. coli from UTI |
| n036 | K35.80 | K35.890 | acute appendicitis |
| n037 | S61.211A |  |  |
| n042 | F17.210, Z68.36 | Z68.22 | obesity; BMI 36.4 |
| n045 | H66.92 | H66.002 | left ear infection |
| n047 |  | R05.9, R50.9 | positive COVID-19 PCR; fever; cough |
| n049 | M10.071 | M10.9 | gout attack |
| n053 | F33.2 | F33.9 | recurrent major depression |
| n055 | F02.80 |  | late onset Alzheimer's dementia |
| n057 | L89.152 | L89.892 | stage 2 pressure ulcer |
| n059 | Z00.00 |  |  |
| n066 |  | G81.90 | stroke; left-sided weakness |
| n069 | Z76.0 |  |  |

## Negation errors


## Rejected by validator

- n017 | A09 | evidence not found in note
- n029 | E10.9 | not among the retrieved candidates
- n032 | ABS.TAIN | not among the retrieved candidates

## Abstentions

- n032 | uses albuterol twice a month | The clinical note states 'uses albuterol twice a month'. The candidate list contains codes for tobacco (Z72.0), opioids (F11.90), alcohol (O99.315, F10.90), and inhalants (F18.90). Albuterol is a prescription medication for asthma management and does not fit any of these categories. No candidate code accurately reflects the documented albuterol use.
