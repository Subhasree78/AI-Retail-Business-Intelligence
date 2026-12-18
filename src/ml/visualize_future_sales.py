import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parents[2]

sales_path = BASE_DIR / "data" / "processed" / "monthly_sales.csv"
prediction_path = BASE_DIR / "data" / "processed" / "future_sales_prediction.csv"

output_path = BASE_DIR / "visualizations" / "future_sales_forecast.png"

# 2. Load historical sales and future prediction
sales = pd.read_csv(sales_path)
future = pd.read_csv(prediction_path)

# 3. Prepare dates
sales["Month"] = pd.to_datetime(sales["Month"])
future["Month"] = pd.to_datetime(future["Month"])

# 4. Create visualization
plt.figure(figsize=(12, 6))

plt.plot(
    sales["Month"],
    sales["TotalRevenue"],
    marker="o",
    label="Historical Revenue"
)

plt.scatter(
    future["Month"],
    future["PredictedRevenue"],
    marker="o",
    s=120,
    label="Predicted Revenue"
)

# 5. Add chart details
plt.title("Retail Sales Forecast — January 2012")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)

# 6. Save chart
plt.tight_layout()
plt.savefig(output_path, dpi=300)
plt.show()

print("Future sales visualization saved successfully!")
print("Saved to:", output_path)