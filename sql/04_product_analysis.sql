-- Top products by recorded non-cancellation line value.
-- Descriptions can vary for a stock code; results are grouped by stock code.
SELECT
    stock_code,
    ANY_VALUE(description) AS example_description,
    SUM(quantity) AS total_units,
    SUM(quantity * unit_price_gbp) AS line_value_gbp,
    COUNT(DISTINCT invoice_no) AS invoice_count
FROM retail_transactions
WHERE NOT is_cancellation
  AND stock_code IS NOT NULL
  AND quantity IS NOT NULL
  AND unit_price_gbp IS NOT NULL
GROUP BY stock_code
ORDER BY line_value_gbp DESC
LIMIT 20;

-- Order-value distribution from invoice-level aggregation.
WITH invoice_values AS (
    SELECT invoice_no, SUM(quantity * unit_price_gbp) AS invoice_value_gbp
    FROM retail_transactions
    WHERE NOT is_cancellation
      AND invoice_no IS NOT NULL
      AND quantity IS NOT NULL
      AND unit_price_gbp IS NOT NULL
    GROUP BY invoice_no
)
SELECT
    COUNT(*) AS invoice_count,
    AVG(invoice_value_gbp) AS mean_invoice_value_gbp,
    MEDIAN(invoice_value_gbp) AS median_invoice_value_gbp,
    QUANTILE_CONT(invoice_value_gbp, 0.25) AS p25_invoice_value_gbp,
    QUANTILE_CONT(invoice_value_gbp, 0.75) AS p75_invoice_value_gbp
FROM invoice_values;
