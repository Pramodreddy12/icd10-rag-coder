"""Parse the official CMS ICD-10-CM "order" file into Python objects.

The order file (icd10cm_order_2027.txt) is fixed-width text: every field sits at
a fixed character position, padded with spaces. One line looks like:

    00002 A000    1 Cholera due to Vibrio cholerae 01, biovar cholerae   Cholera due to ...
    ^^^^^ ^^^^^^^ ^ ^^^^^^^^^^^^^^^^ short (60 chars) ^^^^^^^^^^^^^^^^   ^^^ long ^^^
    order code    billable flag

Billable flag: 1 = a real, codable diagnosis; 0 = a header (category/subcategory)
that groups codes but can't be billed itself. We keep only billable codes for
search, but remember each 3-character category's title (e.g. E11 = "Type 2
diabetes mellitus") because it gives useful context for display.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Icd10Code:
    code: str            # raw code without the dot, e.g. "E1165"
    description: str     # long description, e.g. "Type 2 diabetes mellitus with hyperglycemia"
    chapter: str         # first letter, e.g. "E"
    category: str        # first 3 characters, e.g. "E11"
    category_title: str  # title of that 3-character header, e.g. "Type 2 diabetes mellitus"

    @property
    def dotted(self) -> str:
        """Human-readable form: a dot goes after the 3rd character (E1165 -> E11.65)."""
        return format_code(self.code)


def format_code(code: str) -> str:
    return code if len(code) <= 3 else f"{code[:3]}.{code[3:]}"


def parse_order_file(path: Path) -> list[Icd10Code]:
    category_titles: dict[str, str] = {}
    codes: list[Icd10Code] = []

    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue

            code = line[6:13].strip()
            billable = line[14] == "1"
            long_desc = line[77:].strip()

            # 3-character headers come before their children in the file,
            # so the title is always known by the time we reach a billable code.
            if len(code) == 3:
                category_titles[code] = long_desc

            if billable:
                codes.append(
                    Icd10Code(
                        code=code,
                        description=long_desc,
                        chapter=code[0],
                        category=code[:3],
                        category_title=category_titles.get(code[:3], ""),
                    )
                )

    return codes
