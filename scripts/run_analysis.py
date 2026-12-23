"""Execute the SQL analysis files in order and print result tables."""
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[1]
SQL_DIR = ROOT / "sql"
DB = duckdb.connect(database=":memory:")

def main() -> None:
    load_sql = (SQL_DIR / "00_load_data.sql").read_text(encoding="utf-8")
    DB.execute(load_sql)
    for filename in [
        "01_data_quality.sql",
        "02_sales_kpis.sql",
        "03_customer_analysis.sql",
        "04_product_analysis.sql",
    ]:
        print(f"\n{'=' * 18} {filename} {'=' * 18}")
        statements = [s.strip() for s in (SQL_DIR / filename).read_text(encoding="utf-8").split(";") if s.strip()]
        for statement in statements:
            if statement.startswith("--"):
                statement = "\n".join(line for line in statement.splitlines() if not line.strip().startswith("--")).strip()
            if not statement:
                continue
            result = DB.execute(statement)
            if result.description:
                print(result.df().to_string(index=False))

if __name__ == "__main__":
    main()
