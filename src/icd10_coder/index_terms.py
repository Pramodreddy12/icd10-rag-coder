"""Turn the ICD-10-CM Alphabetic Index (XML) into (alias, code) pairs.

The Index is the book human coders actually use. They don't search code
descriptions; they look up a term and follow it to a code:

    Stone(s)                         <- main term
      kidney ........ N20.0          <- sub-term with a code
    Attack, attacks
      heart -- see Infarct, myocardium   <- cross-reference, no code
    Shingles -- see Herpes, zoster       <- cross-reference

So "kidney stones" and "heart attack", which appear in NO code description,
are right there in the Index. Each entry with a code becomes an alias
("Stone, kidney" -> N20.0). Each "see" reference is followed to its target, so
"Attack, heart" -> (Infarct > myocardium) -> I21.9.

Two wrinkles handled here:
1. Index codes are often incomplete: "M77.1-" means "pick a 6th character"
   (M77.10 / M77.11 / M77.12). We expand an incomplete code to its billable
   descendants if there are only a few (MAX_EXPANSION), else skip it — a
   category with 300 children is too vague to be a useful alias.
2. Titles list spelling variants with commas ("Infection, infected, infective")
   and "see" targets may use any of them, so we index every variant.
"""

import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

MAX_EXPANSION = 10   # max billable codes one index code may expand to
MAX_SEE_HOPS = 3     # "see" chains: A -> see B -> see C ...


@dataclass(frozen=True)
class Alias:
    text: str   # e.g. "Stone, kidney"
    code: str   # raw billable code, no dot, e.g. "N200"


def _plain_title(el: ET.Element) -> str:
    """Title text without the <nemod> (non-essential modifier) part."""
    return (el.find("title").text or "").strip()


def _variants(title: str) -> set[str]:
    """'Infection, infected, infective' -> {'infection, infected, infective', 'infection', 'infected', 'infective'}."""
    t = title.lower()
    return {t} | {p.strip() for p in t.split(",") if p.strip()}


class _Resolver:
    """Look up nodes by path, to follow 'see' references."""

    def __init__(self, root: ET.Element):
        self.mains: dict[str, ET.Element] = {}
        for mt in root.iter("mainTerm"):
            for v in _variants(_plain_title(mt)):
                self.mains.setdefault(v, mt)

    def find(self, target: str) -> ET.Element | None:
        """'Infarct, myocardium' -> the 'myocardium' term under main term 'Infarct, infarction'."""
        parts = [p.strip().lower() for p in target.split(",") if p.strip()]
        if not parts:
            return None
        node = self.mains.get(", ".join(parts).lower()) or self.mains.get(parts[0])
        if node is None:
            return None
        for part in parts[1:]:
            child = next(
                (t for t in node.findall("term") if part in _variants(_plain_title(t))), None
            )
            # A part that isn't a child is usually a spelling variant of the
            # current node ("Attack, attacks") — skip it and keep going.
            if child is not None:
                node = child
        return node


def _codes_of(node: ET.Element, resolver: _Resolver, hops: int = 0) -> list[str]:
    codes = [c.text.strip() for c in node.findall("code") if c.text]
    if codes or hops >= MAX_SEE_HOPS:
        return codes
    for see in node.findall("see"):
        target = resolver.find(see.text or "")
        if target is not None and target is not node:
            codes += _codes_of(target, resolver, hops + 1)
    return codes


def _to_billable(index_code: str, billable: set[str], by_prefix: dict[str, list[str]]) -> list[str]:
    raw = index_code.replace(".", "").rstrip("-").upper()
    if raw in billable:
        return [raw]
    children = by_prefix.get(raw, [])
    return children if 0 < len(children) <= MAX_EXPANSION else []


def parse_index(path: Path, billable: set[str]) -> list[Alias]:
    root = ET.parse(path).getroot()
    resolver = _Resolver(root)

    # prefix -> billable codes under it, for expanding "M77.1-".
    by_prefix: dict[str, list[str]] = {}
    for code in billable:
        for n in range(3, len(code)):
            by_prefix.setdefault(code[:n], []).append(code)

    aliases: set[Alias] = set()

    def walk(node: ET.Element, path: list[str]) -> None:
        path = path + [_plain_title(node)]
        text = ", ".join(p for p in path if p)
        for index_code in _codes_of(node, resolver):
            for code in _to_billable(index_code, billable, by_prefix):
                aliases.add(Alias(text, code))
        for child in node.findall("term"):
            walk(child, path)

    for main in root.iter("mainTerm"):
        walk(main, [])

    return sorted(aliases, key=lambda a: (a.text, a.code))
