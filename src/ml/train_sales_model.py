import pandas as pd
from pathlib import Path

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parents[2]

input_path = BASE_DIR / "data" / "processed" / "ml_features.csv"

# 2. Load ML dataset
df = pd.read_csv(input_path)

# 3. Select input features (X)
X = df[
    [
        "Year",
        "MonthNumber",
        "MonthSin",
        "MonthCos",
        "PreviousMonthRevenue",
        "RevenueTwoMonthsAgo"
    ]
]

# 4. Select target (y)
y = df["TotalRevenue"]

# 5. Split data chronologically
split_index = int(len(df) * 0.8)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

# 6. Create Linear Regression model
model = LinearRegression()

# 7. Train the model
model.fit(X_train, y_train)

# 8. Make predictions
y_pred = model.predict(X_test)

# 9. Evaluate the model
mae = mean_absolute_error(y_test, y_pred)
rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

# 10. Display results
print("Retail Sales Forecasting Model")
print("--------------------------------")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("\nModel Evaluation")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

print("\nActual vs Predicted Revenue")

results = pd.DataFrame({
    "Actual Revenue": y_test.values,
    "Predicted Revenue": y_pred
})

print(results.round(2))

# 11. Train Random Forest model
rf_model = RandomForestRegressor(
    n_estimators=100,
    max_depth=3,
    min_samples_leaf=2,
    random_state=42
)

rf_model.fit(X_train, y_train)

# 12. Make predictions
rf_predictions = rf_model.predict(X_test)

# 13. Evaluate Random Forest
rf_mae = mean_absolute_error(y_test, rf_predictions)
rf_rmse = mean_squared_error(y_test, rf_predictions) ** 0.5
rf_r2 = r2_score(y_test, rf_predictions)

print("\nRandom Forest Model Evaluation")
print("--------------------------------")
print("MAE:", round(rf_mae, 2))
print("RMSE:", round(rf_rmse, 2))
print("R2 Score:", round(rf_r2, 4))

print("\nActual vs Random Forest Predictions")

rf_results = pd.DataFrame({
    "Actual Revenue": y_test.values,
    "Predicted Revenue": rf_predictions
})

print(rf_results.round(2))

# 14. Save model predictions for visualization

comparison = pd.DataFrame({
    "Actual Revenue": y_test.values,
    "Linear Regression": y_pred,
    "Random Forest": rf_predictions
})

output_path = BASE_DIR / "data" / "processed" / "model_predictions.csv"

comparison.to_csv(output_path, index=False)

print("\nModel predictions saved successfully!")
print("Saved to:", output_path)