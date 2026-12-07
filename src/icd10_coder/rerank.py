"""Stage 4: rerank retrieved candidates with a cross-encoder.

Bi-encoder vs cross-encoder (the core idea of this stage):

  Bi-encoder (our embedding model, Stage 1)
      query  -> vector ─┐
                        ├─ cosine similarity
      doc    -> vector ─┘
    Query and document are encoded SEPARATELY. Document vectors can be computed
    once, ahead of time, and searched with an index. Fast over 75k codes, but the
    model never sees the two texts together, so subtle distinctions blur
    ("otitis media" vs "otitis externa" end up as similar vectors).

  Cross-encoder (this module)
      [query + doc] -> transformer -> one relevance score
    Both texts go through the model TOGETHER, so attention can compare every
    query word with every document word. Much more accurate in principle, but
    nothing can be precomputed: every (query, candidate) pair is a full model
    run. Scoring all 75k codes per query would take minutes.

  So we combine them: cheap retrieval narrows 75k codes to N candidates, then
  the expensive cross-encoder reorders just those N. Cost grows linearly with N,
  which is the main latency/accuracy knob of this stage.

  The reranker can only reorder what retrieval found: recall@N of the retriever
  is the ceiling for the whole pipeline.

What we found (see README): off-the-shelf rerankers made results WORSE here,
because they only saw the official description. Our retrieval matched
"heart attack" through an Index alias; the reranker then compared "heart attack"
with "Acute myocardial infarction, unspecified" and didn't know they're the
same. Two options below address this:
  with_alias  show the reranker the best-matching Index alias next to the description
  blend       fuse the reranker's ranking with the retrieval ranking (RRF)
              instead of throwing the retrieval order away
"""

from functools import lru_cache

from sentence_transformers import CrossEncoder

from icd10_coder.db import connect
from icd10_coder.embeddings import embed_query
from icd10_coder.search import Retriever, SearchHit, rrf_merge

# Models compared in the eval (see README):
RERANKERS = {
    # general web-search reranker, tiny (22M params) and fast
    "minilm": "cross-encoder/ms-marco-MiniLM-L-6-v2",
    # general reranker from the same family as our embedding model (278M params)
    "bge": "BAAI/bge-reranker-base",
    # biomedical: trained by NCBI on PubMed search logs (110M params)
    "medcpt": "ncbi/MedCPT-Cross-Encoder",
}


@lru_cache(maxsize=None)  # load each model once per process
def get_cross_encoder(name: str) -> CrossEncoder:
    return CrossEncoder(RERANKERS[name], max_length=128)  # our texts are short


def best_aliases(query: str, codes: list[str]) -> dict[str, str]:
    """For each candidate code, its Index alias closest in meaning to the query.

    DISTINCT ON (code) keeps one row per code: the first in ORDER BY, i.e. the
    alias with the smallest cosine distance to the query.
    """
    raw = [c.replace(".", "") for c in codes]
    sql = """
        SELECT DISTINCT ON (code) code, alias
        FROM icd10_aliases
        WHERE code = ANY(%(codes)s)
        ORDER BY code, embedding <=> %(q)s
    """
    with connect() as conn:
        rows = conn.execute(sql, {"codes": raw, "q": embed_query(query)}).fetchall()
    dotted = {c.replace(".", ""): c for c in codes}
    return {dotted[code]: alias for code, alias in rows}


def rerank(
    query: str,
    hits: list[SearchHit],
    model: str,
    k: int,
    with_alias: bool = False,
    blend: bool = False,
) -> list[SearchHit]:
    if not hits:
        return []

    texts = [h.description for h in hits]
    if with_alias:
        aliases = best_aliases(query, [h.code for h in hits])
        texts = [
            f"{h.description} (also: {aliases[h.code]})" if h.code in aliases else h.description
            for h in hits
        ]

    scores = get_cross_encoder(model).predict(
        [(query, t) for t in texts], batch_size=64, show_progress_bar=False
    )
    ranked = sorted(zip(hits, scores), key=lambda pair: pair[1], reverse=True)
    reranked_hits = [SearchHit(h.code, h.description, float(s)) for h, s in ranked]

    if blend:
        # Retrieval order and reranker order each "vote" via RRF.
        return rrf_merge([hits, reranked_hits], k)
    return reranked_hits[:k]


def reranked(
    retriever: Retriever,
    model: str,
    candidates: int = 50,
    with_alias: bool = False,
    blend: bool = False,
) -> Retriever:
    """Wrap a retriever: fetch `candidates`, then let the cross-encoder reorder them."""

    def search(query: str, k: int = 10) -> list[SearchHit]:
        hits = retriever(query, candidates)
        return rerank(query, hits, model, k, with_alias=with_alias, blend=blend)

    return search
