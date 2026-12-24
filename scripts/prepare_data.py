"""Prepare the UCI Online Retail workbook for reproducible DuckDB analysis.

Download the original workbook from https://archive.ics.uci.edu/dataset/352/online+retail
and save it as data/raw/OnlineRetail.xlsx. Source data is intentionally not committed.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "OnlineRetail.xlsx"
OUTPUT = ROOT / "data" / "processed" / "online_retail.csv"

REQUIRED = [
    "InvoiceNo", "StockCode", "Description", "Quantity",
    "InvoiceDate", "UnitPrice", "CustomerID", "Country",
]


def prepare_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """Validate and normalize the expected source columns without mutating input."""
    missing = sorted(set(REQUIRED) - set(frame.columns))
    if missing:
        raise ValueError(f"Workbook is missing required columns: {missing}")

    prepared = frame[REQUIRED].copy()
    for column in ("InvoiceNo", "StockCode", "Description", "Country"):
        prepared[column] = prepared[column].astype("string").str.strip()

    prepared["Quantity"] = pd.to_numeric(
        prepared["Quantity"], errors="coerce"
    ).astype("Int64")
    prepared["UnitPrice"] = pd.to_numeric(prepared["UnitPrice"], errors="coerce")
    prepared["CustomerID"] = pd.to_numeric(
        prepared["CustomerID"], errors="coerce"
    ).astype("Int64")
    prepared["InvoiceDate"] = pd.to_datetime(
        prepared["InvoiceDate"], errors="coerce"
    )
    return prepared


def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(
            f"Source workbook not found: {SOURCE}. Download it from the UCI dataset page."
        )

    source_frame = pd.read_excel(SOURCE, engine="openpyxl")
    frame = prepare_frame(source_frame)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(OUTPUT, index=False, date_format="%Y-%m-%d %H:%M:%S")
    print(f"Prepared {len(frame):,} rows -> {OUTPUT}")
    print(f"Invalid dates: {frame['InvoiceDate'].isna().sum():,}")
    print(f"Missing customer IDs: {frame['CustomerID'].isna().sum():,}")
    print(f"Cancellation invoices: {frame['InvoiceNo'].str.startswith('C', na=False).sum():,}")


if __name__ == "__main__":
    main()
