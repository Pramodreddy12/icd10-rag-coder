# Pipeline eval: `top20` ({'n_candidates': 20, 'use_reranker': False})

Model: `qwen3.5:4b`. 74 notes, 93 gold codes, 99 predicted.

| precision | recall | F1 | exact notes | negation errors | rejected | abstentions |
|---|---|---|---|---|---|---|
| 0.60 | 0.63 | 0.61 | 38/74 | 0 | 2 | 1 |

Recall by tag: abbrev 0.71, combo 0.41, exact 0.86, lay 0.50, specific 0.73

Seconds per note: mean 1.5, p95 3.7 (cached LLM calls are near-instant). LLM calls: 0 new, 145 cached; tokens in/out: 0 / 0.

## Notes with errors

| note | missed (gold not predicted) | extra (predicted not gold) | extracted concepts |
|---|---|---|---|
| n001 | E11.65 | E11.9 | type 2 diabetes; essential hypertension |
| n004 | S72.001A | S72.041A | displaced fracture of right femoral neck |
| n005 |  | R10.A2 | passing kidney stones; severe left flank pain; CT confirms 4 mm stone in left kidney |
| n006 | I25.10, Z95.5 | I25.9, Z98.61 | HTN; HLD; CAD; s/p stent |
| n010 | K21.9 | R12 | heartburn |
| n011 | J30.1 | J30.2 | hay fever |
| n012 | M77.11 | M25.321 | right tennis elbow |
| n016 | N30.90 | N30.00 | bladder infection |
| n017 | A08.4 | A09, R11.10 | vomiting; watery diarrhea; Mild dehydration |
| n018 | M51.26 | M51.86 | slipped disc at L4-L5 |
| n019 | M25.461 | M25.451 | knee swelling |
| n021 |  | G56.91 | pinched nerve in neck; numbness down right arm |
| n023 | E03.9 | E89.0 | low thyroid |
| n024 |  | R00.2 | palpitations; AFib with RVR |
| n025 | I50.9 | I50.23 | CHF |
| n026 | I11.0 | I10 | HTN; CHF |
| n027 | I12.9 | I15.9 | hypertension; CKD stage 4 |
| n029 |  | E10.9 | type 1 diabetic; DKA |
| n030 | E11.42 | E11.40, E11.9 | T2DM; diabetic peripheral neuropathy |
| n031 | E11.621, L97.411 | E11.9, L97.511 | T2DM; ulcer on the right heel limited to skin breakdown |
| n034 | N39.0 | B96.20, I95.9, R40.2240, R50.9 | confused; febrile; hypotensive; blood and urine cultures grow E. coli; Sepsis due to E. coli from UTI |
| n036 | K35.80 | K35.890 | acute appendicitis |
| n037 | S61.211A |  |  |
| n042 | E66.9, F17.210, Z68.36 | E66.09, Z68.37 | obesity; BMI 36.4 |
| n043 | F10.20 |  | alcohol dependence |
| n045 | H66.92 | H60.02 | left ear infection |
| n047 |  | R05.9, R50.9 | positive COVID-19 PCR; fever; cough |
| n049 | M10.071 | M10.9 | gout attack |
| n053 | F33.2 | F33.9 | recurrent major depression |
| n055 | F02.80 |  | late onset Alzheimer's dementia |
| n058 | E66.01 | E66.813 | morbid obesity; BMI 43 |
| n059 | Z00.00 |  |  |
| n066 |  | G81.90 | stroke; left-sided weakness |
| n067 | J06.9 | J22 | URI |
| n069 | Z76.0 |  |  |
| n073 | J11.1 | J11.89 | clinical flu |

## Negation errors


## Rejected by validator

- n022 | H92.11 | not among the retrieved candidates
- n043 | F10.2 | not among the retrieved candidates

## Abstentions

- n032 | uses albuterol twice a month | The candidate codes provided do not include a code for albuterol use. The list contains codes for tobacco, opioids, alcohol, inhalants, cocaine, and other substances, but no specific code for beta-agonist (albuterol) use.
