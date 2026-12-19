
import sys
from pathlib import Path

import streamlit as st

# Allow importing existing analytics functions
BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR / "src" / "genai"))

from retail_analytics import (
    get_total_revenue,
    get_total_quantity,
    get_total_invoices,
    get_total_customers,
    get_average_order_value,
    get_repeat_customer_rate,
    get_top_country,
    get_top_product,
)

# Page configuration
st.set_page_config(
    page_title="Retail Business Intelligence",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Retail Business Intelligence Dashboard")
st.caption("Sales, Products and Customer Performance | 2010–2011")

st.divider()

# KPI section
st.subheader("Business Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Revenue",
    f"£{get_total_revenue():,.2f}"
)

col2.metric(
    "Total Quantity Sold",
    f"{get_total_quantity():,}"
)

col3.metric(
    "Total Invoices",
    f"{get_total_invoices():,}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Total Customers",
    f"{get_total_customers():,}"
)

col5.metric(
    "Average Order Value",
    f"£{get_average_order_value():,.2f}"
)

col6.metric(
    "Repeat Customer Rate",
    f"{get_repeat_customer_rate():.2f}%"
)

st.divider()

# Top business insights
st.subheader("Key Business Insights")

top_country = get_top_country()
top_product = get_top_product()

col1, col2 = st.columns(2)

col1.write("**Highest Revenue Country**")
col1.success(
    f"{top_country.index[0]} — £{top_country.iloc[0]:,.2f}"
)

col2.write("**Highest Revenue Product**")
col2.success(
    f"{top_product.index[0][1]} — £{top_product.iloc[0]:,.2f}"
)

st.divider()

# Existing visualizations
st.subheader("Sales and Customer Visualizations")

chart_files = {
    "Monthly Revenue": "monthly_revenue.png",
    "Top 10 Countries by Revenue": "top_10_countries_revenue.png",
    "Top 10 Products by Revenue": "top_10_products_revenue.png",
    "Customer Segments": "customer_segments.png",
}

for title, filename in chart_files.items():
    chart_path = BASE_DIR / "visualizations" / filename

    st.write(f"**{title}**")

    if chart_path.exists():
        st.image(str(chart_path), width="stretch")
    else:
        st.warning(f"Chart not found: {filename}")

st.divider()

st.caption("AI Retail Business Intelligence | Built with Python and Streamlit")
