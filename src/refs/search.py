#!/usr/bin/env python
"""Search the local reference full-text index."""

from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / "docs" / "refs" / "index.sqlite"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--db", type=Path, default=DB_PATH)
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--id", help="restrict to one metadata id")
    parser.add_argument("--content", action="store_true", help="print full page text")
    args = parser.parse_args()

    db_path = args.db.resolve()
    if not db_path.exists():
        raise SystemExit(f"index not found: {db_path}; run src/refs/build_index.py first")

    conn = sqlite3.connect(db_path)
    tokenizer = conn.execute("SELECT value FROM meta WHERE key='tokenizer'").fetchone()[0]
    id_clause = " AND doc_id = ?" if args.id else ""
    params: list[object] = [args.query]
    if args.id:
        params.append(args.id)

    try:
        if tokenizer == "trigram" and len(args.query.strip()) < 3:
            raise sqlite3.OperationalError("query shorter than trigram")
        rows = conn.execute(
            "SELECT doc_id, page, snippet(fts, 2, '[', ']', ' … ', 24) "
            f"FROM fts WHERE fts MATCH ?{id_clause} ORDER BY rank LIMIT ?",
            [*params, args.limit],
        ).fetchall()
    except sqlite3.OperationalError:
        like = f"%{args.query}%"
        rows = conn.execute(
            "SELECT doc_id, page, substr(content, 1, 240) "
            f"FROM pages WHERE content LIKE ?{id_clause} LIMIT ?",
            [like, *params[1:], args.limit],
        ).fetchall()

    if not rows:
        print("no results")
        return
    for doc_id, page, snippet in rows:
        print(f"{doc_id}\tpage {page}\t{snippet}".strip())
        if args.content:
            content = conn.execute(
                "SELECT content FROM pages WHERE doc_id=? AND page=?", (doc_id, page)
            ).fetchone()[0]
            print(content)
            print("-" * 60)
    conn.close()


if __name__ == "__main__":
    main()
