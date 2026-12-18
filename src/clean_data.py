
import pandas as pd

# Load the original dataset
file_path = "data/raw/Online_Retail_Cleaned.xlsx"
df = pd.read_excel(file_path, sheet_name="Sales_Fact")

# Create a separate working copy
clean_df = df.copy()

# Display the initial cleaning summary
print("--- Cleaning Summary ---")
print("Original rows:", len(df))
print("Working copy rows:", len(clean_df))
print("Missing CustomerIDs:", clean_df["CustomerID"].isnull().sum())
print("Exact duplicate rows:", clean_df.duplicated().sum())

# Check transaction date range
print("\n--- Transaction Date Range ---")

clean_df["InvoiceDate"] = pd.to_datetime(
    clean_df["InvoiceDate"],
    errors="coerce"
)

print("Earliest date:", clean_df["InvoiceDate"].min())
print("Latest date:", clean_df["InvoiceDate"].max())
print("Invalid dates:", clean_df["InvoiceDate"].isna().sum())


# Save the processed dataset
output_path = "data/processed/retail_processed.csv"

clean_df.to_csv(output_path, index=False)

print("\n--- Processed Dataset Saved ---")
print("File:", output_path)
print("Rows:", len(clean_df))
print("Columns:", len(clean_df.columns))
