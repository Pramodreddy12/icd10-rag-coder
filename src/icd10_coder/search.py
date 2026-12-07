"""Retrieval over the ICD-10 table.

Three retrievers, all with the same signature (query, k) -> list[SearchHit], so
the eval harness can score them side by side:

  semantic_search  meaning-based: embed the query, find the nearest code vectors
  keyword_search   word-based: Postgres full-text search over the descriptions
  hybrid_search    both, merged with Reciprocal Rank Fusion (RRF)

Plus the same two searches over Index aliases (icd10_aliases), which know
everyday wording like "Stone, kidney" -> N20.0:

  alias_semantic_search, alias_keyword_search
  fused(...)       builds an RRF retriever out of any of the above
"""

import re
from dataclasses import dataclass
from typing import Callable

from icd10_coder.codes import format_code
from icd10_coder.db import connect
from icd10_coder.embeddings import embed_query


@dataclass
class SearchHit:
    code: str          # dotted, e.g. "E11.65"
    description: str
    score: float       # meaning depends on the retriever; only compare within one


def semantic_search(query: str, k: int = 10) -> list[SearchHit]:
    query_vec = embed_query(query)

    # <=> is pgvector's cosine DISTANCE (0 = identical). similarity = 1 - distance.
    # ORDER BY embedding <=> ... LIMIT k is the pattern the HNSW index accelerates:
    # it finds approximate nearest neighbours without scanning all ~75k rows.
    sql = """
        SELECT code, description, 1 - (embedding <=> %(q)s) AS score
        FROM icd10_codes
        ORDER BY embedding <=> %(q)s
        LIMIT %(k)s
    """
    with connect() as conn:
        rows = conn.execute(sql, {"q": query_vec, "k": k}).fetchall()

    return [SearchHit(format_code(code), desc, float(score)) for code, desc, score in rows]


def _or_tsquery(text: str) -> str:
    """'right tennis elbow' -> 'right | tennis | elbow'.

    Postgres's plainto_tsquery() ANDs every word, so a long clinical phrase would
    match nothing (no description contains ALL the words). OR-ing them matches
    anything sharing a word, and the ranking puts the best overlaps first.
    to_tsquery() then stems each word ('fractures' -> 'fractur') and drops
    stopwords ('the', 'of'), exactly as was done to the descriptions.
    """
    words = re.findall(r"[a-z0-9]+", text.lower())
    return " | ".join(words)


def keyword_search(query: str, k: int = 10) -> list[SearchHit]:
    tsq = _or_tsquery(query)
    if not tsq:
        return []

    # ts_rank_cd = "cover density" ranking: rewards documents where the matched
    # words are many and close together. Normalization flag 1 divides by
    # 1 + log(document length), so a short exact description ("Alcohol
    # dependence, uncomplicated") beats a long one that merely contains the same
    # words — the same idea as BM25's length normalization.
    # The @@ filter uses the GIN index on search_tsv, so only matching rows are ranked.
    sql = """
        SELECT code, description, ts_rank_cd(search_tsv, q, 1) AS score
        FROM icd10_codes, to_tsquery('english', %(q)s) AS q
        WHERE search_tsv @@ q
        ORDER BY score DESC, length(description), code
        LIMIT %(k)s
    """
    with connect() as conn:
        rows = conn.execute(sql, {"q": tsq, "k": k}).fetchall()

    return [SearchHit(format_code(code), desc, float(score)) for code, desc, score in rows]


def rrf_merge(result_lists: list[list[SearchHit]], k: int, rrf_k: int = 60) -> list[SearchHit]:
    """Reciprocal Rank Fusion: merge ranked lists using ranks only, not scores.

    Each list gives a code 1 / (rrf_k + rank) points; points add up across lists.
    Why ranks? Cosine similarity (0..1) and ts_rank (unbounded) aren't on the same
    scale, so adding raw scores would be meaningless. Ranks are comparable.
    rrf_k = 60 is the constant from the original RRF paper (Cormack et al., 2009):
    it dampens the gap between rank 1 and rank 2 so one list can't dominate.
    A code found by BOTH retrievers gets points twice, so agreement wins.
    """
    scores: dict[str, float] = {}
    hits: dict[str, SearchHit] = {}
    for results in result_lists:
        for rank, hit in enumerate(results, start=1):
            scores[hit.code] = scores.get(hit.code, 0.0) + 1 / (rrf_k + rank)
            hits.setdefault(hit.code, hit)

    ranked = sorted(scores, key=scores.get, reverse=True)[:k]
    return [SearchHit(code, hits[code].description, scores[code]) for code in ranked]


def hybrid_search(query: str, k: int = 10, candidates: int = 50) -> list[SearchHit]:
    """Run both retrievers, take `candidates` from each, fuse with RRF."""
    return rrf_merge(
        [semantic_search(query, candidates), keyword_search(query, candidates)], k
    )


# --- Index aliases -----------------------------------------------------------
# One alias can map to several codes ("Elbow, tennis" -> M77.10/.11/.12), so we
# fetch more alias rows than k and keep each code's best-ranked appearance.
# Those codes tie on score, so every ORDER BY ends with the code itself as a
# tie-break: without it Postgres may return ties in any order and the same query
# can rank differently between runs. (Side effect: for injury codes the
# 7th character A = initial encounter sorts before D/S.)


def _dedupe(rows, k: int) -> list[SearchHit]:
    seen: dict[str, SearchHit] = {}
    for code, desc, score in rows:
        if code not in seen:
            seen[code] = SearchHit(format_code(code), desc, float(score))
        if len(seen) == k:
            break
    return list(seen.values())


def alias_semantic_search(query: str, k: int = 10) -> list[SearchHit]:
    query_vec = embed_query(query)
    # Inner query: nearest aliases (uses the HNSW index on icd10_aliases).
    # Outer query: attach each code's official description for display.
    sql = """
        SELECT a.code, c.description, a.score
        FROM (
            SELECT code, 1 - (embedding <=> %(q)s) AS score
            FROM icd10_aliases
            ORDER BY embedding <=> %(q)s
            LIMIT %(n)s
        ) a JOIN icd10_codes c USING (code)
        ORDER BY a.score DESC, a.code
    """
    with connect() as conn:
        rows = conn.execute(sql, {"q": query_vec, "n": k * 5}).fetchall()
    return _dedupe(rows, k)


def alias_keyword_search(query: str, k: int = 10) -> list[SearchHit]:
    tsq = _or_tsquery(query)
    if not tsq:
        return []
    sql = """
        SELECT a.code, c.description, ts_rank_cd(a.search_tsv, q, 1) AS score
        FROM icd10_aliases a
        JOIN icd10_codes c USING (code),
        to_tsquery('english', %(q)s) AS q
        WHERE a.search_tsv @@ q
        ORDER BY score DESC, length(a.alias), a.code
        LIMIT %(n)s
    """
    with connect() as conn:
        rows = conn.execute(sql, {"q": tsq, "n": k * 5}).fetchall()
    return _dedupe(rows, k)


Retriever = Callable[[str, int], list[SearchHit]]


def fused(*retrievers: Retriever, candidates: int = 50) -> Retriever:
    """Combine retrievers with RRF: fused(semantic_search, alias_semantic_search)."""

    def search(query: str, k: int = 10) -> list[SearchHit]:
        return rrf_merge([r(query, candidates) for r in retrievers], k)

    return search
