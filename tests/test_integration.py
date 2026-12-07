"""Integration tests: real Postgres (ingested), real embedding model, no LLM.

Skipped automatically when the database isn't reachable (e.g. in CI, which has
no ingested data). Run locally after `docker compose up -d` and the ingest.
"""

import os
import sys
from pathlib import Path

import anyio
import pytest

from icd10_coder import db

pytestmark = pytest.mark.integration
PROJECT = Path(__file__).resolve().parents[1]


def _db_ready() -> bool:
    try:
        with db.connect() as conn:
            return conn.execute("SELECT count(*) FROM icd10_codes").fetchone()[0] > 70_000
    except (SystemExit, Exception):
        return False


if not _db_ready():
    pytest.skip("ingested Postgres not reachable", allow_module_level=True)


def test_eval_set_is_valid():
    # Gold codes must be real billable codes; mentions must be quoted from the notes.
    from icd10_coder.evalset import load_eval_set, validate
    assert validate(load_eval_set()) == []


@pytest.mark.parametrize("query, expected", [
    ("kidney stones", "N20.0"),                          # lay term, via Index aliases
    ("HTN", "I10"),                                      # abbreviation expansion
    ("type 2 diabetes with hyperglycemia", "E11.65"),    # formal wording
])
def test_search_finds_expected_code(query, expected):
    from icd10_coder.abbreviations import expand_abbreviations
    from icd10_coder.pipeline import HYBRID_INDEX
    codes = [h.code for h in HYBRID_INDEX(expand_abbreviations(query), 5)]
    assert expected in codes


def test_mcp_server_over_stdio():
    """Start the MCP server as a subprocess and call a tool through the real protocol."""
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    async def main():
        params = StdioServerParameters(
            command=sys.executable, args=["-m", "icd10_coder.mcp_server"],
            cwd=str(PROJECT), env=dict(os.environ),
        )
        async with stdio_client(params, errlog=open(os.devnull, "w")) as (r, w):
            async with ClientSession(r, w) as s:
                await s.initialize()
                names = {t.name for t in (await s.list_tools()).tools}
                assert names == {"code_clinical_note", "search_icd10_codes", "lookup_icd10_code"}

                ok = (await s.call_tool("lookup_icd10_code", {"code": "E11.65"})).structured_content
                assert ok["valid"] and ok["description"] == "Type 2 diabetes mellitus with hyperglycemia"

                # M72.2 is a header in FY2027, not a billable code: the tool says so and lists children.
                old = (await s.call_tool("lookup_icd10_code", {"code": "M72.2"})).structured_content
                assert not old["valid"]
                assert "M72.21" in {c["code"] for c in old["more_specific_codes"]}

                empty = await s.call_tool("lookup_icd10_code", {"code": " "})
                assert empty.is_error

    anyio.run(main)
