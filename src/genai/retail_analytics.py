
import os
import pandas as pd

# Find project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Dataset location
DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "retail_processed.csv"
)

# Load retail dataset
df = pd.read_csv(
    DATA_PATH,
    dtype={"InvoiceNo": str, "StockCode": str}
)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")


def get_total_revenue():
    return df["Revenue"].sum()


def get_total_quantity():
    return df["Quantity"].sum()


def get_total_invoices():
    return df["InvoiceNo"].nunique()

def get_average_order_value():
    total_revenue = get_total_revenue()
    total_invoices = get_total_invoices()

    if total_invoices == 0:
        return 0

    return total_revenue / total_invoices

def get_average_revenue_per_customer():
    total_revenue = get_total_revenue()
    total_customers = get_total_customers()

    if total_customers == 0:
        return 0

    return total_revenue / total_customers

def get_repeat_customer_rate():

    customer_orders = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )

    repeat_customers = (customer_orders > 1).sum()
    total_customers = len(customer_orders)

    if total_customers == 0:
        return 0

    return (repeat_customers / total_customers) * 100

def get_monthly_revenue_growth():

    monthly_revenue = (
        df.groupby("YearMonth")["Revenue"]
        .sum()
        .sort_index()
    )

    monthly_growth = monthly_revenue.pct_change() * 100

    return monthly_growth.round(2)

def get_country_revenue_contribution():

    country_revenue = df.groupby("Country")["Revenue"].sum()

    total_revenue = get_total_revenue()

    if total_revenue == 0:
        return country_revenue * 0

    contribution = (country_revenue / total_revenue) * 100

    return contribution.sort_values(ascending=False).round(2)

def get_average_items_per_invoice():

    invoice_items = (
        df.groupby("InvoiceNo")["Quantity"]
        .sum()
    )

    if invoice_items.empty:
        return 0

    return invoice_items.mean()

def get_top_customers():

    customer_revenue = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    return customer_revenue.head(10).round(2)

def get_average_customer_lifetime_value():

    identified_customer_revenue = (
        df.dropna(subset=["CustomerID"])["Revenue"].sum()
    )

    total_customers = get_total_customers()

    if total_customers == 0:
        return 0

    return identified_customer_revenue / total_customers

def get_customer_revenue_segments():

    customer_revenue = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["Revenue"]
        .sum()
    )

    segments = pd.qcut(
        customer_revenue,
        q=3,
        labels=["Low Value", "Medium Value", "High Value"]
    )

    return segments.value_counts().sort_index()

def get_average_purchase_frequency():

    customer_orders = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )

    if customer_orders.empty:
        return 0

    return customer_orders.mean()

def get_average_customer_recency():

    customer_last_purchase = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["InvoiceDate"]
        .max()
    )

    reference_date = df["InvoiceDate"].max()

    customer_recency = (
        reference_date - customer_last_purchase
    ).dt.days

    if customer_recency.empty:
        return 0

    return customer_recency.mean()

def get_inactive_customers(days=90):

    customer_last_purchase = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["InvoiceDate"]
        .max()
    )

    reference_date = df["InvoiceDate"].max()

    customer_recency = (
        reference_date - customer_last_purchase
    ).dt.days

    inactive_customers = customer_recency[
        customer_recency > days
    ]

    return inactive_customers

def get_monthly_new_customers():

    customer_first_purchase = (
        df.dropna(subset=["CustomerID"])
        .groupby("CustomerID")["InvoiceDate"]
        .min()
    )

    monthly_new_customers = (
        customer_first_purchase
        .dt.to_period("M")
        .value_counts()
        .sort_index()
    )

    return monthly_new_customers

def get_monthly_active_customers():

    monthly_customers = (
        df.dropna(subset=["CustomerID"])
        .groupby("YearMonth")["CustomerID"]
        .nunique()
    )

    return monthly_customers

