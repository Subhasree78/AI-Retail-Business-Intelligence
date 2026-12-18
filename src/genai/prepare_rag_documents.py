import pandas as pd
import os

from langchain_core.documents import Document
# Project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Load processed retail dataset
data_path = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "retail_processed.csv"
)

df = pd.read_csv(
    data_path,
    dtype={"InvoiceNo": str, "StockCode": str}
)

# Create a list to store RAG documents
documents = []

# Overall business summary
total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()
total_invoices = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()

documents.append(
    Document(
        page_content=f"""Retail Business Overview:
Total revenue: {total_revenue:.2f}
Total quantity sold: {total_quantity}
Total invoices: {total_invoices}
Identified customers: {total_customers}""",
        metadata={
            "document_type": "business_overview"
        }
    )
)

# 2. Monthly revenue documents
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")
monthly_sales = df.groupby("YearMonth")["Revenue"].sum()

for month, revenue in monthly_sales.items():
    documents.append(
        Document(
            page_content=f"Monthly Sales: Revenue for {month} was {revenue:.2f}.",
            metadata={
                "document_type": "monthly_sales",
                "year_month": str(month)
            }
        )
    )

# 3. Country-wise revenue documents
country_sales = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)

for country, revenue in country_sales.items():
    documents.append(
        Document(
            page_content=f"Country Sales: Total revenue from {country} was {revenue:.2f}.",
            metadata={
                "document_type": "country_sales",
                "country": str(country)
            }
        )
    )

# 4. Top 10 product revenue documents
product_sales = (
    df.groupby(["StockCode", "Description"])["Revenue"]
    .sum().sort_values(ascending=False).head(10)
)

for (stock_code, description), revenue in product_sales.items():
    documents.append(
        Document(
            page_content=f"Top Product: {description} (Product Code: {stock_code}) generated revenue of {revenue:.2f}.",
            metadata={
                "document_type": "top_product",
                "stock_code": str(stock_code),
                "description": str(description)
            }
        )
    )

# Save documents to a text file
output_dir = os.path.join(BASE_DIR, "data", "processed")
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "rag_documents.txt")

with open(output_path, "w", encoding="utf-8") as file:
    for document in documents:
        file.write(document.page_content.strip() + "\n\n")

print("RAG documents created successfully!")
print(f"Total documents: {len(documents)}")
print(f"Saved at: {output_path}")

# Save structured documents with metadata
import json

metadata_output_path = os.path.join(output_dir, "rag_documents.json")

structured_documents = [
    {
        "page_content": document.page_content,
        "metadata": document.metadata
    }
    for document in documents
]

with open(metadata_output_path, "w", encoding="utf-8") as file:
    json.dump(structured_documents, file, indent=4, ensure_ascii=False)

print(f"Structured documents saved at: {metadata_output_path}")