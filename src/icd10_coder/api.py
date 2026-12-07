"""Stage 6: HTTP API around the pipeline.

Run:   uv run uvicorn icd10_coder.api:app --port 8000
Docs:  http://localhost:8000/docs  (FastAPI generates them from the models below)

    GET  /health   is the database reachable? which LLM is configured?
    POST /code     {"note": "..."}  ->  codes + evidence, abstentions, rejections

Design notes:
- Endpoints are plain `def`, not `async def`. The pipeline is blocking (database,
  embedding model, LLM over HTTP), and FastAPI runs `def` endpoints in a thread
  pool, so one slow request doesn't freeze the server.
- The request/response shapes are Pydantic models. FastAPI validates input
  (empty or huge notes get a 422 before any work is done) and documents the API.
- Startup loads the embedding model once ("warm-up"), so the first user request
  isn't the one that waits for it to load.
- The pipeline's helpers raise SystemExit with a friendly message when something
  is misconfigured (database down, no API key, daily quota used up). That's right
  for a command-line script, but a server must not exit: we turn it into a 503.
"""

import time
from contextlib import asynccontextmanager

import openai
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from icd10_coder import db
from icd10_coder.config import settings
from icd10_coder.embeddings import get_model
from icd10_coder.pipeline import code_note

MAX_NOTE_CHARS = 10_000  # a long progress note; also caps LLM cost per request


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_model()  # warm-up: load the embedding model before taking requests
    yield


app = FastAPI(
    title="ICD-10-CM Coding Assistant",
    description="Suggests ICD-10-CM codes for a clinical note, with evidence. Synthetic notes only.",
    version="0.1.0",
    lifespan=lifespan,
)


# ------------------------------------------------------------------- models

class CodeRequest(BaseModel):
    note: str = Field(min_length=1, max_length=MAX_NOTE_CHARS, description="The clinical note text.")
    n_candidates: int = Field(5, ge=1, le=20, description="Candidate codes retrieved per condition.")
    use_reranker: bool = Field(False, description="Rerank candidates with MedCPT (slower).")


class CodeOut(BaseModel):
    code: str
    description: str
    evidence: str = Field(description="Text from the note that supports the code.")
    concept: str = Field(description="The condition (as quoted from the note) this code is for.")


class AbstentionOut(BaseModel):
    concept: str
    reason: str


class RejectionOut(BaseModel):
    item: str = Field(description="The code (or quote) the validator blocked.")
    reason: str


class CodeResponse(BaseModel):
    codes: list[CodeOut]
    abstentions: list[AbstentionOut]
    rejected: list[RejectionOut]
    concepts: list[str] = Field(description="Conditions the pipeline found in the note.")
    model: str
    seconds: float


class HealthResponse(BaseModel):
    status: str
    database: str
    model: str


# ---------------------------------------------------------------- endpoints

@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    try:
        with db.connect() as conn:
            conn.execute("SELECT 1")
        database = "ok"
    except SystemExit:
        database = "unreachable"
    status = "ok" if database == "ok" else "degraded"
    return HealthResponse(status=status, database=database, model=settings.llm_model)


@app.post("/code", response_model=CodeResponse)
def code(req: CodeRequest) -> CodeResponse:
    if not req.note.strip():
        raise HTTPException(422, "The note is empty.")
    start = time.perf_counter()
    try:
        result = code_note(req.note, n_candidates=req.n_candidates, use_reranker=req.use_reranker)
    except SystemExit as e:
        # Misconfiguration: database down, missing key, quota used up. Not the client's fault.
        raise HTTPException(503, str(e)) from None
    except openai.OpenAIError as e:
        # The LLM provider failed even after retries.
        raise HTTPException(502, f"LLM request failed: {e}") from None

    return CodeResponse(
        codes=[CodeOut(code=c.code, description=c.description, evidence=c.evidence, concept=c.concept)
               for c in result.codes],
        abstentions=[AbstentionOut(concept=q, reason=r) for q, r in result.abstentions],
        rejected=[RejectionOut(item=i, reason=r) for i, r in result.rejected],
        concepts=[c.quote for c in result.concepts],
        model=settings.llm_model,
        seconds=round(time.perf_counter() - start, 2),
    )
