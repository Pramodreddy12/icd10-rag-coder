-- Runs the first time the database container starts, and again at the start of
-- every ingest (scripts/ingest.py). Everything here is safe to re-run.

-- pgvector adds a VECTOR column type and similarity operators (<=> cosine distance, etc.)
CREATE EXTENSION IF NOT EXISTS vector;

-- One row per billable ICD-10-CM code.
CREATE TABLE IF NOT EXISTS icd10_codes (
    code         TEXT PRIMARY KEY,          -- e.g. 'E1165'
    description  TEXT NOT NULL,             -- e.g. 'Type 2 diabetes mellitus with hyperglycemia'
    chapter      TEXT,                      -- first letter, e.g. 'E' (endocrine)
    category     TEXT,                      -- first 3 characters, e.g. 'E11'
    category_title TEXT,                    -- e.g. 'Type 2 diabetes mellitus'
    embedding    VECTOR(384),               -- filled by the ingestion step (bge-small = 384 dims)
    -- Keyword search: Postgres builds this text-search vector automatically from the description.
    search_tsv   TSVECTOR GENERATED ALWAYS AS (to_tsvector('english', description)) STORED
);

-- Index for fast keyword (full-text) search.
CREATE INDEX IF NOT EXISTS idx_icd10_tsv ON icd10_codes USING GIN (search_tsv);

-- The vector (HNSW) index is created AFTER ingestion, because building it on a
-- full table is much faster than updating it row by row. See ingest step.

-- Alternative names for codes, from the ICD-10-CM Alphabetic Index
-- ("Stone, kidney" -> N20.0, "Attack, attacks, heart" -> I21.9).
-- One alias can map to several codes and one code has many aliases.
CREATE TABLE IF NOT EXISTS icd10_aliases (
    alias        TEXT NOT NULL,
    code         TEXT NOT NULL REFERENCES icd10_codes(code),
    embedding    VECTOR(384),
    search_tsv   TSVECTOR GENERATED ALWAYS AS (to_tsvector('english', alias)) STORED,
    PRIMARY KEY (alias, code)
);
CREATE INDEX IF NOT EXISTS idx_alias_tsv ON icd10_aliases USING GIN (search_tsv);