def get_monthly_customer_retention():

    monthly_customers = (
        df.dropna(subset=["CustomerID"])
        .groupby("YearMonth")["CustomerID"]
        .apply(set)
        .sort_index()
    )

    retention_rates = {}

    months = monthly_customers.index

    for i in range(1, len(months)):

        previous_customers = monthly_customers.iloc[i - 1]
        current_customers = monthly_customers.iloc[i]

        retained_customers = (
            previous_customers & current_customers
        )

        if len(previous_customers) == 0:
            retention_rates[months[i]] = 0
        else:
            retention_rates[months[i]] = (
                len(retained_customers)
                / len(previous_customers)
            ) * 100

    return pd.Series(
        retention_rates,
        name="Retention Rate (%)"
    ).round(2)

def get_top_products_by_quantity():

    product_quantity = (
        df.groupby(["StockCode", "Description"])["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    return product_quantity.head(10)

def get_total_customers():
    return df["CustomerID"].nunique()


def get_top_country():
    country_revenue = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    return country_revenue.head(1)

def get_country_revenue():
    country_revenue = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    return country_revenue.round(2)

def get_country_monthly_revenue():

    country_monthly_revenue = (
        df.groupby(["Country", "YearMonth"])["Revenue"]
        .sum()
        .sort_index()
    )

    return country_monthly_revenue.round(2)

def get_lowest_countries():
    country_revenue = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=True)
    )

    return country_revenue.head(5)

def get_top_product():
    product_revenue = (
        df.groupby(["StockCode", "Description"])["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    return product_revenue.head(1)


def get_top_month():

    monthly_revenue = (
        df.groupby("YearMonth")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    return monthly_revenue.head(1)

def get_last_three_months():
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")

    monthly_revenue = (
        df.groupby("YearMonth")["Revenue"]
        .sum()
        .sort_index()
    )

    return monthly_revenue.tail(3).round(2)

# Test analytical functions
if __name__ == "__main__":

    print("\nRETAIL BUSINESS ANALYTICS")
    print("-" * 40)

    print("\nTotal Revenue:")
    print(round(get_total_revenue(), 2))

    print("\nHighest Revenue Country:")
    print(get_top_country())

    print("\nHighest Revenue Product:")
    print(get_top_product())

    print("\nHighest Revenue Month:")
    print(get_top_month())

    print("\nLowest Revenue Countries:")
    print(get_lowest_countries())

    print("\nLast Three Months Revenue:")
    print(get_last_three_months())

    print("\nTotal Quantity Sold:")
    print(get_total_quantity())

    print("\nTotal Invoices:")
    print(get_total_invoices())

    print("\nAverage Order Value:")
    print(round(get_average_order_value(), 2))

    print("\nAverage Revenue per Customer:")
    print(round(get_average_revenue_per_customer(), 2))

    print("\nRepeat Customer Rate:")
    print(round(get_repeat_customer_rate(), 2), "%")

    print("\nMonthly Revenue Growth Rate:")
    print(get_monthly_revenue_growth())

    print("\nTop 10 Countries by Revenue Contribution:")
    print(get_country_revenue_contribution().head(10))

    print("\nAverage Items per Invoice:")
    print(round(get_average_items_per_invoice(), 2))

    print("\nTop 10 Customers by Revenue:")
    print(get_top_customers())

    print("\nAverage Historical Revenue per Identified Customer (CLV Proxy):")
    print(round(get_average_customer_lifetime_value(), 2))

    print("\nCustomer Revenue Segments:")
    print(get_customer_revenue_segments())

    print("\nAverage Purchase Frequency:")
    print(round(get_average_purchase_frequency(), 2))

    print("\nAverage Customer Recency (Days):")
    print(round(get_average_customer_recency(), 2))

    inactive_customers = get_inactive_customers()
    print("\nInactive Customers (More Than 90 Days):")
    print(len(inactive_customers))

    print("\nMonthly New Customers:")
    print(get_monthly_new_customers())

    print("\nMonthly Active Customers:")
    print(get_monthly_active_customers())

    print("\nMonthly Customer Retention Rate:")
    print(get_monthly_customer_retention())

    print("\nTop 10 Products by Quantity Sold:")
    print(get_top_products_by_quantity())

    print("\nTotal Identified Customers:")
    print(get_total_customers())
