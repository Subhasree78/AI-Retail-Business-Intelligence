import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
db_path = BASE_DIR / "data" / "processed" / "retail.db"

with sqlite3.connect(db_path) as conn:

    # Query 1: Customer Category Revenue Ranking

    query = """
    WITH customer_sales AS (
        SELECT
            CustomerID,
            SUM(Revenue) AS Total_Revenue
        FROM sales
        WHERE CustomerID IS NOT NULL
        GROUP BY CustomerID
    ),
    customer_categories AS (
        SELECT
            CustomerID,
            Total_Revenue,
            CASE
                WHEN Total_Revenue >= 10000 THEN 'High Value'
                WHEN Total_Revenue >= 5000 THEN 'Medium Value'
                ELSE 'Low Value'
            END AS Customer_Category
        FROM customer_sales
    ),
    category_summary AS (
        SELECT
            Customer_Category,
            COUNT(*) AS Total_Customers,
            SUM(Total_Revenue) AS Category_Revenue
        FROM customer_categories
        GROUP BY Customer_Category
    ),
    ranked_categories AS (
        SELECT
            Customer_Category,
            Total_Customers,
            Category_Revenue,
            RANK() OVER (
                ORDER BY Category_Revenue DESC
            ) AS Revenue_Rank
        FROM category_summary
    )
    SELECT
        Customer_Category,
        Total_Customers,
        ROUND(Category_Revenue, 2),
        Revenue_Rank
    FROM ranked_categories
    ORDER BY Revenue_Rank;
    """

    result = conn.execute(query)

    print("--- Category Revenue Ranking ---")
    for row in result.fetchall():
        print(row)

    # Query 2: Verify Total Rows and Unique Products

    product_query = """
    SELECT
        COUNT(DISTINCT StockCode),
        COUNT(*)
    FROM sales;
    """

    product_result = conn.execute(product_query).fetchone()

    print("\n--- Product Count Verification ---")
    print("Unique Products:", product_result[0])
    print("Total Rows:", product_result[1])

    # Query 3: Check Case-Sensitive vs Case-Insensitive Product Codes

    comparison_query = """
    SELECT
        COUNT(DISTINCT StockCode) AS Exact_Distinct,
        COUNT(DISTINCT UPPER(StockCode)) AS Case_Insensitive_Distinct
    FROM sales;
    """

    comparison_result = conn.execute(comparison_query).fetchone()

    print("\n--- StockCode Comparison ---")
    print("Exact Distinct:", comparison_result[0])
    print("Case-Insensitive Distinct:", comparison_result[1])