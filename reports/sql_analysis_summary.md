# Retail Business Intelligence
## SQL Analysis Report

### 1. Project Overview

The SQL analysis is part of the AI-Powered Retail Business Intelligence Platform. It uses SQLite to analyze retail sales data and identify business trends, customer behavior, product performance, and revenue patterns.

**Tools and Technologies:**
- SQL
- SQLite
- Python
- Pandas

### 2. Dataset Overview

- **Total records:** 530,104
- **Total columns:** 9
- **Identified customers:** 4,338
- **Database:** SQLite
- **Table:** `sales`

### 3. Key Business Metrics

| Metric | Value |
|---|---:|
| Total Revenue | 10,666,684.54 |
| Total Quantity Sold | 5,588,376 |
| Unique Invoices | 19,960 |
| Unique Products | 3,922 |
| Identified Customers | 4,338 |

### 4. Country-wise Revenue Analysis

The country-wise revenue analysis identifies the countries contributing the most revenue.

| Rank | Country | Revenue |
|---:|---|---:|
| 1 | United Kingdom | 9,025,222.08 |
| 2 | Netherlands | 285,446.34 |
| 3 | EIRE | 283,453.96 |
| 4 | Germany | 228,867.14 |
| 5 | France | 209,715.11 |
| 6 | Australia | 138,521.31 |
| 7 | Spain | 61,577.11 |
| 8 | Switzerland | 57,089.90 |
| 9 | Belgium | 41,196.34 |
| 10 | Sweden | 38,378.33 |

**Key observation:** The United Kingdom accounts for the largest share of recorded revenue among the countries analyzed.

### 5. Product Revenue Analysis

The product revenue analysis identifies the top 10 products based on their total revenue. It helps understand which products contribute the most to overall sales.

| Rank | Stock Code | Product Description | Revenue |
|---:|---|---|---:|
| 1 | DOT | DOTCOM POSTAGE | 206,248.77 |
| 2 | 22423 | REGENCY CAKESTAND 3 TIER | 174,484.74 |
| 3 | 23843 | PAPER CRAFT, LITTLE BIRDIE | 168,469.60 |
| 4 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 104,340.29 |
| 5 | 47566 | PARTY BUNTING | 99,504.33 |
| 6 | 85099B | JUMBO BAG RED RETROSPOT | 94,340.05 |
| 7 | 23166 | MEDIUM CERAMIC TOP STORAGE JAR | 81,700.92 |
| 8 | M | Manual | 78,110.27 |
| 9 | POST | POSTAGE | 78,101.88 |
| 10 | 23084 | RABBIT NIGHT LIGHT | 66,964.99 |

**Key observations:**
- DOTCOM POSTAGE has the highest recorded revenue among the top 10 entries.
- REGENCY CAKESTAND 3 TIER and PAPER CRAFT, LITTLE BIRDIE also contribute substantial revenue.
- Postage and manual entries are included in the results but do not represent ordinary merchandise, so they should be interpreted separately.

### 6. Monthly Revenue Analysis

Monthly revenue analysis helps identify sales trends and changes in revenue over time. It can be used to understand monthly business performance and revenue fluctuations.

| Month | Revenue |
|---|---:|
| December 2010 | 823,746.14 |
| January 2011 | 691,364.56 |
| February 2011 | 523,631.89 |
| March 2011 | 717,639.36 |
| April 2011 | 537,808.62 |
| May 2011 | 770,536.02 |
| June 2011 | 761,739.90 |
| July 2011 | 719,221.19 |
| August 2011 | 759,138.38 |
| September 2011 | 1,058,590.17 |
| October 2011 | 1,154,979.30 |
| November 2011 | 1,509,496.33 |
| December 2011 | 638,792.68 |

**Key observations:**
- November 2011 recorded the highest monthly revenue in the dataset.
- Revenue increased considerably from September through November 2011.
- February 2011 recorded lower revenue than January 2011.
- December 2011 contains only partial-month data, ending on December 9, so it should not be directly compared with complete months.

**Month-over-month revenue growth:**

| Month | Growth (%) |
|---|---:|
| January 2011 | -16.07 |
| February 2011 | -24.26 |
| March 2011 | 37.05 |
| April 2011 | -25.06 |
| May 2011 | 43.27 |
| June 2011 | -1.14 |
| July 2011 | -5.58 |
| August 2011 | 5.55 |
| September 2011 | 39.45 |
| October 2011 | 9.11 |
| November 2011 | 30.69 |

December 2010 has no previous month in the dataset. December 2011 is excluded from direct month-over-month comparisons because it is incomplete.

### 7. Customer Analysis

Customer analysis helps identify high-revenue customers and understand their purchasing behavior. This analysis uses total revenue, quantity purchased, and number of invoices to examine customer performance.

