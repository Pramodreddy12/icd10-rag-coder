"""Load ICD-10-CM codes and Index aliases into Postgres, with embeddings.

Usage:  uv run python scripts/ingest.py
        (run scripts/download_icd10.py first; Postgres must be up: docker compose up -d)

Steps:
  1. Parse the CMS order file           -> ~75k billable codes
  2. Parse the Alphabetic Index         -> ~116k (alias, code) pairs
  3. Embed descriptions + alias texts   -> 384-dim vectors (cached on disk)
  4. Replace both tables with COPY      (bulk load, much faster than INSERTs)
  5. Build HNSW vector indexes          -> fast approximate nearest-neighbour search

Safe to re-run: it empties the tables and reloads from scratch.
"""

import time
from pathlib import Path

import numpy as np
import psycopg

from icd10_coder.codes import parse_order_file
from icd10_coder.config import settings
from icd10_coder.db import connect
from icd10_coder.embeddings import embed_documents
from icd10_coder.index_terms import parse_index

ROOT = Path(__file__).resolve().parent.parent
ORDER_FILE = ROOT / "data" / "raw" / "Code Descriptions" / "icd10cm_order_2027.txt"
INDEX_FILE = ROOT / "data" / "raw" / "Table and Index" / "icd10cm_index_2027.xml"
SCHEMA_FILE = ROOT / "db" / "init.sql"
CACHE_DIR = ROOT / "data" / "cache"


def load_or_embed(texts: list[str], name: str) -> np.ndarray:
    """Embedding ~70k texts takes ~6 minutes on CPU, so save the result to disk.

    The cache is reused only if it was made by the same model for exactly the same
    texts in the same order; anything else and we re-embed.
    """
    model_name = settings.embedding_model.replace("/", "_")
    cache_file = CACHE_DIR / f"{name}_{model_name}.npz"

    if cache_file.exists():
        cached = np.load(cache_file)
        if list(cached["texts"]) == texts:
            print(f"Using cached embeddings: {cache_file.name}")
            return cached["vectors"]

    vectors = embed_documents(texts)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    np.savez(cache_file, texts=np.array(texts), vectors=vectors)
    return vectors


def build_hnsw(conn: psycopg.Connection, table: str, index_name: str) -> None:
    # HNSW index for cosine distance (matches the <=> operator in search.py).
    # m / ef_construction are pgvector's defaults, written out so they're visible:
    # m = links per node in the graph, ef_construction = candidates considered
    # while building. Higher = better recall, slower build, more memory.
    conn.execute("SET maintenance_work_mem = '512MB'")  # build the graph in memory
    conn.execute(
        f"CREATE INDEX {index_name} ON {table}"
        " USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64)"
    )
    conn.execute(f"ANALYZE {table}")  # refresh planner statistics
    conn.commit()


def main() -> None:
    t0 = time.perf_counter()

    # 1-2. Parse
    codes = parse_order_file(ORDER_FILE)
    aliases = parse_index(INDEX_FILE, billable={c.code for c in codes})
    alias_texts = sorted({a.text for a in aliases})   # embed each distinct text once
    print(f"Parsed {len(codes):,} billable codes, {len(aliases):,} index aliases")

    # 3. Embed. Descriptions alone for codes; adding the category title is an
    #    experiment for later, the eval set will tell us whether it helps.
    code_vecs = load_or_embed([c.description for c in codes], "embeddings")
    alias_vecs = dict(zip(alias_texts, load_or_embed(alias_texts, "aliases")))
    print(f"Embeddings ready in {time.perf_counter() - t0:.0f}s")

    with connect() as conn:
        # Make sure the tables exist (same SQL the container runs on first start).
        conn.execute(SCHEMA_FILE.read_text(encoding="utf-8"))

        # Drop vector indexes before loading: updating an HNSW graph row by row
        # is slow; building it once over the full table is much faster.
        conn.execute("DROP INDEX IF EXISTS idx_icd10_embedding")
        conn.execute("DROP INDEX IF EXISTS idx_alias_embedding")
        conn.execute("TRUNCATE icd10_codes, icd10_aliases")

        # 4. Bulk load with COPY in binary format. Codes first: aliases reference them.
        with conn.cursor() as cur:
            with cur.copy(
                "COPY icd10_codes (code, description, chapter, category, category_title, embedding)"
                " FROM STDIN WITH (FORMAT BINARY)"
            ) as copy:
                copy.set_types(["text", "text", "text", "text", "text", "vector"])
                for c, vec in zip(codes, code_vecs):
                    copy.write_row((c.code, c.description, c.chapter, c.category, c.category_title, vec))

            with cur.copy(
                "COPY icd10_aliases (alias, code, embedding) FROM STDIN WITH (FORMAT BINARY)"
            ) as copy:
                copy.set_types(["text", "text", "vector"])
                for a in aliases:
                    copy.write_row((a.text, a.code, alias_vecs[a.text]))

        # Commit the load now, so if an index build below fails we keep the rows.
        conn.commit()
        print(f"Loaded rows in {time.perf_counter() - t0:.0f}s")

        # 5. Vector indexes
        build_hnsw(conn, "icd10_codes", "idx_icd10_embedding")
        build_hnsw(conn, "icd10_aliases", "idx_alias_embedding")

        n_codes = conn.execute("SELECT count(*) FROM icd10_codes").fetchone()[0]
        n_aliases = conn.execute("SELECT count(*) FROM icd10_aliases").fetchone()[0]

    print(
        f"Done: {n_codes:,} codes, {n_aliases:,} aliases, HNSW indexes built,"
        f" total {time.perf_counter() - t0:.0f}s"
    )


if __name__ == "__main__":
    main()
