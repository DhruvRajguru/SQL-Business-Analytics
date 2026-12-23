-- Customer analysis excludes rows without CustomerID and cancellation invoices.
WITH valid_customer_lines AS (
    SELECT customer_id, invoice_no, invoice_date,
           quantity * unit_price_gbp AS line_value_gbp
    FROM retail_transactions
    WHERE customer_id IS NOT NULL
      AND NOT is_cancellation
      AND invoice_date IS NOT NULL
      AND quantity IS NOT NULL
      AND unit_price_gbp IS NOT NULL
)
SELECT
    DATE_TRUNC('month', invoice_date)::DATE AS activity_month,
    COUNT(DISTINCT customer_id) AS active_customers,
    COUNT(DISTINCT invoice_no) AS invoices,
    SUM(line_value_gbp) AS line_value_gbp
FROM valid_customer_lines
GROUP BY 1
ORDER BY 1;

-- Repeat-purchase segmentation across the full observed dataset.
WITH customer_orders AS (
    SELECT customer_id, COUNT(DISTINCT invoice_no) AS invoice_count
    FROM retail_transactions
    WHERE customer_id IS NOT NULL AND NOT is_cancellation
    GROUP BY customer_id
)
SELECT
    CASE WHEN invoice_count = 1 THEN 'One invoice'
         WHEN invoice_count >= 2 THEN 'Two or more invoices'
    END AS purchase_frequency,
    COUNT(*) AS customers
FROM customer_orders
GROUP BY 1
ORDER BY 1;
