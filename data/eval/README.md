# Evaluation set

`notes.jsonl`: 74 synthetic clinical notes, 86 diagnosis mentions, 93 gold codes (FY2027 ICD-10-CM).
All notes are invented. No real patient data.

Format and tag definitions: see `src/icd10_coder/evalset.py`.

| tag | mentions | what it tests |
|---|---|---|
| exact | 22 | wording close to the official description |
| lay | 26 | everyday words: "heart attack", "kidney stones", "shingles" |
| abbrev | 17 | clinical shorthand: HTN, CHF, AFib, ESRD |
| specific | 11 | laterality, encounter type (7th character), stage |
| combo | 10 | combination codes / one phrase → several codes (HTN + CKD → I12.9 + N18.4) |

Validate (checks every mention is in its note and every code is a real billable FY2027 code):

```bash
uv run python scripts/eval_retrieval.py   # validates first, then scores
```

## How labels were made

Written by hand (Claude, reviewed by the project author) using ICD-10-CM conventions.
Not reviewed by a certified coder, so treat these as good enough to *compare retrieval
methods*, not to claim clinical accuracy.

The validator already caught one stale label. Plantar fasciitis moved from M72.2 to a new
code family, M67.A0-, in FY2027. A model trained on older data would still answer M72.2.

## Labels worth a second look

Reasonable coders could disagree on these:

- **n036** "acute appendicitis without perforation": K35.80 (unspecified acute) vs K35.890 (other acute, without perforation or gangrene)
- **n021** "pinched nerve in neck" with arm numbness: M54.12 (cervical radiculopathy). The index route for "pinched nerve" leads to entrapment neuropathy instead
- **n042** "smokes a pack of cigarettes a day": F17.210 (nicotine dependence). ICD-10-CM guidance maps "smoker" to dependence
- **n045** "left ear infection": H66.92 (otitis media, unspecified). Could be argued as acute otitis media
- **n018** "slipped disc at L4-L5": M51.26 (lumbar disc displacement)
