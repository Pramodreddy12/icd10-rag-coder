# ICD-10-CM Coding Assistant (RAG)

[![CI](https://github.com/Pramodreddy12/icd10-rag-coder/actions/workflows/ci.yml/badge.svg)](https://github.com/Pramodreddy12/icd10-rag-coder/actions/workflows/ci.yml)

Paste a clinical note, get ICD-10-CM diagnosis codes back. Every code comes with the sentence from the note that supports it, and the assistant says "no confident code" instead of guessing.

The LLM never writes a code from memory. It can only choose among real FY2027 codes that a search step retrieved, and code then checks its answer: codes it wasn't offered and evidence that isn't in the note are rejected.

Available as a **REST API**, a **web UI**, and an **MCP server** (so Claude Desktop and other AI assistants can use it as a tool). Measured at every stage on a labeled test set.

> **Synthetic notes only.** No real patient data is used anywhere in this project. Suggestions are for review by a certified coder, not for billing.

```text
Note:   "24F rolled her left ankle playing basketball. Left ankle sprain. Initial visit."

Codes:  S93.402A  Sprain of unspecified ligament of left ankle, initial encounter
        evidence: "Left ankle sprain. Initial visit."
```

## How it works

```mermaid
flowchart TD
    N[Clinical note] --> E["1 · Extract (LLM)<br/>conditions to code, each with an exact quote;<br/>skips negated / ruled-out findings"]
    E --> R["2 · Retrieve (no LLM)<br/>hybrid search: pgvector semantic + Postgres full-text<br/>+ CMS Alphabetic Index aliases + abbreviation expansion<br/>fused with Reciprocal Rank Fusion → top 5 codes"]
    R --> S["3 · Select (LLM)<br/>pick codes ONLY from the candidates,<br/>quote evidence, or abstain"]
    S --> V["4 · Validate (code, not prompt)<br/>reject codes not offered, evidence not in the note"]
    V --> O[Codes + evidence + abstentions]
    O --> API[FastAPI] & UI[Streamlit] & MCP[MCP server]
```

**Why this shape.** LLMs remember stale codes: one will happily say `M72.2` for plantar fasciitis, which is not a billable code in FY2027. So retrieval grounds the model in the real code set, and step 4 enforces the rules in code, because a prompt is a request, not a guarantee.

## Results

Measured on 74 synthetic notes (86 diagnosis mentions, 93 gold codes), tagged by difficulty: `exact` wording, `abbrev` (HTN, CHF), `lay` terms ("kidney stones"), `specific` (laterality, encounter), `combo` (conditions ICD-10 codes together). Full reports in [reports/](reports/).

### End to end (note → codes), local model `qwen3.5:4b`

| candidates per condition | precision | recall | F1 | notes fully correct |
|---|---|---|---|---|
| 20 | 0.60 | 0.63 | 0.61 | 38/74 |
| **5 (default)** | **0.64** | **0.68** | **0.66** | **40/74** |
| 5, after reranking | 0.60 | 0.62 | 0.61 | 35/74 |

### Retrieval only (is the right code in the top k?)

| retriever | recall@1 | recall@5 | recall@20 | MRR |
|---|---|---|---|---|
| semantic search (bge-small) | 0.40 | 0.59 | 0.71 | 0.51 |
| keyword search (Postgres full-text) | 0.20 | 0.35 | 0.45 | 0.30 |
| hybrid (RRF) | 0.29 | 0.52 | 0.71 | 0.42 |
| **hybrid + Index aliases + abbreviations** | **0.62** | **0.85** | **0.92** | **0.76** |
| + MedCPT reranker, alias context, rank blending | 0.66 | 0.88 | 0.92 | 0.78 |

## What I learned (the decisions behind the numbers)

1. **Fix the query and the data, not just the model.** No embedding model decodes "HTN", and "kidney stones" appears in no code description. Expanding abbreviations took that category from 0.29 to 0.71 recall@5. Indexing the CMS Alphabetic Index (the lookup book human coders use, ~116k aliases) took lay terms from 0.42 to 0.69.
2. **Hybrid search isn't automatically better.** Plain semantic + keyword fusion *lowered* recall@5 (0.59 → 0.52): keyword search returns noise for lay terms, and equal-weight fusion lets the noise push good results down. It only paid off once the queries were fixed.
3. **Off-the-shelf rerankers made things worse** (MRR 0.76 → ~0.52). They compared the query only with the official description, so "heart attack" vs "Acute myocardial infarction" looked like a mismatch. Showing the reranker the matching alias and blending its ranking with retrieval's fixed it (recall@5 0.88).
4. **Measure the whole system, not one stage.** The reranker won in isolation but lost end to end, and cost ~2 s per note. Fewer candidates (5 instead of 20) also helped: fewer distractors for a small model. Both are off by default now.
5. **Guardrails need tests of their own.** The evidence check first required an exact substring, and it silently threw away 5 correct codes because the model stitched real quotes together ("Left ankle sprain... Initial visit"). Now each piece is checked, which keeps invented text out and raised F1 from 0.58 to 0.61.
6. **Approximate search can drop results silently.** pgvector's HNSW returns at most `hnsw.ef_search` rows (default 40), so `LIMIT 50` quietly returned 40. Raising it to 200 also lifted recall.
7. **Small things that bite in production:** ties in `ORDER BY` made evals flaky until a tie-break was added; error messages leaked the database password until they were redacted; the Docker image was 5.2 GB until the CUDA build of PyTorch and uv's cache were kept out (now 678 MB compressed).

## Run it locally

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/), [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Ollama](https://ollama.com) (free local LLM; or a free Gemini key, see `.env.example`). Commands are the same in PowerShell and bash, except `copy` (`cp` in bash).

**One-time setup (~10 minutes, mostly embedding 190k texts on the CPU):**

```bash
git clone <this repo> && cd <repo folder>
docker compose up -d                       # Postgres 17 + pgvector on port 5433
uv sync                                    # Python 3.12 + dependencies
copy .env.example .env                     # defaults to the local Ollama model
ollama pull qwen3.5:4b                     # ~3.3 GB
uv run python scripts/download_icd10.py    # FY2027 code files from CMS (public domain)
uv run python scripts/ingest.py            # parse, embed, load Postgres, build HNSW indexes
```

**Every time:**

```bash
docker compose up -d                                 # database (if it isn't running)
uv run uvicorn icd10_coder.api:app --port 8000       # API, docs at http://localhost:8000/docs
uv run streamlit run ui/app.py                       # UI at http://localhost:8501 (second terminal)
```

Open http://localhost:8501, pick an example note, and click **Suggest codes**. Expect 10-40 s per note on a laptop GPU.

**Or everything in containers:** `docker compose --profile app up -d --build` starts the database, API (:8000) and UI (:8501). The setup steps above (download + ingest) are still needed once.

### API

```bash
curl -X POST localhost:8000/code -H "Content-Type: application/json" \
  -d '{"note": "24F rolled her left ankle. Left ankle sprain. Initial visit."}'
```

Returns `codes` (code, description, evidence, condition), `abstentions`, and what the validator `rejected`. `GET /health` checks the database. Bad input returns 422, misconfiguration (database down, no API key) 503 with the reason, and LLM failures 502.

### MCP server (Claude Desktop)

Three tools over stdio ([mcp_server.py](src/icd10_coder/mcp_server.py)):

| Tool | What it does |
|---|---|
| `code_clinical_note(note)` | The full pipeline |
| `search_icd10_codes(query, limit)` | Hybrid search ("kidney stones", "CHF") |
| `lookup_icd10_code(code)` | Is it a billable FY2027 code? If not (e.g. `M72.2`), lists the billable codes under it |

Add to Claude Desktop's config (Settings → Developer → Edit Config) and restart it:

```json
{
  "mcpServers": {
    "icd10-coder": {
      "command": "uv",
      "args": ["run", "--directory", "C:\\path\\to\\this\\repo", "python", "-m", "icd10_coder.mcp_server"]
    }
  }
}
```

### Tests and evals

```bash
uv run pytest -rs                                  # 35 tests
uv run python scripts/eval_retrieval.py            # retrieval recall@k / MRR -> reports/
uv run python scripts/eval_pipeline.py top5        # end-to-end precision / recall -> reports/
```

Unit and API tests replace the LLM and search with fakes, so they test the guardrails with nothing running. Integration tests use the real database (search quality, eval-set validity, the MCP server over stdio) and skip themselves when it isn't available, as in CI. GitHub Actions runs the tests and builds the Docker image on every push.

## Project structure

| Path | What it does |
|---|---|
| `src/icd10_coder/pipeline.py` | The 4-step pipeline: extract → retrieve → select → validate |
| `src/icd10_coder/search.py` | Semantic, keyword and alias retrievers; Reciprocal Rank Fusion |
| `src/icd10_coder/abbreviations.py` | Clinical abbreviation expansion (query rewriting) |
| `src/icd10_coder/rerank.py` | Cross-encoder reranking with alias context and rank blending |
| `src/icd10_coder/llm.py` | OpenAI-compatible client: JSON-schema output, Pydantic validation, disk cache, retries |
| `src/icd10_coder/embeddings.py` | bge-small embeddings (query instruction prefix, normalized vectors) |
| `src/icd10_coder/codes.py`, `index_terms.py` | Parse the CMS code file and Alphabetic Index XML |
| `src/icd10_coder/api.py`, `ui/app.py`, `mcp_server.py` | FastAPI, Streamlit, and MCP front ends |
| `src/icd10_coder/evalset.py`, `retrieval_eval.py` | Eval set loading/validation, recall@k / MRR |
| `scripts/` | Download, ingest, search from the CLI, run evals |
| `data/eval/notes.jsonl` | The labeled synthetic eval set ([how it was built](data/eval/README.md)) |
| `db/init.sql` | Schema: codes and aliases with `VECTOR(384)` columns, full-text and HNSW indexes |

**Stack:** Python 3.12 · PostgreSQL 17 + pgvector · sentence-transformers (BAAI/bge-small-en-v1.5, MedCPT) · OpenAI-compatible LLM API (Ollama / Gemini) · Pydantic · FastAPI · Streamlit · MCP Python SDK · pytest · Docker · GitHub Actions · uv

## Limitations and next steps

- **Small model, small eval set.** The numbers come from a 4B-parameter local model and 74 notes, so differences of 2-3 points are within noise. A larger model (e.g. via Groq's free tier) is the obvious next run.
- **Combination codes and lay terms are the weakest areas** (end-to-end recall 0.59 and 0.50): hypertension + CKD + heart failure should become one combination code (I13.0), and the model often picks a less specific code (E11.9 instead of E11.65).
- **Encounter-only notes** ("annual physical, no complaints", "medication refill") sometimes produce no codes: the model reads "no complaints" as nothing to code.
- **Optimistic abbreviation scores.** The abbreviation list and the eval set were written by the same author; a held-out set would measure this honestly.
- **Diagnosis codes only.** No procedure codes (ICD-10-PCS / CPT), no sequencing of principal vs secondary diagnoses.

## Data

ICD-10-CM FY2027 code descriptions and Alphabetic Index from [CMS](https://www.cms.gov/medicare/coding-billing/icd-10-codes) (public domain). Eval notes are synthetic.
