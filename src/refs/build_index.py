#!/usr/bin/env python
"""Build a local SQLite FTS5 index over page-marked reference Markdown."""

from __future__ import annotations

import argparse
import csv
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / "docs" / "refs"
TEXT_DIR = REFS / "text"
DB_PATH = REFS / "index.sqlite"
PAGE_RE = re.compile(r"<!-- page: (\d+) -->")


def load_metadata() -> dict[str, dict[str, str]]:
    with (REFS / "metadata.csv").open(encoding="utf-8-sig", newline="") as handle:
        return {row["id"]: row for row in csv.DictReader(handle)}


def split_pages(text: str) -> list[tuple[int, str]]:
    matches = list(PAGE_RE.finditer(text))
    if not matches:
        return [(1, text.strip())]
    pages: list[tuple[int, str]] = []
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        pages.append((int(match.group(1)), text[start:end].strip()))
    return pages


def choose_tokenizer(conn: sqlite3.Connection) -> str:
    try:
        conn.execute("CREATE VIRTUAL TABLE temp.trigram_probe USING fts5(x, tokenize='trigram')")
        conn.execute("DROP TABLE temp.trigram_probe")
        return "trigram"
    except sqlite3.OperationalError:
        return "unicode61"


def build(db_path: Path) -> None:
    metadata = load_metadata()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    db_path.unlink(missing_ok=True)

    conn = sqlite3.connect(db_path)
    tokenizer = choose_tokenizer(conn)
    conn.executescript(
        """
        CREATE TABLE documents (
            id TEXT PRIMARY KEY,
            key TEXT,
            title TEXT,
            authors TEXT,
            year TEXT,
            venue TEXT,
            doi TEXT,
            pdf_path TEXT,
            text_path TEXT,
            pages INTEGER
        );
        CREATE TABLE pages (
            doc_id TEXT NOT NULL,
            page INTEGER NOT NULL,
            content TEXT NOT NULL,
            PRIMARY KEY (doc_id, page)
        );
        """
    )
    conn.execute(
        f"CREATE VIRTUAL TABLE fts USING fts5(doc_id UNINDEXED, page UNINDEXED, content, tokenize='{tokenizer}')"
    )

    count_docs = 0
    count_pages = 0
    for text_path in sorted(TEXT_DIR.glob("*.md")):
        match = re.match(r"^(\d+)_", text_path.name)
        if not match:
            continue
        doc_id = match.group(1)
        row = metadata.get(doc_id, {})
        text = text_path.read_text(encoding="utf-8")
        pages = split_pages(text)
        title = row.get("title") or text.splitlines()[0].lstrip("# ").strip()
        conn.execute(
            "INSERT OR REPLACE INTO documents VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                doc_id,
                row.get("key", ""),
                title,
                row.get("authors", ""),
                row.get("year", ""),
                row.get("venue", ""),
                row.get("doi", ""),
                row.get("pdf_path", ""),
                text_path.relative_to(REFS).as_posix(),
                len(pages),
            ),
        )
        for page, content in pages:
            conn.execute("INSERT OR REPLACE INTO pages VALUES (?,?,?)", (doc_id, page, content))
            conn.execute(
                "INSERT INTO fts (doc_id, page, content) VALUES (?,?,?)",
                (doc_id, page, content),
            )
            count_pages += 1
        count_docs += 1

    conn.execute("CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT)")
    conn.executemany(
        "INSERT INTO meta VALUES (?,?)",
        [("tokenizer", tokenizer), ("documents", str(count_docs)), ("pages", str(count_pages))],
    )
    conn.commit()
    conn.close()
    print(f"built {db_path.relative_to(ROOT)}: documents={count_docs} pages={count_pages} tokenizer={tokenizer}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", type=Path, default=DB_PATH)
    args = parser.parse_args()
    build(args.db.resolve())


if __name__ == "__main__":
    main()
