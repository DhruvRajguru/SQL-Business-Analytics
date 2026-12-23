-- Data-quality checks. Each query returns evidence; do not assume expected values.
-- 1. Row count and date coverage.
SELECT COUNT(*) AS row_count,
       MIN(invoice_date) AS first_invoice_date,
       MAX(invoice_date) AS last_invoice_date
FROM retail_transactions;

-- 2. Missingness by important field.
SELECT
    COUNT(*) FILTER (WHERE invoice_no IS NULL OR TRIM(invoice_no) = '') AS missing_invoice_no,
    COUNT(*) FILTER (WHERE stock_code IS NULL OR TRIM(stock_code) = '') AS missing_stock_code,
    COUNT(*) FILTER (WHERE invoice_date IS NULL) AS invalid_invoice_date,
    COUNT(*) FILTER (WHERE quantity IS NULL) AS invalid_quantity,
    COUNT(*) FILTER (WHERE unit_price_gbp IS NULL) AS invalid_unit_price,
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_id,
    COUNT(*) FILTER (WHERE country IS NULL) AS missing_country
FROM retail_transactions;

-- 3. Potential duplicate transaction lines (identical business fields).
SELECT invoice_no, stock_code, description, quantity, invoice_date,
       unit_price_gbp, customer_id, country, COUNT(*) AS duplicate_count
FROM retail_transactions
GROUP BY ALL
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC
LIMIT 100;

-- 4. Cancellation and unusual numeric records.
SELECT
    is_cancellation,
    COUNT(*) AS rows,
    SUM(line_value_gbp) AS signed_line_value_gbp,
    COUNT(*) FILTER (WHERE quantity < 0) AS negative_quantity_rows,
    COUNT(*) FILTER (WHERE unit_price_gbp <= 0) AS non_positive_price_rows
FROM retail_transactions
GROUP BY is_cancellation
ORDER BY is_cancellation;
