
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

    print("\nTotal Identified Customers:")
    print(get_total_customers())
