"""Stage 5: the full pipeline, clinical note in -> validated ICD-10-CM codes out.

    note
     │ 1. EXTRACT  (LLM)  which conditions should be coded? exact quote + a
     │                    formal search phrase for each. Skips negated /
     │                    ruled-out findings. Splits "HTN and CHF" into parts.
     │ 2. RETRIEVE (no LLM) for each concept: hybrid + Index aliases (+ optional
     │                    reranker) -> top N candidate codes
     │ 3. SELECT   (LLM)  pick codes ONLY from the candidates, cite evidence
     │                    from the note, or abstain
     │ 4. VALIDATE (code) reject anything the LLM made up: codes that weren't
     ▼                    candidates, evidence that isn't in the note
    codes + evidence + abstentions

Why split it this way? Grounding. The LLM never invents a code from memory:
it can only choose among real FY2027 codes that retrieval put in front of it.
(Its memory is stale: it would still say M72.2 for plantar fasciitis.) Step 4
then checks the rules in code, because a prompt is a request, not a guarantee.
"""

import re
from dataclasses import dataclass, field

from pydantic import BaseModel, Field

from icd10_coder.abbreviations import expand_abbreviations
from icd10_coder.codes import format_code
from icd10_coder.llm import complete_json
from icd10_coder.rerank import reranked
from icd10_coder.search import (
    SearchHit,
    alias_keyword_search,
    alias_semantic_search,
    fused,
    keyword_search,
    rrf_merge,
    semantic_search,
)

# Best retriever from Stage 3.
HYBRID_INDEX = fused(semantic_search, keyword_search, alias_semantic_search, alias_keyword_search)


# ---------------------------------------------------------------- 1. extract

class Concept(BaseModel):
    quote: str = Field(description="Exact text copied from the note that states this condition.")
    search_phrase: str = Field(
        description="The condition in formal medical terminology, abbreviations expanded, "
        "including laterality, stage, type, acuity and encounter (initial/subsequent) if stated."
    )


class Extraction(BaseModel):
    concepts: list[Concept]


EXTRACT_SYSTEM = """You are a certified medical coder reading an outpatient or inpatient clinical note.
List every condition that should receive an ICD-10-CM diagnosis code.

Include:
- Diagnoses and chronic conditions the clinician affirms.
- Relevant status and history: status post stent, dependence on dialysis, long-term insulin use, BMI when obesity is documented.
- The reason for the encounter when there is no diagnosis (routine exam, medication refill).

Exclude:
- Anything negated, denied, ruled out, or described as "no evidence of".
- Signs and symptoms that are routinely part of a diagnosed condition (dysuria with a UTI).

Rules:
- "quote" must be copied exactly from the note, character for character.
- Make one concept per condition that needs its own code. "HTN and CHF" is two concepts.
- When ICD-10-CM links conditions by convention (hypertension with heart failure or with chronic kidney disease; diabetes "with" a complication), name the combination in the search_phrase, e.g. "hypertensive heart disease with heart failure", and still list the other condition separately.
- If nothing in the note should be coded, return an empty list."""


def extract(note: str) -> list[Concept]:
    return complete_json(EXTRACT_SYSTEM, f"Clinical note:\n{note}", Extraction).concepts


# --------------------------------------------------------------- 2. retrieve

def retrieve(concept: Concept, n: int, use_reranker: bool) -> list[SearchHit]:
    """Search with both the formal phrase and the original quote, fuse the results.

    The formal phrase usually matches official descriptions better; the quote
    keeps lay wording that the Index aliases know ("kidney stones").
    """
    queries = [expand_abbreviations(concept.search_phrase), expand_abbreviations(concept.quote)]
    if use_reranker:
        retriever = reranked(HYBRID_INDEX, "medcpt", candidates=20, with_alias=True, blend=True)
    else:
        retriever = HYBRID_INDEX
    return rrf_merge([retriever(q, n) for q in queries], n)


# ----------------------------------------------------------------- 3. select

class Choice(BaseModel):
    concept_id: int = Field(description="Number of the concept this code is for.")
    code: str = Field(description="One code, copied exactly from that concept's candidate list.")
    evidence: str = Field(description="Exact text copied from the note that supports this code.")


class Abstention(BaseModel):
    concept_id: int
    reason: str = Field(description="Why none of the candidates fits.")


class Selection(BaseModel):
    choices: list[Choice]
    abstentions: list[Abstention]


