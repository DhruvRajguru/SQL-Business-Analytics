# SQL Business Analytics Case Study

A reproducible retail analytics project using the **UCI Online Retail** transaction dataset. It demonstrates data preparation, data-quality checks, KPI definitions, and analytical SQL. Results are not published until they have been run against the original source workbook.

## Project status

**Implementation milestone 1 complete:** source preparation, DuckDB loading, four SQL analysis files, and an ordered runner are committed. **Dataset execution and result validation are still pending** because the source workbook has not yet been added to the local runtime. No business findings or KPI values are claimed.

## Business questions

1. How do order-line values and invoice counts change over time?
2. Which countries contribute the most recorded sales value?
3. Which products generate the highest recorded line value?
4. What is the distribution of invoice value?
5. How do cancellation invoices affect the signed line-value view?
6. How many customers are active by month, and how common are repeat purchases?

## Dataset and attribution

- **Source:** [UCI Machine Learning Repository — Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Citation:** Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), as stated by UCI.
- **Coverage:** 1 December 2010 through 9 December 2011; UCI reports 541,909 instances.
- **Fields:** InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, and Country.
- Download the original workbook from UCI and save it as `data/raw/OnlineRetail.xlsx`. The workbook and generated data are excluded from Git.

## Setup and run

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/prepare_data.py
python scripts/run_analysis.py
```

The preparation script validates required columns, preserves invoice and stock codes as text, parses dates and numeric fields, and writes `data/processed/online_retail.csv`. The runner creates an in-memory DuckDB view and executes the SQL files in order.

## Repository structure

```text
.
├── data/
│   ├── raw/OnlineRetail.xlsx       # download locally; not committed
│   └── processed/online_retail.csv # generated locally; not committed
├── scripts/
│   ├── prepare_data.py
│   └── run_analysis.py
├── sql/
│   ├── 00_load_data.sql
│   ├── 01_data_quality.sql
│   ├── 02_sales_kpis.sql
│   ├── 03_customer_analysis.sql
│   └── 04_product_analysis.sql
├── requirements.txt
└── README.md
```

## Analytical conventions

- Invoice and product identifiers remain text so leading zeros and cancellation prefixes are preserved.
- Invoice numbers beginning with `C` are classified as cancellation records and reported separately.
- Line value is `Quantity * UnitPrice`, in GBP (£). It is not profit because costs and margins are unavailable.
- Missing customer IDs remain in sales-level analysis but are excluded from customer-level metrics.
- Potential duplicates and unusual numeric values are surfaced for review; the scripts do not silently deduplicate records.
- Country and product summaries use non-cancellation records and explicitly disclose their filters.

## Limitations

- This is one historical retailer dataset, not a representative sample of all retail businesses.
- The data ends in 2011 and must not be described as current market behaviour.
- Some customer identifiers are missing, limiting customer-level analysis.
- The dataset does not provide costs, margins, marketing spend, or inventory availability.
- KPI values, findings, and interpretations will be added only after running and validating the analysis against the source workbook.

## Validation still required

- Confirm source row count and parsed date range against UCI documentation.
- Review missing values, invalid dates, duplicate candidates, negative quantities, and non-positive unit prices.
- Reconcile monthly and overall line-value totals.
- Inspect cancellation treatment and customer-level denominators.
