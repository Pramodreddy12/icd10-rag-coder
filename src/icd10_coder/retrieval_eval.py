"""Measure how well a retriever finds the gold codes for each diagnosis mention.

A "retriever" is any function (query, k) -> list[SearchHit]. Stage 1 has one
(semantic_search); Stages 3 and 4 add keyword, hybrid and reranked ones, and
this same code scores all of them so the numbers are directly comparable.

Metrics, computed per diagnosis mention and then averaged:

  recall@k  Of the gold codes, what fraction appear in the top k results?
            A mention with gold [I12.9, N18.4] and only I12.9 in the top 5
            scores 0.5 at k=5. This is THE metric for retrieval in RAG: if the
            right code isn't retrieved, the LLM step can never pick it.

  MRR       Mean Reciprocal Rank: 1 / (rank of the first gold code).
            Rank 1 -> 1.0, rank 2 -> 0.5, rank 10 -> 0.1, not found -> 0.
            Recall@k only asks "is it in there?"; MRR also rewards putting it
            near the top, which matters because the LLM sees a short list.

Why not precision? Each mention has 1-2 correct codes but we return 5-20
results, so precision@k is capped very low by design (1 gold code out of
k=10 results = 0.1 at best). Precision matters for the FINAL output (Stage 5:
did the LLM suggest wrong codes?), not for candidate retrieval.
"""

import statistics
import time
from collections import defaultdict
from dataclasses import dataclass
from typing import Callable

from icd10_coder.evalset import EvalNote
from icd10_coder.search import SearchHit

Retriever = Callable[[str, int], list[SearchHit]]
KS = (1, 5, 10, 20, 50)


@dataclass
class MentionResult:
    note_id: str
    mention: str
    tag: str
    gold: list[str]
    retrieved: list[str]          # codes in ranked order
    latency_ms: float             # wall-clock time for this one query

    def recall_at(self, k: int) -> float:
        top = set(self.retrieved[:k])
        return sum(code in top for code in self.gold) / len(self.gold)

    @property
    def reciprocal_rank(self) -> float:
        for rank, code in enumerate(self.retrieved, start=1):
            if code in self.gold:
                return 1 / rank
        return 0.0


def evaluate(retriever: Retriever, notes: list[EvalNote]) -> list[MentionResult]:
    # Warm-up: the first call loads models from disk. That's a one-time cost,
    # not per-query latency, so keep it out of the timings.
    retriever("warm up", max(KS))

    results = []
    for note in notes:
        for dx in note.diagnoses:
            start = time.perf_counter()
            hits = retriever(dx.mention, max(KS))
            elapsed_ms = (time.perf_counter() - start) * 1000
            results.append(
                MentionResult(
                    note.id, dx.mention, dx.tag, dx.codes, [h.code for h in hits], elapsed_ms
                )
            )
    return results


def latency_summary(results: list[MentionResult]) -> str:
    """Mean and p95: the mean hides slow outliers; p95 is what 1 in 20 users waits."""
    ms = sorted(r.latency_ms for r in results)
    p95 = ms[min(len(ms) - 1, int(0.95 * len(ms)))]
    return f"Latency per query: mean {statistics.mean(ms):.0f} ms, p95 {p95:.0f} ms (CPU)"


def summarize(results: list[MentionResult]) -> dict[str, dict[str, float]]:
    """Average metrics overall and per tag: {"all": {...}, "lay": {...}, ...}."""
    groups: dict[str, list[MentionResult]] = defaultdict(list)
    for r in results:
        groups["all"].append(r)
        groups[r.tag].append(r)

    summary = {}
    for name, rs in groups.items():
        row = {"n": len(rs)}
        for k in KS:
            row[f"recall@{k}"] = sum(r.recall_at(k) for r in rs) / len(rs)
        row["MRR"] = sum(r.reciprocal_rank for r in rs) / len(rs)
        summary[name] = row
    return summary


def to_markdown(name: str, results: list[MentionResult]) -> str:
    summary = summarize(results)
    order = ["all", "exact", "abbrev", "lay", "specific", "combo"]
    cols = ["n"] + [f"recall@{k}" for k in KS] + ["MRR"]

    lines = [f"# Retrieval eval: `{name}`", ""]
    lines.append("| tag | " + " | ".join(cols) + " |")
    lines.append("|---" * (len(cols) + 1) + "|")
    for tag in order:
        if tag in summary:
            row = summary[tag]
            cells = [str(row["n"])] + [f"{row[c]:.2f}" for c in cols[1:]]
            label = f"**{tag}**" if tag == "all" else tag
            lines.append(f"| {label} | " + " | ".join(cells) + " |")

    lines += ["", latency_summary(results)]

    misses = [r for r in results if r.recall_at(5) < 1]
    lines += ["", f"## Misses at k=5 ({len(misses)} of {len(results)})", ""]
    lines.append("| note | tag | mention | gold | top 3 retrieved |")
    lines.append("|---|---|---|---|---|")
    for r in misses:
        lines.append(
            f"| {r.note_id} | {r.tag} | {r.mention} | {', '.join(r.gold)} | {', '.join(r.retrieved[:3])} |"
        )
    return "\n".join(lines) + "\n"
