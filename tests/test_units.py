"""Small pure functions: code formatting, CMS file parsing, abbreviations, RRF, redaction."""

from icd10_coder.abbreviations import expand_abbreviations
from icd10_coder.codes import format_code, parse_order_file
from icd10_coder.db import _redacted
from icd10_coder.search import SearchHit, rrf_merge


def test_format_code():
    assert format_code("E1165") == "E11.65"
    assert format_code("S93402A") == "S93.402A"
    assert format_code("J13") == "J13"  # 3-character codes have no dot


def _order_line(order: str, code: str, billable: str, short: str, long: str) -> str:
    # Same fixed-width layout as the CMS file: order(5) code(7) billable(1) short(60) long.
    return f"{order:<5} {code:<7} {billable} {short:<60} {long}\n"


def test_parse_order_file(tmp_path):
    f = tmp_path / "order.txt"
    f.write_text(
        _order_line("00001", "E11", "0", "Type 2 diabetes mellitus", "Type 2 diabetes mellitus")
        + _order_line("00002", "E116", "0", "T2DM w oth complications", "Type 2 diabetes mellitus with other specified complications")
        + _order_line("00003", "E1165", "1", "T2DM w hyperglycemia", "Type 2 diabetes mellitus with hyperglycemia"),
        encoding="utf-8",
    )
    codes = parse_order_file(f)
    assert len(codes) == 1  # headers (billable flag 0) are not kept
    c = codes[0]
    assert (c.code, c.dotted, c.category, c.chapter) == ("E1165", "E11.65", "E11", "E")
    assert c.description == "Type 2 diabetes mellitus with hyperglycemia"
    assert c.category_title == "Type 2 diabetes mellitus"


def test_abbreviations_expand_whole_words_only():
    assert expand_abbreviations("HTN and CHF") == "hypertension and congestive heart failure"
    assert expand_abbreviations("RADIATION") == "RADIATION"   # "RA" inside a word: untouched
    assert expand_abbreviations("htn") == "htn"               # case-sensitive by design


def test_rrf_rewards_agreement():
    a = [SearchHit("A00", "", 0.9), SearchHit("B00", "", 0.8)]
    b = [SearchHit("B00", "", 5.0), SearchHit("C00", "", 4.0)]
    merged = rrf_merge([a, b], k=3)
    assert merged[0].code == "B00"          # in both lists, so it wins
    assert {h.code for h in merged} == {"A00", "B00", "C00"}
    assert len(rrf_merge([a, b], k=1)) == 1


def test_redacted_hides_password():
    assert _redacted("postgresql://icd10:s3cret@db:5432/icd10") == "postgresql://icd10:***@db:5432/icd10"
    assert _redacted("postgresql://localhost/icd10") == "postgresql://localhost/icd10"
