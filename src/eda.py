
import pandas as pd

# Load the processed dataset
df = pd.read_csv(
    "data/processed/retail_processed.csv",
    parse_dates=["InvoiceDate"],
    dtype={"InvoiceNo": "string"},
    low_memory=False
)

# Calculate basic sales KPIs
print("--- Basic Sales KPIs ---")

print("Total Revenue:", round(df["Revenue"].sum(), 2))
print("Total Quantity Sold:", df["Quantity"].sum())
print("Unique Invoices:", df["InvoiceNo"].nunique())
print("Unique Products:", df["StockCode"].nunique())
print("Unique Customers:", df["CustomerID"].nunique())

print("\n--- Invoice Number Inspection ---")

print("InvoiceNo data type:", df["InvoiceNo"].dtype)
print("Unique invoice numbers:", df["InvoiceNo"].nunique())

print("\nSample invoice numbers:")
print(df["InvoiceNo"].drop_duplicates().head(10).to_list())


# Monthly revenue analysis
print("\n--- Monthly Revenue Analysis ---")

df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
)

monthly_revenue["Month"] = (
    monthly_revenue["Month"].astype(str)
)

print(monthly_revenue.to_string(index=False))


# Calculate month-over-month revenue growth
monthly_revenue["MoM Growth (%)"] = (
    monthly_revenue["Revenue"].pct_change() * 100
)

# December 2011 is incomplete
monthly_revenue.loc[
    monthly_revenue["Month"] == "2011-12",
    "MoM Growth (%)"
] = float("nan")

print("\n--- Monthly Revenue Growth ---")
print(
    monthly_revenue[
        ["Month", "Revenue", "MoM Growth (%)"]
    ].round(2).to_string(index=False)
)

import matplotlib.pyplot as plt

