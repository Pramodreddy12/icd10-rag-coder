"""Download the official ICD-10-CM files from CMS (public domain) into data/raw/.

Usage:  uv run python scripts/download_icd10.py

Two zips:
  code-descriptions  flat list of every code + description (what we embed)
  tables-index       tabular list + Alphabetic Index as XML. The Index is what
                     human coders look terms up in: it maps everyday and
                     clinical wording ("Attack, heart", "Shingles") to codes.
"""

import urllib.request
import zipfile
from pathlib import Path

YEAR = 2027  # ICD-10-CM fiscal year (FY2027 codes took effect Oct 1, 2026)
DOWNLOADS = {
    f"icd10cm-{YEAR}.zip": f"https://www.cms.gov/files/zip/{YEAR}-code-descriptions-tabular-order.zip",
    f"icd10cm-tables-index-{YEAR}.zip": f"https://www.cms.gov/files/zip/{YEAR}-code-tables-tabular-index.zip",
}
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def download_and_extract(filename: str, url: str) -> None:
    zip_path = RAW_DIR / filename
    if not zip_path.exists():
        print(f"Downloading {url}")
        urllib.request.urlretrieve(url, zip_path)

    with zipfile.ZipFile(zip_path) as zf:
        for name in zf.namelist():
            # Guard against "zip slip": never extract outside RAW_DIR.
            target = (RAW_DIR / name).resolve()
            if not str(target).startswith(str(RAW_DIR.resolve())):
                raise ValueError(f"Unsafe path in zip: {name}")
        zf.extractall(RAW_DIR)


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for filename, url in DOWNLOADS.items():
        download_and_extract(filename, url)

    print("Extracted files:")
    for p in sorted(RAW_DIR.rglob("*")):
        if p.is_file():
            print(f"  {p.relative_to(RAW_DIR)}  ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
