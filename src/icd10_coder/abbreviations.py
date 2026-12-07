"""Expand clinical abbreviations before searching ("HTN" -> "hypertension").

Why: neither retriever can decode shorthand. Embedding models saw "HTN" rarely in
training, and no ICD-10 description contains the string "HTN", so both semantic
and keyword search miss it (abbrev recall@5 was 0.29 / 0.06 at baseline).

This is a "query rewriting" step: we change the query, not the index.

Design choices:
- Case-sensitive and whole-word only. "RA" (rheumatoid arthritis) must not fire
  inside "RADIATION", and lower-case "ms" is usually milliseconds, not multiple
  sclerosis.
- A general list of common clinical abbreviations, not only the ones in our eval
  set. Writing the list while looking at the eval misses would inflate the score
  (overfitting to the test set). The honest fix is a held-out set, see README.
- Known limitation: abbreviations are ambiguous. "PE" is pulmonary embolism or
  physical exam; "MS" is multiple sclerosis or mitral stenosis. A dictionary
  picks one meaning. An LLM reading the whole note (Stage 5) can disambiguate.
"""

import re

ABBREVIATIONS: dict[str, str] = {
    # cardiovascular
    "HTN": "hypertension",
    "CAD": "coronary artery disease",
    "CHF": "congestive heart failure",
    "HFrEF": "heart failure with reduced ejection fraction",
    "HFpEF": "heart failure with preserved ejection fraction",
    "MI": "myocardial infarction",
    "STEMI": "ST elevation myocardial infarction",
    "NSTEMI": "non-ST elevation myocardial infarction",
    "ACS": "acute coronary syndrome",
    "AF": "atrial fibrillation",
    "AFib": "atrial fibrillation",
    "Afib": "atrial fibrillation",
    "A-fib": "atrial fibrillation",
    "RVR": "rapid ventricular response",
    "SVT": "supraventricular tachycardia",
    "PAD": "peripheral arterial disease",
    "AAA": "abdominal aortic aneurysm",
    "DVT": "deep vein thrombosis",
    "PE": "pulmonary embolism",
    "VTE": "venous thromboembolism",
    "CABG": "coronary artery bypass graft",
    "HLD": "hyperlipidemia",
    "CVA": "cerebrovascular accident stroke",
    "TIA": "transient ischemic attack",
    # respiratory
    "COPD": "chronic obstructive pulmonary disease",
    "OSA": "obstructive sleep apnea",
    "URI": "upper respiratory infection",
    "PNA": "pneumonia",
    "ARDS": "acute respiratory distress syndrome",
    "SOB": "shortness of breath",
    # renal / urology
    "CKD": "chronic kidney disease",
    "ESRD": "end stage renal disease",
    "AKI": "acute kidney injury",
    "UTI": "urinary tract infection",
    "BPH": "benign prostatic hyperplasia",
    # endocrine
    "DM": "diabetes mellitus",
    "T1DM": "type 1 diabetes mellitus",
    "T2DM": "type 2 diabetes mellitus",
    "DKA": "diabetic ketoacidosis",
    # GI / liver
    "GERD": "gastroesophageal reflux disease",
    "PUD": "peptic ulcer disease",
    "IBS": "irritable bowel syndrome",
    "IBD": "inflammatory bowel disease",
    "SBO": "small bowel obstruction",
    "N/V": "nausea and vomiting",
    "HCV": "hepatitis C",
    "HBV": "hepatitis B",
    # musculoskeletal
    "OA": "osteoarthritis",
    "RA": "rheumatoid arthritis",
    "LBP": "low back pain",
    "fx": "fracture",
    "Fx": "fracture",
    # neuro / psych
    "MS": "multiple sclerosis",
    "MDD": "major depressive disorder",
    "GAD": "generalized anxiety disorder",
    "PTSD": "post-traumatic stress disorder",
    "ADHD": "attention deficit hyperactivity disorder",
    "HA": "headache",
    # infections / ENT
    "AOM": "acute otitis media",
    "OM": "otitis media",
    "HSV": "herpes simplex virus",
    # general
    "s/p": "status post",
    "S/P": "status post",
    "h/o": "history of",
    "hx": "history of",
    "CP": "chest pain",
}

# One regex for all keys. Longest first, so "NSTEMI" wins over "STEMI" and
# "T2DM" over "DM". The lookarounds mean "not touching a letter, digit, / or -",
# i.e. whole-word matching that also works for keys like "s/p" and "A-fib".
_PATTERN = re.compile(
    r"(?<![\w/-])("
    + "|".join(re.escape(k) for k in sorted(ABBREVIATIONS, key=len, reverse=True))
    + r")(?![\w/-])"
)


def expand_abbreviations(text: str) -> str:
    """'HTN and CHF' -> 'hypertension and congestive heart failure'."""
    return _PATTERN.sub(lambda m: ABBREVIATIONS[m.group(1)], text)
