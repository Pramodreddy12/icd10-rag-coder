"""HTTP API: request validation, response shape, and error mapping.

TestClient(app) without a `with` block skips the startup hook, so the embedding
model isn't loaded; code_note and db.connect are faked.
"""

import pytest
from fastapi.testclient import TestClient

from icd10_coder import api
from icd10_coder.pipeline import CodedDiagnosis, Concept, PipelineResult

client = TestClient(api.app)


@pytest.fixture
def fake_pipeline(monkeypatch):
    def fake(note, n_candidates, use_reranker):
        return PipelineResult(
            codes=[CodedDiagnosis("S93.402A", "Sprain of left ankle, initial", "Left ankle sprain", "Left ankle sprain")],
            abstentions=[("knee pain", "no candidate fits")],
            rejected=[("S93.401A", "evidence not found in note")],
            concepts=[Concept(quote="Left ankle sprain", search_phrase="sprain of left ankle")],
        )
    monkeypatch.setattr(api, "code_note", fake)


def test_code_returns_codes_and_details(fake_pipeline):
    r = client.post("/code", json={"note": "Left ankle sprain."})
    assert r.status_code == 200
    body = r.json()
    assert body["codes"][0]["code"] == "S93.402A"
    assert body["abstentions"] == [{"concept": "knee pain", "reason": "no candidate fits"}]
    assert body["rejected"][0]["item"] == "S93.401A"
    assert body["concepts"] == ["Left ankle sprain"]


@pytest.mark.parametrize("payload", [
    {"note": ""},
    {"note": "   "},
    {"note": "x" * (api.MAX_NOTE_CHARS + 1)},
    {"note": "ok", "n_candidates": 0},
    {},
])
def test_bad_input_is_422(fake_pipeline, payload):
    assert client.post("/code", json=payload).status_code == 422


def test_misconfiguration_is_503(monkeypatch):
    def broken(*a, **k):
        raise SystemExit("Can't reach Postgres")
    monkeypatch.setattr(api, "code_note", broken)
    r = client.post("/code", json={"note": "HTN"})
    assert r.status_code == 503
    assert "Postgres" in r.json()["detail"]


def test_health_reports_database_down(monkeypatch):
    def down():
        raise SystemExit("down")
    monkeypatch.setattr(api.db, "connect", down)
    body = client.get("/health").json()
    assert body["status"] == "degraded"
    assert body["database"] == "unreachable"
