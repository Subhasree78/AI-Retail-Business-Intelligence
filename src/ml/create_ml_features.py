import pandas as pd
import numpy as np
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parents[2]

input_path = BASE_DIR / "data" / "processed" / "monthly_sales.csv"
output_path = BASE_DIR / "data" / "processed" / "ml_features.csv"

# 2. Load monthly sales data
df = pd.read_csv(input_path)

# 3. Convert Month into datetime
df["Month"] = pd.to_datetime(df["Month"])

# 4. Create time-based features
df["Year"] = df["Month"].dt.year
df["MonthNumber"] = df["Month"].dt.month

# 5. Create seasonal features
df["MonthSin"] = np.sin(2 * np.pi * df["MonthNumber"] / 12)
df["MonthCos"] = np.cos(2 * np.pi * df["MonthNumber"] / 12)

# 6. Create previous-month revenue features
df["PreviousMonthRevenue"] = df["TotalRevenue"].shift(1)
df["RevenueTwoMonthsAgo"] = df["TotalRevenue"].shift(2)

# 7. Remove rows with missing lag values
df = df.dropna().reset_index(drop=True)

# 8. Save ML-ready dataset
df.to_csv(output_path, index=False)

# 9. Display results
print("ML features created successfully!")
print(df)

print("\nTotal records:", len(df))
print("Saved to:", output_path)