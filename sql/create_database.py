"""
Create SQLite database and load cleaned retail data.
"""

import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "retail.db"
CSV_PATH = PROJECT_ROOT / "data" / "cleaned_retail.csv"

TABLE_NAME = "retail_transactions"

CREATE_SQL = f"""
DROP TABLE IF EXISTS {TABLE_NAME};
CREATE TABLE {TABLE_NAME} (
    invoice TEXT,
    stockcode TEXT,
    description TEXT,
    quantity INTEGER,
    price REAL,
    customer_id TEXT,
    country TEXT,
    invoicedate TEXT,
    revenue REAL,
    year INTEGER,
    month INTEGER
);
"""


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Cleaned data not found: {CSV_PATH}. Run data_cleaning.py first.")

    df = pd.read_csv(CSV_PATH)

    # Map CSV columns to table columns
    df = df.rename(columns={"unit_price": "price", "unitprice": "price"})

    table_columns = [
        "invoice", "stockcode", "description", "quantity", "price",
        "customer_id", "country", "invoicedate", "revenue", "year", "month"
    ]
    df = df.reindex(columns=table_columns)
    df["invoicedate"] = pd.to_datetime(df["invoicedate"], errors="coerce").astype(str)

    conn = sqlite3.connect(DB_PATH)
    conn.executescript(CREATE_SQL)
    df.to_sql(TABLE_NAME, conn, if_exists="append", index=False)
    row_count = len(df)
    conn.close()

    print(f"Rows inserted: {row_count:,}")
    print("Database created successfully.")


if __name__ == "__main__":
    main()
