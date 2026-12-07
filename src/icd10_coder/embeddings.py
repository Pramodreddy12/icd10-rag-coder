"""Turn text into vectors (embeddings) with a local sentence-transformers model.

Model: BAAI/bge-small-en-v1.5 — small (33M params), fast on CPU, 384 dimensions.

Two things to know about BGE models:
1. Queries and documents are embedded slightly differently. For retrieval, BGE
   recommends prefixing the *query* (not the documents) with an instruction.
   This makes the query vector land closer to the passages that answer it.
2. We normalize every vector to length 1. Then cosine similarity equals the
   plain dot product, and pgvector's cosine distance (<=>) behaves as expected.
"""

from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer

from icd10_coder.config import settings

QUERY_INSTRUCTION = "Represent this sentence for searching relevant passages: "


@lru_cache(maxsize=1)  # load the model once per process, not on every call
def get_model() -> SentenceTransformer:
    return SentenceTransformer(settings.embedding_model)


def embed_documents(texts: list[str], batch_size: int = 256) -> np.ndarray:
    """Embed the things we search over (ICD-10 descriptions). Shape: (len(texts), 384)."""
    return get_model().encode(
        texts,
        batch_size=batch_size,
        normalize_embeddings=True,
        show_progress_bar=True,
        convert_to_numpy=True,
    )


def embed_query(text: str) -> np.ndarray:
    """Embed a search query (a phrase from a clinical note). Shape: (384,)."""
    return get_model().encode(
        QUERY_INSTRUCTION + text,
        normalize_embeddings=True,
        convert_to_numpy=True,
    )