**Top 10 Customers by Revenue**

| Rank | Customer ID | Total Revenue | Quantity Purchased | Total Invoices |
|---:|---:|---:|---:|---:|
| 1 | 14646 | 280,206.02 | 196,915 | 73 |
| 2 | 18102 | 259,657.30 | 64,124 | 60 |
| 3 | 17450 | 194,550.79 | 69,993 | 46 |
| 4 | 16446 | 168,472.50 | 80,997 | 2 |
| 5 | 14911 | 143,825.06 | 80,265 | 201 |
| 6 | 12415 | 124,914.53 | 77,374 | 21 |
| 7 | 14156 | 117,379.63 | 57,885 | 55 |
| 8 | 17511 | 91,062.38 | 64,549 | 31 |
| 9 | 16029 | 81,024.84 | 40,208 | 63 |
| 10 | 12346 | 77,183.60 | 74,215 | 1 |

**Key observations:**
- Customer 14646 has the highest recorded revenue among the identified customers.
- Customer 14911 has the highest number of invoices among the top 10 customers.
- Customer 16446 generated substantial revenue despite having only two invoices.
- Revenue, quantity purchased, and invoice count provide different perspectives on customer purchasing behavior.

### 8. Customer Revenue Categories

Customer revenue categorization divides identified customers into three groups based on their total revenue. The categories are defined using SQL `CASE WHEN` conditions.

**Revenue Categories:**
- **High Value:** Total revenue greater than or equal to 10,000.
- **Medium Value:** Total revenue greater than or equal to 5,000 but less than 10,000.
- **Low Value:** Total revenue less than 5,000.

**Customer Distribution and Revenue Contribution**

| Category | Customers | Total Revenue | Average Revenue | Revenue Contribution |
|---|---:|---:|---:|---:|
| Low Value | 4,063 | 4,109,636.38 | 1,011.48 | 46.12% |
| High Value | 104 | 3,653,544.48 | 35,130.24 | 41.00% |
| Medium Value | 171 | 1,148,227.04 | 6,714.78 | 12.88% |
| **Total** | **4,338** | **8,911,407.90** | — | **100%** |

**Key observations:**
- Low Value customers represent the largest customer group, with 4,063 customers.
- High Value customers contribute 41% of identified-customer revenue despite representing only 2.40% of identified customers.
- Medium Value customers account for 3.94% of identified customers and contribute 12.88% of identified-customer revenue.
- Low Value customers collectively contribute the largest share of identified-customer revenue.

**Business interpretation:** Customer count and revenue contribution provide different perspectives on customer value. These categories can help explore customer retention and engagement opportunities. The thresholds are analytical choices for this project, not predefined industry standards.

### 9. Key Business Insights

Based on the SQL analysis of the retail sales dataset, the following business insights were identified.

**1. Revenue Performance**
- Total recorded revenue is 10,666,684.54.
- November 2011 recorded the highest monthly revenue, at 1,509,496.33.
- Revenue increased from September through November 2011.

**2. Country-wise Performance**
- The United Kingdom generated the highest revenue, at 9,025,222.08.
- The Netherlands, EIRE, Germany, and France were the next four countries by revenue among the top five.

**3. Product Performance**
- DOTCOM POSTAGE recorded the highest revenue among the top 10 product entries.
- REGENCY CAKESTAND 3 TIER and PAPER CRAFT, LITTLE BIRDIE also generated substantial revenue.
- Postage and manual entries should be interpreted separately from ordinary merchandise.

**4. Customer Performance**
- Customer 14646 recorded the highest revenue among the top 10 customers, at 280,206.02.
- Customer 14911 had the highest invoice count among the top 10 customers, with 201 invoices.
- Revenue, quantity, and invoice count reveal different aspects of customer purchasing behavior.

**5. Customer Revenue Segmentation**
- Low Value customers form the largest group, with 4,063 identified customers.
- High Value customers contribute 41% of identified-customer revenue.
- Customer revenue categories provide a way to examine differences in spending patterns.

**Overall observation:** The analysis highlights differences in revenue across countries, products, months, and customer groups. These findings can help guide further investigation into retail sales performance.

### 10. Conclusion

The SQL analysis provided an overview of the retail dataset and helped identify patterns in revenue, product performance, country-wise sales, monthly trends, and customer purchasing behavior.

Using SQL and SQLite, the analysis covered data aggregation, filtering, customer categorization, revenue ranking, and time-based comparisons. CTEs and window functions helped organize complex queries and perform detailed analysis.

The results show differences in revenue contribution across countries, products, months, and customer categories. These findings provide a foundation for further analysis and visualization.

The SQL analysis is one phase of the AI-Powered Retail Business Intelligence Platform. Its results can be used in the next phase to build interactive dashboards and explore business performance visually.