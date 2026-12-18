import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.linear_model import LinearRegression

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parents[2]

input_path = BASE_DIR / "data" / "processed" / "ml_features.csv"
sales_path = BASE_DIR / "data" / "processed" / "monthly_sales.csv"

model_path = BASE_DIR / "data" / "processed" / "sales_forecasting_model.pkl"
output_path = BASE_DIR / "data" / "processed" / "future_sales_prediction.csv"

# 2. Load historical data
df = pd.read_csv(input_path)
sales = pd.read_csv(sales_path)

# 3. Select features and target
features = [
    "Year",
    "MonthNumber",
    "MonthSin",
    "MonthCos",
    "PreviousMonthRevenue",
    "RevenueTwoMonthsAgo"
]

X = df[features]
y = df["TotalRevenue"]

# 4. Train final model using all available records
model = LinearRegression()
model.fit(X, y)

# 5. Save trained model
joblib.dump(model, model_path)

# 6. Prepare next month's features
last_month = pd.to_datetime(sales["Month"].iloc[-1])
next_month = last_month + pd.offsets.MonthBegin(1)

last_revenue = sales["TotalRevenue"].iloc[-1]
previous_revenue = sales["TotalRevenue"].iloc[-2]

month_number = next_month.month

future_data = pd.DataFrame([{
    "Year": next_month.year,
    "MonthNumber": month_number,
    "MonthSin": np.sin(2 * np.pi * month_number / 12),
    "MonthCos": np.cos(2 * np.pi * month_number / 12),
    "PreviousMonthRevenue": last_revenue,
    "RevenueTwoMonthsAgo": previous_revenue
}])

# 7. Predict future revenue
prediction = model.predict(future_data[features])[0]

# 8. Save prediction
result = pd.DataFrame({
    "Month": [next_month.strftime("%Y-%m")],
    "PredictedRevenue": [round(prediction, 2)]
})

result.to_csv(output_path, index=False)

# 9. Display results
print("Future Sales Prediction")
print("-----------------------")
print(result.to_string(index=False))

print("\nModel saved to:", model_path)
print("Prediction saved to:", output_path)