"""The validator: the code that enforces what the prompt only asks for.

The LLM and retrieval steps are replaced with fakes (pytest's monkeypatch), so
these tests run in milliseconds with no database, model or API key, and they
test exactly one thing: does step 4 accept and reject the right outputs?
"""

import pytest

from icd10_coder import pipeline
from icd10_coder.pipeline import Abstention, Choice, Concept, Selection, _evidence_in_note
from icd10_coder.search import SearchHit

NOTE = "62M with T2DM, A1c 9.1. Also HTN. Left ankle sprain. Initial visit. No chest pain."

CANDIDATES = [
    SearchHit("E11.65", "Type 2 diabetes mellitus with hyperglycemia", 1.0),
    SearchHit("E11.9", "Type 2 diabetes mellitus without complications", 0.9),
]


def run(monkeypatch, concepts, choices, abstentions=()):
    """Run code_note with fake extract/retrieve/select steps."""
    monkeypatch.setattr(pipeline, "extract", lambda note: concepts)
    monkeypatch.setattr(pipeline, "retrieve", lambda c, n, rerank: CANDIDATES)
    monkeypatch.setattr(
        pipeline, "select",
        lambda note, cs, cands: Selection(choices=list(choices), abstentions=list(abstentions)),
    )
    return pipeline.code_note(NOTE)


T2DM = Concept(quote="T2DM, A1c 9.1", search_phrase="type 2 diabetes with hyperglycemia")


def test_accepts_valid_choice(monkeypatch):
    r = run(monkeypatch, [T2DM], [Choice(concept_id=1, code="E11.65", evidence="T2DM, A1c 9.1")])
    assert [c.code for c in r.codes] == ["E11.65"]
    assert r.rejected == []


def test_rejects_code_not_among_candidates(monkeypatch):
    # The model "remembered" a code instead of choosing from the list: the key guardrail.
    r = run(monkeypatch, [T2DM], [Choice(concept_id=1, code="E11.8", evidence="T2DM")])
    assert r.codes == []
    assert r.rejected == [("E11.8", "not among the retrieved candidates")]


def test_rejects_invented_evidence(monkeypatch):
    r = run(monkeypatch, [T2DM], [Choice(concept_id=1, code="E11.65", evidence="blood sugar 400")])
    assert r.codes == []
    assert r.rejected == [("E11.65", "evidence not found in note")]


def test_rejects_unknown_concept_id(monkeypatch):
    r = run(monkeypatch, [T2DM], [Choice(concept_id=7, code="E11.65", evidence="T2DM")])
    assert r.codes == []
    assert "unknown concept id" in r.rejected[0][1]


def test_normalizes_code_format(monkeypatch):
    # "e1165" and "E11.65" are the same code.
    r = run(monkeypatch, [T2DM], [Choice(concept_id=1, code="e1165", evidence="T2DM")])
    assert [c.code for c in r.codes] == ["E11.65"]


def test_same_code_kept_once(monkeypatch):
    choices = [Choice(concept_id=1, code="E11.65", evidence="T2DM")] * 2
    r = run(monkeypatch, [T2DM], choices)
    assert len(r.codes) == 1


def test_drops_concepts_whose_quote_is_not_in_note(monkeypatch):
    invented = Concept(quote="history of gout", search_phrase="gout")
    r = run(monkeypatch, [invented], [])
    assert r.concepts == []
    assert r.rejected == [("history of gout", "extracted quote not found in note")]


def test_abstention_kept_only_when_concept_has_no_code(monkeypatch):
    htn = Concept(quote="HTN", search_phrase="hypertension")
    r = run(
        monkeypatch, [T2DM, htn],
        [Choice(concept_id=1, code="E11.65", evidence="T2DM")],
        [Abstention(concept_id=1, reason="ruled out E11.9"),  # coded: not a real abstention
         Abstention(concept_id=2, reason="no candidate fits")],
    )
    assert r.abstentions == [("HTN", "no candidate fits")]


@pytest.mark.parametrize("evidence, expected", [
    ("Left ankle sprain", True),
    ("left   ANKLE sprain", True),                       # case and spacing don't matter
    ("Left ankle sprain... Initial visit", True),        # stitched real quotes
    ("Left ankle sprain. Initial visit.", True),
    ("62M with T2DM, Also HTN", True),                   # pieces split on commas too
    ("Left ankle fracture", False),                      # invented
    ("Left ankle sprain... right knee pain", False),     # one invented piece fails all
    ("", False),
    ("...", False),
])
def test_evidence_in_note(evidence, expected):
    assert _evidence_in_note(evidence, NOTE) is expected
