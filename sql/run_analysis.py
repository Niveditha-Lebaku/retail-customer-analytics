"""
Execute SQL analysis queries and display results.
"""

import re
import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "retail.db"
SQL_PATH = Path(__file__).resolve().parent / "analysis_queries.sql"


def parse_queries(sql_content: str) -> list[tuple[str, str]]:
    """Extract query titles and SQL from the file."""
    blocks = re.split(r";\s*\n\s*\n", sql_content)
    result = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        title_match = re.search(r"--\s*(\d+)\.\s*(.+?)(?:\n|$)", block)
        sql = re.sub(r"^\s*--.*$", "", block, flags=re.MULTILINE)
        sql = sql.strip()
        if not sql:
            continue
        sql = sql.rstrip(";") + ";"
        title = f"{title_match.group(1)}. {title_match.group(2).strip()}" if title_match else "Query"
        result.append((title, sql))
    return result


def main() -> None:
    if not DB_PATH.exists():
        print(f"Error: Database not found at {DB_PATH}")
        return

    if not SQL_PATH.exists():
        print(f"Error: SQL file not found at {SQL_PATH}")
        return

    sql_content = SQL_PATH.read_text(encoding="utf-8")
    queries = parse_queries(sql_content)

    conn = sqlite3.connect(DB_PATH)

    for title, sql in queries:
        print(f"\n{'='*60}")
        print(f"  {title}")
        print("="*60)
        try:
            df = pd.read_sql_query(sql, conn)
            print(df.head(10).to_string(index=False))
            if len(df) > 10:
                print(f"\n... ({len(df) - 10} more rows)")
        except Exception as e:
            print(f"Error: {e}")
        print()

    conn.close()
    print("Analysis complete.")


if __name__ == "__main__":
    main()
