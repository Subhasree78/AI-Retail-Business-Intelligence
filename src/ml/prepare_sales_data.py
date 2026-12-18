import pandas as pd
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parents[2]

input_path = BASE_DIR / "data" / "processed" / "retail_processed.csv"
output_path = BASE_DIR / "data" / "processed" / "monthly_sales.csv"

# 2. Load the processed retail dataset
df = pd.read_csv(input_path)

# 3. Convert InvoiceDate into datetime format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# 4. Extract year and month
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")

# 5. Calculate monthly revenue
monthly_sales = (
    df.groupby("YearMonth")["Revenue"]
    .sum()
    .reset_index()
)

# 6. Convert YearMonth into string format
monthly_sales["YearMonth"] = monthly_sales["YearMonth"].astype(str)

# 7. Rename columns
monthly_sales.columns = ["Month", "TotalRevenue"]

# 8. Save the monthly sales dataset
monthly_sales.to_csv(output_path, index=False)

# 9. Display results
print("Monthly sales dataset created successfully!")
print(monthly_sales)

print("\nTotal months:", len(monthly_sales))
print("Saved to:", output_path)