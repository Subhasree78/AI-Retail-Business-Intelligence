import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
db_path = BASE_DIR / "data" / "processed" / "retail.db"

conn = sqlite3.connect(db_path)

query = """
SELECT
    ROUND(SUM(Revenue), 2),
    SUM(Quantity),
    COUNT(DISTINCT InvoiceNo),
    COUNT(DISTINCT StockCode),
    COUNT(DISTINCT CustomerID)
FROM sales;
"""

result = conn.execute(query).fetchone()

print("Total Revenue:", result[0])
print("Total Quantity:", result[1])
print("Unique Invoices:", result[2])
print("Unique Products:", result[3])
print("Unique Customers:", result[4])

conn.close()