SELECT_SYSTEM = """You are a certified medical coder assigning ICD-10-CM codes (FY2027).
For each numbered concept you get candidate codes found by a search system.

Rules:
- Choose ONLY codes from that concept's candidate list. Never write a code from memory.
- Pick the most specific code the note supports. If a detail (laterality, type, stage) is not documented, use the "unspecified" code. Never assume details that are not written.
- A concept may need more than one code, e.g. a combination code plus a code for the stage, or obesity plus a BMI code.
- Follow ICD-10-CM conventions: hypertension with heart failure or with CKD is coded as hypertensive heart/kidney disease (I11/I12/I13) plus a code for the heart failure or CKD stage; "with" links diabetes to its complications; injuries use 7th character A for the initial encounter.
- Do not code the same condition twice.
- "evidence" must be copied exactly from the note.
- If no candidate fits a concept, abstain for that concept and say why. A missing code is better than a wrong one."""


def _format_candidates(concepts: list[Concept], candidates: list[list[SearchHit]]) -> str:
    blocks = []
    for i, (concept, hits) in enumerate(zip(concepts, candidates), start=1):
        lines = [f'Concept {i}: "{concept.quote}" ({concept.search_phrase})']
        lines += [f"  - {h.code}: {h.description}" for h in hits]
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


def select(note: str, concepts: list[Concept], candidates: list[list[SearchHit]]) -> Selection:
    user = f"Clinical note:\n{note}\n\nConcepts and candidate codes:\n\n{_format_candidates(concepts, candidates)}"
    return complete_json(SELECT_SYSTEM, user, Selection)


# --------------------------------------------------------------- 4. validate

def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def _evidence_in_note(evidence: str, note: str) -> bool:
    """True if every piece of the evidence is copied from the note.

    Models often stitch quotes from different sentences: "right ankle sprain...
    Initial encounter" or "57F with stroke, MRI confirms acute infarct." Each
    piece is real, but the joined string isn't a substring of the note. So split
    on ellipses and sentence/clause punctuation and check each piece. Invented
    text still fails, because some piece of it won't be in the note.
    """
    note_n = _normalize(note)
    pieces = [_normalize(p) for p in re.split(r"\.\.\.|…|[.;,]", evidence)]
    pieces = [p for p in pieces if p]
    return bool(pieces) and all(p in note_n for p in pieces)


def _normalize_code(code: str) -> str:
    raw = code.strip().upper().replace(".", "")
    return format_code(raw)


@dataclass
class CodedDiagnosis:
    code: str
    description: str
    evidence: str
    concept: str


@dataclass
class PipelineResult:
    codes: list[CodedDiagnosis] = field(default_factory=list)
    abstentions: list[tuple[str, str]] = field(default_factory=list)  # (concept quote, reason)
    rejected: list[tuple[str, str]] = field(default_factory=list)     # (code, why rejected)
    concepts: list[Concept] = field(default_factory=list)


# Defaults from the Stage 5 end-to-end eval (reports/pipeline_*): 5 candidates beat 20
# (F1 0.66 vs 0.61: fewer distractors for a small model), and the reranker didn't help
# end to end (F1 0.61) while adding ~2 s per note, so it stays optional.
def code_note(note: str, n_candidates: int = 5, use_reranker: bool = False) -> PipelineResult:
    result = PipelineResult()

    concepts = extract(note)
    # Validate extraction: a quote not in the note means the model paraphrased or invented it.
    for c in concepts:
        if _normalize(c.quote) not in _normalize(note):
            result.rejected.append((c.quote, "extracted quote not found in note"))
    concepts = [c for c in concepts if _normalize(c.quote) in _normalize(note)]
    result.concepts = concepts
    if not concepts:
        return result

    candidates = [retrieve(c, n_candidates, use_reranker) for c in concepts]
    selection = select(note, concepts, candidates)

    seen: set[str] = set()
    for choice in selection.choices:
        idx = choice.concept_id - 1
        code = _normalize_code(choice.code)
        if not 0 <= idx < len(concepts):
            result.rejected.append((code, f"unknown concept id {choice.concept_id}"))
            continue
        allowed = {h.code: h for h in candidates[idx]}
        if code not in allowed:
            # The key guardrail: the model wrote a code it wasn't offered (from memory, or a typo).
            result.rejected.append((code, "not among the retrieved candidates"))
            continue
        if not _evidence_in_note(choice.evidence, note):
            result.rejected.append((code, "evidence not found in note"))
            continue
        if code in seen:
            continue
        seen.add(code)
        result.codes.append(
            CodedDiagnosis(code, allowed[code].description, choice.evidence, concepts[idx].quote)
        )

    # Small models sometimes list the candidates they ruled out as "abstentions"
    # even when they did code the concept. Only a concept with no code is a real abstention.
    coded_concepts = {c.concept for c in result.codes}
    for a in selection.abstentions:
        if 0 <= a.concept_id - 1 < len(concepts) and concepts[a.concept_id - 1].quote not in coded_concepts:
            result.abstentions.append((concepts[a.concept_id - 1].quote, a.reason))

    return result
