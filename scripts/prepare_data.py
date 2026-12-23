"""Prepare the UCI Online Retail workbook for reproducible DuckDB analysis.

Download the original workbook from https://archive.ics.uci.edu/dataset/352/online+retail
and save it as data/raw/OnlineRetail.xlsx. Source data is intentionally not committed.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "OnlineRetail.xlsx"
OUTPUT = ROOT / "data" / "processed" / "online_retail.csv"

REQUIRED = ["InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate",
            "UnitPrice", "CustomerID", "Country"]


def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(
            f"Source workbook not found: {SOURCE}. Download it from the UCI dataset page."
        )

    frame = pd.read_excel(SOURCE, engine="openpyxl")
    missing = sorted(set(REQUIRED) - set(frame.columns))
    if missing:
        raise ValueError(f"Workbook is missing required columns: {missing}")

    frame = frame[REQUIRED].copy()
    frame["InvoiceNo"] = frame["InvoiceNo"].astype("string").str.strip()
    frame["StockCode"] = frame["StockCode"].astype("string").str.strip()
    frame["Description"] = frame["Description"].astype("string").str.strip()
    frame["Country"] = frame["Country"].astype("string").str.strip()
    frame["Quantity"] = pd.to_numeric(frame["Quantity"], errors="coerce").astype("Int64")
    frame["UnitPrice"] = pd.to_numeric(frame["UnitPrice"], errors="coerce")
    frame["CustomerID"] = pd.to_numeric(frame["CustomerID"], errors="coerce").astype("Int64")
    frame["InvoiceDate"] = pd.to_datetime(frame["InvoiceDate"], errors="coerce")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(OUTPUT, index=False, date_format="%Y-%m-%d %H:%M:%S")
    print(f"Prepared {len(frame):,} rows -> {OUTPUT}")
    print(f"Invalid dates: {frame['InvoiceDate'].isna().sum():,}")
    print(f"Missing customer IDs: {frame['CustomerID'].isna().sum():,}")
    print(f"Cancellation invoices: {frame['InvoiceNo'].str.startswith('C', na=False).sum():,}")


if __name__ == "__main__":
    main()