# Monthly revenue trend
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_revenue["Month"],
    monthly_revenue["Revenue"],
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue (Millions)")
plt.gca().yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, pos: f"{x / 1_000_000:.1f}")
)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the chart
plt.savefig(
    "visualizations/monthly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# Monthly revenue growth chart
growth_data = monthly_revenue.dropna(
    subset=["MoM Growth (%)"]
)

plt.figure(figsize=(12, 6))

plt.bar(
    growth_data["Month"],
    growth_data["MoM Growth (%)"]
)

plt.axhline(y=0, linewidth=1)
plt.title("Month-over-Month Revenue Growth", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue Growth (%)")
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/monthly_revenue_growth.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# Country-wise revenue analysis
print("\n--- Country-wise Revenue Analysis ---")

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

print("\nTop 10 Countries by Revenue:")
print(country_revenue.head(10).to_string(index=False))


# Top 10 countries revenue chart
top_10_countries = country_revenue.head(10).sort_values(
    "Revenue",
    ascending=True
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_10_countries["Country"],
    top_10_countries["Revenue"]
)

plt.title("Top 10 Countries by Revenue", fontsize=16)
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/top_10_countries_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Product-wise revenue analysis
print("\n--- Product-wise Revenue Analysis ---")

product_revenue = (
    df.groupby(["StockCode", "Description"], as_index=False)
    ["Revenue"].sum()
    .sort_values("Revenue", ascending=False)
)

print("\nTop 10 Products by Revenue:")
print(
    product_revenue.head(10).to_string(index=False)
)


# Product-wise quantity analysis
print("\n--- Product-wise Quantity Analysis ---")

product_quantity = (
    df.groupby(["StockCode", "Description"], as_index=False)
    ["Quantity"].sum()
    .sort_values("Quantity", ascending=False)
)

print("\nTop 10 Products by Quantity Sold:")
print(
    product_quantity.head(10).to_string(index=False)
)


# Compare product revenue and quantity
print("\n--- Revenue and Quantity Comparison ---")

product_comparison = pd.merge(
    product_revenue,
    product_quantity,
    on=["StockCode", "Description"],
    how="inner"
)

product_comparison["Revenue Rank"] = (
    product_comparison["Revenue"]
    .rank(method="min", ascending=False)
    .astype(int)
)

product_comparison["Quantity Rank"] = (
    product_comparison["Quantity"]
    .rank(method="min", ascending=False)
    .astype(int)
)

print("\nTop 10 Revenue Entries with Quantity Rankings:")
print(
    product_comparison
    .sort_values("Revenue", ascending=False)
    [[
        "StockCode", "Description", "Revenue",
        "Quantity", "Revenue Rank", "Quantity Rank"
    ]]
    .head(10)
    .to_string(index=False)
)


# Top 10 entries by quantity sold chart
top_10_quantity = (
    product_quantity.head(10)
    .sort_values("Quantity", ascending=True)
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_10_quantity["Description"],
    top_10_quantity["Quantity"]
)

plt.title("Top 10 Entries by Quantity Sold", fontsize=16)
plt.xlabel("Quantity Sold")
plt.ylabel("Product / Description")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/top_10_products_quantity.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Top 10 entries by revenue chart
top_10_products = (
    product_revenue.head(10)
    .sort_values("Revenue", ascending=True)
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_10_products["Description"],
    top_10_products["Revenue"]
)

plt.title("Top 10 Entries by Revenue", fontsize=16)
plt.xlabel("Revenue")
plt.ylabel("Product / Description")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/top_10_products_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()



# Customer-wise revenue analysis
print("\n--- Customer Analysis ---")

# Exclude transactions without a CustomerID
customer_df = df.dropna(subset=["CustomerID"]).copy()

customer_analysis = (
    customer_df.groupby("CustomerID")
    .agg(
        Revenue=("Revenue", "sum"),
        Total_Quantity=("Quantity", "sum"),
        Total_Invoices=("InvoiceNo", "nunique")
    )
    .reset_index()
)

# Top 10 customers by revenue
top_customers = customer_analysis.sort_values(
    "Revenue", ascending=False
).head(10)

print("\nTop 10 Customers by Revenue:")
print(top_customers.to_string(index=False))

print("\n--- Customer Summary ---")
print("Unique customers:", customer_analysis["CustomerID"].nunique())
print(
    "Average revenue per customer:",
    round(customer_analysis["Revenue"].mean(), 2)
)


# Customer Segmentation - RFM Data Inspection

print("\n--- Customer RFM Analysis ---")

rfm_df = pd.read_excel(
    "data/raw/Online_Retail_Cleaned.xlsx",
    sheet_name="Customer_RFM"
)

print("\nRFM Dataset Shape:")
print(rfm_df.shape)

print("\nRFM Columns:")
print(rfm_df.columns.tolist())

print("\nFirst 10 RFM Records:")
print(rfm_df.head(10).to_string(index=False))

print("\nCustomer Segments:")
print(rfm_df["Segment"].value_counts(dropna=False))



# Customer segment visualization
segment_counts = rfm_df["Segment"].value_counts()

plt.figure(figsize=(11, 6))

plt.bar(
    segment_counts.index,
    segment_counts.values
)

plt.title("Customer Segment Distribution", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/customer_segments.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# RFM Segment Analysis

segment_analysis = (
    rfm_df.groupby("Segment")
    .agg(
        Customers=("CustomerID", "count"),
        Avg_Recency=("Recency", "mean"),
        Avg_Frequency=("Frequency", "mean"),
        Avg_Monetary=("Monetary", "mean")
    )
    .round(2)
    .sort_values("Customers", ascending=False)
)

print("\n--- RFM Segment Analysis ---")
print(segment_analysis.to_string())


# Average Monetary Value by Customer Segment

monetary_by_segment = (
    rfm_df.groupby("Segment")["Monetary"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(11, 6))
plt.bar(monetary_by_segment.index, monetary_by_segment.values)

plt.title("Average Monetary Value by Customer Segment", fontsize=16)
plt.xlabel("Customer Segment")
plt.ylabel("Average Monetary Value")
plt.xticks(rotation=25, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/average_monetary_by_segment.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
