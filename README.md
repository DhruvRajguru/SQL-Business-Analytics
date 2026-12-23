# SQL Business Analytics Case Study

A reproducible SQL portfolio project using the **UCI Online Retail** transaction dataset. The goal is to answer practical retail business questions with transparent SQL, documented KPI definitions, and validation—not to present unverified business conclusions.

## Project status

**In progress — project scope and dataset selected.** SQL transformations, query validation, and findings will be added in subsequent milestones. No analytical results are claimed yet.

## Business questions

1. How do order-line sales and order counts change over time?
2. Which countries contribute the most sales, excluding the United Kingdom only when a clearly labelled comparison requires it?
3. Which products generate the highest recorded sales value?
4. What is the distribution of order value and items per invoice?
5. How do cancellations affect the gross-sales view?
6. How many customers are active by month, and how does repeat purchasing vary?

## Dataset and attribution

- **Source:** [UCI Machine Learning Repository — Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Citation:** Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), as stated by UCI. Attribution is required.
- **Coverage:** Transactions from 1 December 2010 through 9 December 2011; UCI reports 541,909 instances.
- **Fields documented by UCI:** InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, and Country.
- The original workbook is not committed to this repository. Download it from the UCI page and place it in the local `data/raw/` directory when the ingestion workflow is added. The data directory is excluded from Git.

## Planned analytical conventions

- Preserve invoice and product identifiers as text so leading zeros and cancellation prefixes are not lost.
- Treat invoice numbers beginning with `C` as cancellation records, following UCI's field description; report them separately rather than silently deleting them.
- Calculate line value as `Quantity * UnitPrice`. Any gross-sales measure must explicitly state its inclusion/exclusion rules.
- Keep rows with missing customer identifiers for sales-level analysis, but exclude them from customer-level metrics and disclose the denominator.
- Validate date parsing, numeric fields, duplicate rows, missing identifiers, negative quantities, and non-positive unit prices before interpreting results.
- Use GBP (£) because UCI documents UnitPrice in sterling.

These are analysis rules to be tested against the downloaded file; they are not reported findings.

## Planned repository structure

```text
.
├── data/
│   ├── raw/                 # downloaded source file (not committed)
│   └── processed/           # generated local files (not committed)
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_sales_kpis.sql
│   ├── 03_customer_analysis.sql
│   └── 04_product_country_analysis.sql
├── scripts/                 # reproducible local data preparation
├── tests/                   # SQL/data validation checks
├── requirements.txt
└── README.md
```

## Planned tools

- DuckDB for local analytical SQL
- Python for repeatable source-file preparation and validation
- SQL CTEs, joins, conditional aggregation, date functions, and window functions

Exact dependency versions and runnable commands will be documented when the ingestion and query files are committed.

## Limitations

- This is one historical retailer dataset, not a representative sample of all retail businesses.
- The data ends in December 2011; patterns must not be described as current market behaviour.
- Customer identifiers may be absent on some records, limiting customer-level analysis.
- The dataset does not provide costs, margins, marketing spend, or inventory availability; revenue-like sales value is not profit.
- Any exclusions, deduplication, and treatment of cancellations will be disclosed alongside the relevant query.

## Validation plan

The project will not publish KPI values until the SQL has been run against the source dataset. Planned checks include source row counts, parsed date range, cancellation classification, duplicate checks, reconciliation of line-level and aggregated totals, and tests for null/invalid KPI inputs.

## Reproducibility

The full setup and run instructions will be added with the first executable ingestion and SQL milestone. For now, obtain the original workbook from the UCI dataset page above; do not substitute an unattributed mirror.
