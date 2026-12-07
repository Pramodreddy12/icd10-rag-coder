"""Try a search from the command line.

Usage:  uv run python scripts/search.py "type 2 diabetes with high blood sugar"
"""

import sys

from icd10_coder.search import semantic_search


def main() -> None:
    query = " ".join(sys.argv[1:]) or "type 2 diabetes with high blood sugar"
    print(f"Query: {query}\n")
    for i, hit in enumerate(semantic_search(query, k=10), start=1):
        print(f"{i:2}. {hit.code:9} {hit.score:.3f}  {hit.description}")


if __name__ == "__main__":
    main()
