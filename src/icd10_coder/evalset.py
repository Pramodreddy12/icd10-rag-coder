"""Load and validate the synthetic evaluation set (data/eval/notes.jsonl).

Format: one JSON object per line (JSONL), one clinical note each:

    {
      "id": "n027",
      "note": "68M with hypertension and CKD stage 4, creatinine 3.1.",
      "diagnoses": [
        {"mention": "hypertension and CKD stage 4",   # exact words from the note
         "codes": ["I12.9", "N18.4"],                 # correct (gold) codes for it
         "tag": "combo"}                              # what makes this case hard
      ],
      "not_coded": []    # things mentioned but NOT to be coded (negated, ruled out)
    }

Why each diagnosis has its own "mention": it lets us test retrieval on its own
(search for the mention, check the gold codes come back) before the LLM step
exists. Later, the full pipeline gets only the note and must find everything.

Tags (so results can be broken down by difficulty):
  exact    - wording close to the official description
  lay      - everyday words ("heart attack" for myocardial infarction)
  abbrev   - clinical abbreviations (HTN, CHF, AFib)
  specific - code depends on detail: laterality, encounter type, stage
  combo    - one phrase maps to a combination code and/or several codes

Gold labels were written by hand (by Claude, then reviewed), not by a certified
coder. They're good enough to compare retrieval methods against each other,
not to claim clinical accuracy.
"""

import json
from dataclasses import dataclass, field
from pathlib import Path

from icd10_coder.db import connect

EVAL_FILE = Path(__file__).resolve().parents[2] / "data" / "eval" / "notes.jsonl"
TAGS = {"exact", "lay", "abbrev", "specific", "combo"}


@dataclass
class Diagnosis:
    mention: str
    codes: list[str]   # dotted, e.g. "E11.65"
    tag: str


@dataclass
class EvalNote:
    id: str
    note: str
    diagnoses: list[Diagnosis]
    not_coded: list[str] = field(default_factory=list)


def load_eval_set(path: Path = EVAL_FILE) -> list[EvalNote]:
    notes = []
    with path.open(encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            if not line.strip():
                continue
            raw = json.loads(line)
            notes.append(
                EvalNote(
                    id=raw["id"],
                    note=raw["note"],
                    diagnoses=[Diagnosis(**d) for d in raw["diagnoses"]],
                    not_coded=raw.get("not_coded", []),
                )
            )
    return notes


def validate(notes: list[EvalNote]) -> list[str]:
    """Return a list of problems (empty list = valid)."""
    problems = []

    ids = [n.id for n in notes]
    if len(ids) != len(set(ids)):
        problems.append("duplicate note ids")

    # Every gold code must be a real, billable code in our table.
    # The table stores codes without the dot, so strip it before comparing.
    with connect() as conn:
        known = {row[0] for row in conn.execute("SELECT code FROM icd10_codes")}

    for n in notes:
        for d in n.diagnoses:
            if d.mention not in n.note:
                problems.append(f"{n.id}: mention not in note: {d.mention!r}")
            if d.tag not in TAGS:
                problems.append(f"{n.id}: unknown tag {d.tag!r}")
            for code in d.codes:
                if code.replace(".", "") not in known:
                    problems.append(f"{n.id}: not a billable ICD-10-CM code: {code}")
        for phrase in n.not_coded:
            if phrase not in n.note:
                problems.append(f"{n.id}: not_coded phrase not in note: {phrase!r}")

    return problems
