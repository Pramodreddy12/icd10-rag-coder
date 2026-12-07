"""Database connection helper.

register_vector() teaches psycopg how to send numpy arrays to Postgres as the
pgvector VECTOR type (and read them back), so we can pass embeddings directly
as query parameters.
"""

import re

import psycopg
from pgvector.psycopg import register_vector

from icd10_coder.config import settings


def _redacted(url: str) -> str:
    """postgresql://user:secret@host/db -> postgresql://user:***@host/db (safe to show in errors)."""
    return re.sub(r"(://[^:/@]+):[^@]*@", r"\1:***@", url)


def connect() -> psycopg.Connection:
    try:
        # Fail fast instead of hanging when the database isn't running.
        conn = psycopg.connect(settings.database_url, connect_timeout=5)
    except psycopg.OperationalError as e:
        raise SystemExit(
            # Redact the password: this message can reach API clients (see api.py).
            f"Can't reach Postgres at {_redacted(settings.database_url)}.\n"
            "Is Docker running? Start it, then: docker compose up -d\n"
            # psycopg's full message lists every host it tried; the first line is enough.
            f"Details: {_redacted(str(e).splitlines()[0]) if str(e) else e}"
        ) from None
    register_vector(conn)
    # An HNSW search explores ef_search candidates and returns at most that many
    # rows: with the default (40), "LIMIT 50" silently returns 40. Raising it also
    # improves recall (the search looks at more of the graph) at a small speed cost.
    conn.execute("SET hnsw.ef_search = 200")
    return conn
