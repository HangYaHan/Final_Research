#!/usr/bin/env python
"""Convert reference PDFs and device manuals to page-marked Markdown.

Uses MarkItDown page by page so that every output block can be traced to a PDF
page. Text PDFs only; no OCR, no image extraction, no hashes.

Usage:
    python src/refs/extract.py                 # all metadata PDFs
    python src/refs/extract.py --id 01 --force
    python src/refs/extract.py --pdf path.pdf --out path.md --title "Title"
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import tempfile
from pathlib import Path

from markitdown import MarkItDown
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / "docs" / "refs"
TEXT_DIR = REFS / "text"


def safe_name(text: str) -> str:
    text = re.sub(r"[^0-9A-Za-z._-]+", "_", text.strip())
    return text.strip("_") or "document"


def convert_pages(pdf_path: Path) -> list[tuple[int, str]]:
    reader = PdfReader(str(pdf_path))
    md = MarkItDown()
    pages: list[tuple[int, str]] = []

    for number, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        tmp_name = None
        text = ""
        try:
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
                tmp_name = tmp.name
                writer.write(tmp)
            text = (md.convert(tmp_name).text_content or "").strip()
        except Exception as exc:  # noqa: BLE001
            print(f"  page {number}: MarkItDown failed ({exc}); using pypdf text", file=sys.stderr)
        finally:
            if tmp_name:
                Path(tmp_name).unlink(missing_ok=True)
        if not text:
            text = (page.extract_text() or "").strip()
        pages.append((number, text))
    return pages


def render_page_markdown(pdf_path: Path, title: str, pages: list[tuple[int, str]], extra: list[str] | None = None) -> str:
    lines = [f"# {title}", "", f"- PDF: `{pdf_path.relative_to(ROOT).as_posix()}`"]
    if extra:
        lines.extend(extra)
    lines.append("")
    for number, text in pages:
        lines.append(f"<!-- page: {number} -->")
        lines.append("")
        lines.append(text if text else "_[no extractable text on this page]_")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def extract_one(pdf_path: Path, out_path: Path, title: str, extra: list[str] | None = None) -> bool:
    pages = convert_pages(pdf_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_page_markdown(pdf_path, title, pages, extra), encoding="utf-8")
    chars = sum(len(text) for _, text in pages)
    print(f"wrote {out_path.relative_to(ROOT)}  pages={len(pages)} chars={chars}")
    return True


def extract_metadata(force: bool, only_id: str | None) -> None:
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    with (REFS / "metadata.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    selected = [row for row in rows if row.get("pdf_path") and (not only_id or row["id"] == only_id)]
    if not selected:
        raise SystemExit("no metadata rows with pdf_path matched")

    for row in selected:
        pdf_path = REFS / row["pdf_path"]
        if not pdf_path.exists():
            print(f"skip {row['id']}: missing {pdf_path}", file=sys.stderr)
            continue
        out_path = TEXT_DIR / f"{row['id']}_{safe_name(row['key'])}.md"
        if out_path.exists() and not force:
            print(f"skip {row['id']}: {out_path.relative_to(ROOT)} exists")
            continue
        extra = [
            f"- Authors: {row.get('authors', '')}",
            f"- Year: {row.get('year', '')}",
            f"- Venue: {row.get('venue', '')}",
            f"- DOI: {row.get('doi', '')}",
        ]
        extract_one(pdf_path, out_path, f"{row['id']} {row.get('title', '')}", extra)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", help="only this metadata id")
    parser.add_argument("--force", action="store_true", help="overwrite existing Markdown")
    parser.add_argument("--pdf", type=Path, help="single PDF to convert")
    parser.add_argument("--out", type=Path, help="output Markdown path for --pdf")
    parser.add_argument("--title", default="Document", help="title for --pdf")
    args = parser.parse_args()

    if bool(args.pdf) != bool(args.out):
        parser.error("--pdf and --out must be used together")
    if args.pdf:
        pdf_path = args.pdf.resolve()
        out_path = args.out.resolve()
        if out_path.exists() and not args.force:
            raise SystemExit(f"{out_path} exists; use --force")
        extract_one(pdf_path, out_path, args.title)
    else:
        extract_metadata(args.force, args.id)


if __name__ == "__main__":
    main()
