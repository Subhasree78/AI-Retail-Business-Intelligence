import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parents[2]

input_path = BASE_DIR / "data" / "processed" / "model_predictions.csv"
output_path = BASE_DIR / "visualizations" / "model_predictions.png"

# 2. Load prediction results
df = pd.read_csv(input_path)

# 3. Create comparison chart
plt.figure(figsize=(12, 6))

plt.plot(
    df.index,
    df["Actual Revenue"],
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    df.index,
    df["Linear Regression"],
    marker="o",
    label="Linear Regression"
)

plt.plot(
    df.index,
    df["Random Forest"],
    marker="o",
    label="Random Forest"
)

# 4. Add chart details
plt.title("Actual vs Predicted Retail Revenue")
plt.xlabel("Test Month")
plt.ylabel("Revenue")
# Display actual test month names
monthly_data = pd.read_csv(
    BASE_DIR / "data" / "processed" / "monthly_sales.csv"
)

test_months = monthly_data["Month"].iloc[-3:]

plt.xticks(
    df.index,
    pd.to_datetime(test_months).dt.strftime("%b %Y"),
    rotation=15
)
plt.legend()
plt.grid(True)

# 5. Save chart
plt.tight_layout()
plt.savefig(output_path, dpi=300)
plt.show()

print("Prediction visualization saved successfully!")
print("Saved to:", output_path)