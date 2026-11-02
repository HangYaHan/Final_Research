#!/usr/bin/env python
"""Validate reference PDF/text coverage and page extraction quality."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / "docs" / "refs"
TEXT_DIR = REFS / "text"
PAGE_RE = re.compile(r"<!-- page: (\d+) -->")
EMPTY_MARK = "_[no extractable text on this page]_"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-chars", type=int, default=20)
    args = parser.parse_args()

    with (REFS / "metadata.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    expected: dict[str, dict[str, str]] = {}
    errors: list[str] = []
    warnings: list[str] = []

    for row in rows:
        doc_id = row["id"]
        if not row.get("pdf_path"):
            continue
        expected[doc_id] = row
        pdf_path = REFS / row["pdf_path"]
        if not pdf_path.exists():
            errors.append(f"{doc_id}: missing PDF {pdf_path}")
            continue
        text_path = TEXT_DIR / f"{doc_id}_{re.sub(r'[^0-9A-Za-z._-]+', '_', row['key']).strip('_')}.md"
        if not text_path.exists():
            errors.append(f"{doc_id}: missing text {text_path.name}")
            continue
        text = text_path.read_text(encoding="utf-8")
        pages = [int(x) for x in PAGE_RE.findall(text)]
        if not pages:
            errors.append(f"{doc_id}: no page markers")
            continue
        if len(pages) != len(set(pages)):
            warnings.append(f"{doc_id}: duplicate page markers")
        if pages != list(range(1, max(pages) + 1)):
            warnings.append(f"{doc_id}: page markers not 1..{max(pages)}")
        empty = text.count(EMPTY_MARK)
        if empty:
            warnings.append(f"{doc_id}: {empty} empty page(s)")
        chars = len(re.sub(r"<!-- page: \d+ -->", "", text))
        if chars < args.min_chars:
            warnings.append(f"{doc_id}: only {chars} chars")
        print(f"{doc_id}: pages={len(pages)} chars={chars} empty={empty}")

    text_ids = {match.group(1) for path in TEXT_DIR.glob("*.md") if (match := re.match(r"^(\d+)_", path.name))}
    orphan = sorted(text_ids - set(expected))
    if orphan:
        warnings.append(f"text files without PDF metadata: {', '.join(orphan)}")

    for warning in warnings:
        print(f"WARN {warning}")
    for error in errors:
        print(f"ERROR {error}")
    print(f"checked {len(expected)} documents; errors={len(errors)} warnings={len(warnings)}")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
