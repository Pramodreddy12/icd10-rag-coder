"""Stage 7: MCP server, so AI assistants (Claude Desktop, Claude Code, ...) can use the coder as a tool.

MCP (Model Context Protocol) is a standard way for an AI app to discover and
call tools. The app starts this file as a subprocess and talks to it over
stdin/stdout (the "stdio" transport). Each tool's name, docstring and type
hints become the tool description and JSON schema the assistant sees, so the
docstrings below are written for the model that will read them.

Run by hand (it waits silently for an MCP client on stdin):
    uv run python -m icd10_coder.mcp_server
Claude Desktop setup: see README ("Use from Claude Desktop").

Tools:
    code_clinical_note   the full pipeline: note -> validated codes + evidence
    search_icd10_codes   hybrid search over FY2027 codes and Index aliases
    lookup_icd10_code    is this code real and billable in FY2027?

Two stdio rules that matter:
- stdout belongs to the protocol. Anything printed there corrupts the
  conversation, so this module never prints; libraries log to stderr.
- A tool must not kill the server. The pipeline raises SystemExit for
  misconfiguration (handy on the command line); here it becomes a ToolError,
  which the assistant sees as an error message it can explain to the user.
"""

from collections.abc import Callable
from typing import TypeVar

import anyio
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field

from icd10_coder import db
from icd10_coder.abbreviations import expand_abbreviations
from icd10_coder.codes import format_code
from icd10_coder.pipeline import HYBRID_INDEX, code_note

T = TypeVar("T")

mcp = MCPServer(
    name="icd10-coder",
    instructions=(
        "ICD-10-CM (FY2027) diagnosis coding tools. Use code_clinical_note to suggest codes for a "
        "clinical note; every code it returns is a real FY2027 code with evidence quoted from the note. "
        "Before stating any ICD-10-CM code from memory, check it with lookup_icd10_code: codes change "
        "every year. Suggestions are for review by a certified coder, not final billing. "
        "Synthetic notes only."
    ),
)


async def _run_blocking(fn: Callable[..., T], *args) -> T:
    """Run blocking work (database, embeddings, LLM) in a worker thread.

    The MCP server is async; calling a 20-second pipeline directly would freeze
    its event loop, so it couldn't even answer pings. Also turns the pipeline's
    SystemExit into a ToolError the client can show.
    """
    try:
        return await anyio.to_thread.run_sync(lambda: fn(*args))
    except SystemExit as e:
        raise ToolError(str(e)) from None


# ------------------------------------------------------------------- models

class SuggestedCode(BaseModel):
    code: str
    description: str
    evidence: str = Field(description="Text quoted from the note that supports the code.")
    condition: str = Field(description="The condition in the note this code is for.")


class CodingResult(BaseModel):
    codes: list[SuggestedCode]
    abstained: list[str] = Field(description="Conditions found but not coded, with the reason.")
    conditions_found: list[str]


class CodeMatch(BaseModel):
    code: str
    description: str


class LookupResult(BaseModel):
    code: str
    valid: bool = Field(description="True if this is a billable FY2027 ICD-10-CM code.")
    description: str | None = None
    category: str | None = Field(None, description="Title of the 3-character category.")
    more_specific_codes: list[CodeMatch] = Field(
        default_factory=list,
        description="If the code is a header or incomplete, billable codes under it (up to 15).",
    )


# -------------------------------------------------------------------- tools

@mcp.tool()
async def code_clinical_note(note: str) -> CodingResult:
    """Suggest ICD-10-CM diagnosis codes for a clinical note.

    Finds the codable conditions in the note, searches the FY2027 code set for
    each, and has an LLM pick codes only from those search results, quoting the
    note as evidence. Codes not found by the search, or evidence not in the note,
    are rejected. Conditions with no confident code are listed in `abstained`.
    Takes 10-30 seconds. Use synthetic or de-identified notes only.
    """
    if not note.strip():
        raise ToolError("The note is empty.")
    result = await _run_blocking(code_note, note)
    return CodingResult(
        codes=[SuggestedCode(code=c.code, description=c.description, evidence=c.evidence,
                             condition=c.concept) for c in result.codes],
        abstained=[f"{quote}: {reason}" for quote, reason in result.abstentions],
        conditions_found=[c.quote for c in result.concepts],
    )


@mcp.tool()
async def search_icd10_codes(query: str, limit: int = 10) -> list[CodeMatch]:
    """Search FY2027 ICD-10-CM codes by condition, in formal or everyday words.

    Examples: "type 2 diabetes with high blood sugar", "kidney stones", "CHF".
    Combines meaning-based and keyword search over code descriptions and the
    official Alphabetic Index, and expands common abbreviations. Returns the best
    matches first. Use it to explore options; use code_clinical_note for a full note.
    """
    if not query.strip():
        raise ToolError("The query is empty.")
    limit = max(1, min(limit, 50))
    hits = await _run_blocking(HYBRID_INDEX, expand_abbreviations(query), limit)
    return [CodeMatch(code=h.code, description=h.description) for h in hits]


def _lookup(code: str) -> LookupResult:
    raw = code.strip().upper().replace(".", "")
    with db.connect() as conn:
        row = conn.execute(
            "SELECT description, category_title FROM icd10_codes WHERE code = %s", (raw,)
        ).fetchone()
        if row:
            return LookupResult(code=format_code(raw), valid=True, description=row[0], category=row[1])
        # Not billable: maybe a header like E11 or E11.6. Show the billable codes under it.
        children = conn.execute(
            "SELECT code, description FROM icd10_codes WHERE code LIKE %s ORDER BY code LIMIT 15",
            (raw + "%",),
        ).fetchall() if len(raw) >= 3 else []
    return LookupResult(
        code=format_code(raw),
        valid=False,
        more_specific_codes=[CodeMatch(code=format_code(c), description=d) for c, d in children],
    )


@mcp.tool()
async def lookup_icd10_code(code: str) -> LookupResult:
    """Check whether an ICD-10-CM code exists and is billable in FY2027, and get its description.

    Accepts "E11.65" or "E1165". If the code is a category header or incomplete
    (e.g. "E11" or "S93.40"), valid is false and the billable codes under it are
    listed. Use this before stating any code from memory.
    """
    if not code.strip():
        raise ToolError("The code is empty.")
    return await _run_blocking(_lookup, code)


if __name__ == "__main__":
    mcp.run()  # stdio transport
