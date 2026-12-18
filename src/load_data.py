
import pandas as pd

file_path = "data/raw/Online_Retail_Cleaned.xlsx"

# Load the sales data
df = pd.read_excel(file_path, sheet_name="Sales_Fact")

# 1. Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Calculate missing-value percentages
print("\n--- Missing Value Percentage ---")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage.round(2))

# 2. Check duplicate rows
print("\n--- Duplicate Rows ---")
duplicate_count = df.duplicated().sum()
print("Number of duplicate rows:", duplicate_count)

# 3. Check dataset dimensions
print("\n--- Dataset Shape ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# 4. Inspect some duplicate records
print("\n--- Sample Duplicate Records ---")

duplicate_records = df[df.duplicated(keep=False)]

print(duplicate_records.head(10).to_string(index=False))

# Check duplicate records by invoice
print("\n--- Duplicate Records by Invoice ---")

duplicate_records = df[df.duplicated(keep=False)]

print(
    duplicate_records.groupby("InvoiceNo")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

# Check exact duplicate count
print("\n--- Exact Duplicate Count ---")
print(df.duplicated().sum())

# Check repeated invoice and product combinations
print("\n--- Repeated Invoice and Product Combinations ---")

repeated_items = (
    df.groupby(["InvoiceNo", "StockCode"])
    .size()
    .reset_index(name="Count")
)

repeated_items = repeated_items[repeated_items["Count"] > 1]

print(repeated_items.head(10).to_string(index=False))
print("Total repeated combinations:", len(repeated_items))

# Inspect repeated invoice-product combinations
print("\n--- Detailed Repeated Items ---")

repeated_details = df[
    df.duplicated(
        subset=["InvoiceNo", "StockCode"],
        keep=False
    )
]

print(
    repeated_details.sort_values(
        ["InvoiceNo", "StockCode"]
    ).head(20).to_string(index=False)
)

# Compare revenue before and after removing exact duplicates
print("\n--- Duplicate Removal Impact ---")

original_revenue = df["Revenue"].sum()

df_without_duplicates = df.drop_duplicates()

cleaned_revenue = df_without_duplicates["Revenue"].sum()

print("Original rows:", len(df))
print("Rows after removing exact duplicates:", len(df_without_duplicates))
print("Rows removed:", len(df) - len(df_without_duplicates))

print("Original revenue:", round(original_revenue, 2))
print("Revenue after removing duplicates:", round(cleaned_revenue, 2))
print(
    "Revenue difference:",
    round(original_revenue - cleaned_revenue, 2)
)

# Check invalid or unusual sales values
print("\n--- Quantity Check ---")
print("Negative quantities:", (df["Quantity"] < 0).sum())
print("Zero quantities:", (df["Quantity"] == 0).sum())

print("\n--- Unit Price Check ---")
print("Negative prices:", (df["UnitPrice"] < 0).sum())
print("Zero prices:", (df["UnitPrice"] == 0).sum())

print("\n--- Revenue Check ---")
print("Negative revenue:", (df["Revenue"] < 0).sum())
print("Zero revenue:", (df["Revenue"] == 0).sum())


# Check cancelled invoices
print("\n--- Invoice Cancellation Check ---")

cancelled_invoices = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]

print("Cancelled invoice rows:", len(cancelled_invoices))
print(
    "Unique cancelled invoices:",
    cancelled_invoices["InvoiceNo"].nunique()
)

print("\n--- Sample Cancelled Invoices ---")
print(cancelled_invoices.head(10).to_string(index=False))


# Validate revenue calculations
print("\n--- Revenue Validation ---")

expected_revenue = (df["Quantity"] * df["UnitPrice"]).round(2)

revenue_mismatch = (
    expected_revenue != df["Revenue"].round(2)
)

print("Revenue mismatches:", revenue_mismatch.sum())

print("\n--- Sample Revenue Mismatches ---")
print(
    df.loc[revenue_mismatch].head(10).to_string(index=False)
)
