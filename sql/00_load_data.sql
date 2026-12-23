-- Run from the repository root after scripts/prepare_data.py.
-- DuckDB reads the local prepared CSV; the source dataset is not committed.
CREATE OR REPLACE VIEW retail_transactions AS
SELECT
    CAST(InvoiceNo AS VARCHAR) AS invoice_no,
    CAST(StockCode AS VARCHAR) AS stock_code,
    NULLIF(TRIM(CAST(Description AS VARCHAR)), '') AS description,
    TRY_CAST(Quantity AS INTEGER) AS quantity,
    TRY_CAST(InvoiceDate AS TIMESTAMP) AS invoice_date,
    TRY_CAST(UnitPrice AS DECIMAL(12, 4)) AS unit_price_gbp,
    TRY_CAST(CustomerID AS BIGINT) AS customer_id,
    NULLIF(TRIM(CAST(Country AS VARCHAR)), '') AS country,
    CAST(InvoiceNo AS VARCHAR) LIKE 'C%' AS is_cancellation,
    TRY_CAST(Quantity AS DECIMAL(18, 4)) * TRY_CAST(UnitPrice AS DECIMAL(12, 4)) AS line_value_gbp
FROM read_csv_auto('data/processed/online_retail.csv', header = true, all_varchar = true);
