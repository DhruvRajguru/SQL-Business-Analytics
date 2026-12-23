-- Sales KPIs. Values are order-line value (quantity * unit price), not profit.
-- Cancellation invoices are separated explicitly; no silent deletion.
WITH classified AS (
    SELECT *,
           CASE WHEN is_cancellation THEN 'Cancellation'
                WHEN quantity < 0 OR unit_price_gbp <= 0 THEN 'Review'
                ELSE 'Non-cancellation' END AS record_group
    FROM retail_transactions
    WHERE invoice_date IS NOT NULL AND line_value_gbp IS NOT NULL
)
SELECT
    DATE_TRUNC('month', invoice_date)::DATE AS sales_month,
    COUNT(DISTINCT invoice_no) FILTER (WHERE NOT is_cancellation) AS non_cancellation_invoices,
    SUM(line_value_gbp) FILTER (WHERE NOT is_cancellation) AS non_cancellation_line_value_gbp,
    SUM(line_value_gbp) FILTER (WHERE is_cancellation) AS cancellation_line_value_gbp,
    SUM(line_value_gbp) AS signed_total_line_value_gbp
FROM classified
GROUP BY 1
ORDER BY 1;

-- Country-level non-cancellation line value. Customer ID is not required here.
SELECT country,
       COUNT(DISTINCT invoice_no) AS invoice_count,
       SUM(line_value_gbp) AS line_value_gbp
FROM retail_transactions
WHERE NOT is_cancellation
  AND country IS NOT NULL
  AND invoice_date IS NOT NULL
  AND line_value_gbp IS NOT NULL
GROUP BY country
ORDER BY line_value_gbp DESC;
