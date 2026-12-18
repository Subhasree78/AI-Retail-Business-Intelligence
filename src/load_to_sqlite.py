
import sqlite3
from pathlib import Path
import pandas as pd

# Project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# Input and output paths
csv_path = BASE_DIR / "data" / "processed" / "retail_processed.csv"
db_path = BASE_DIR / "data" / "processed" / "retail.db"

# Load processed CSV
df = pd.read_csv(
    csv_path,
    dtype={"InvoiceNo": "string", "StockCode": "string"},
    low_memory=False
)

# Store the data in SQLite
with sqlite3.connect(db_path) as conn:
    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False,
        chunksize=10000
    )

    # Verify the number of records
    count = conn.execute(
        "SELECT COUNT(*) FROM sales"
    ).fetchone()[0]

print("Database created successfully!")
print("Database path:", db_path)
print("Total records:", count)
print("Total columns:", len(df.columns))
