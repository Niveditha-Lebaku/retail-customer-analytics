"""
Data cleaning pipeline for Online Retail II dataset.
"""

import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
INPUT_FILE = DATA_DIR / "online_retail.xlsx"
OUTPUT_FILE = DATA_DIR / "cleaned_retail.csv"

SHEET_NAMES = ["Year 2009-2010", "Year 2010-2011"]

# Standardized name -> canonical name
COL_MAP = {
    "invoice": "invoice",
    "invoiceno": "invoice",
    "quantity": "quantity",
    "price": "unit_price",
    "unitprice": "unit_price",
    "unit_price": "unit_price",
    "invoicedate": "invoicedate",
    "invoice_date": "invoicedate",
    "customer_id": "customer_id",
    "customerid": "customer_id",
}


def standardize_name(name: str) -> str:
    """Strip spaces, replace spaces with underscores, lowercase."""
    return str(name).strip().replace(" ", "_").lower()


def load_and_standardize() -> pd.DataFrame:
    """Load data and standardize column names."""
    try:
        dfs = [pd.read_excel(INPUT_FILE, sheet_name=s) for s in SHEET_NAMES]
        df = pd.concat(dfs, ignore_index=True)
    except FileNotFoundError:
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}. Run download_data.py first.")

    # Standardize and map columns
    rename = {}
    for col in df.columns:
        std = standardize_name(col)
        if std in COL_MAP:
            rename[col] = COL_MAP[std]
        else:
            rename[col] = std

    return df.rename(columns=rename)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Apply cleaning transformations."""
    df = df.copy()

    # Remove cancelled invoices
    df = df[~df["invoice"].astype(str).str.strip().str.upper().str.startswith("C")]

    # Remove invalid quantity and price
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] > 0]

    # Drop missing customer_id
    df = df.dropna(subset=["customer_id"])

    # Convert date
    df["invoicedate"] = pd.to_datetime(df["invoicedate"], errors="coerce")
    df = df.dropna(subset=["invoicedate"])

    # Create derived columns
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["year"] = df["invoicedate"].dt.year
    df["month"] = df["invoicedate"].dt.month

    return df.reset_index(drop=True)


def main() -> None:
    df = load_and_standardize()
    print(f"Shape before cleaning: {df.shape}")

    df = clean_data(df)
    print(f"Shape after cleaning: {df.shape}")

    print(f"Total Revenue: {df['revenue'].sum():,.2f}")
    print(f"Unique Customers: {df['customer_id'].nunique():,}")
    print(f"Total Orders: {df['invoice'].nunique():,}")

    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
