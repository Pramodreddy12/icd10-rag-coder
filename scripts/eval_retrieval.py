"""Score a retriever on the eval set and save a markdown report.

Usage:  uv run python scripts/eval_retrieval.py              # default: semantic
        uv run python scripts/eval_retrieval.py semantic

Writes reports/retrieval_<name>.md (committed, so results are tracked over time).
"""

import sys
from pathlib import Path

from icd10_coder.abbreviations import expand_abbreviations
from icd10_coder.evalset import load_eval_set, validate
from icd10_coder.rerank import RERANKERS, reranked
from icd10_coder.retrieval_eval import evaluate, to_markdown
from icd10_coder.search import (
    alias_keyword_search,
    alias_semantic_search,
    fused,
    hybrid_search,
    keyword_search,
    semantic_search,
)

RETRIEVERS = {
    "semantic": semantic_search,
    "keyword": keyword_search,
    "hybrid": hybrid_search,
    # + Alphabetic Index aliases
    "semantic+index": fused(semantic_search, alias_semantic_search),
    "hybrid+index": fused(semantic_search, keyword_search, alias_semantic_search, alias_keyword_search),
}
# Same retrievers, but the query goes through abbreviation expansion first.
for _name, _fn in list(RETRIEVERS.items()):
    RETRIEVERS[f"{_name}+abbr"] = lambda q, k, fn=_fn: fn(expand_abbreviations(q), k)

# Stage 4: best retriever so far, then a cross-encoder reorders its candidates.
#   best+rerank-M        rerank 50 candidates, description only
#   ...@20               rerank 20 candidates (faster, lower ceiling)
#   ...+alias@20         reranker also sees the best-matching Index alias
#   ...+alias+blend@20   and its order is fused with the retrieval order (RRF)
BEST = RETRIEVERS["hybrid+index+abbr"]
_VARIANTS = {
    "": dict(candidates=50),
    "@20": dict(candidates=20),
    "+alias@20": dict(candidates=20, with_alias=True),
    "+alias+blend@20": dict(candidates=20, with_alias=True, blend=True),
}
for _model in RERANKERS:
    for _suffix, _opts in _VARIANTS.items():
        RETRIEVERS[f"best+rerank-{_model}{_suffix}"] = lambda q, k, m=_model, o=_opts: reranked(
            BEST, m, **o
        )(expand_abbreviations(q), k)
REPORTS = Path(__file__).resolve().parent.parent / "reports"


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "semantic"
    if name not in RETRIEVERS:
        raise SystemExit(f"Unknown retriever {name!r}. Choose from: {', '.join(RETRIEVERS)}")

    notes = load_eval_set()
    problems = validate(notes)
    if problems:
        raise SystemExit("Eval set is invalid:\n" + "\n".join(problems))

    results = evaluate(RETRIEVERS[name], notes)
    report = to_markdown(name, results)

    REPORTS.mkdir(exist_ok=True)
    out = REPORTS / f"retrieval_{name}.md"
    out.write_text(report, encoding="utf-8", newline="\n")
    print(report)
    print(f"Saved {out.relative_to(REPORTS.parent)}")


if __name__ == "__main__":
    main()
