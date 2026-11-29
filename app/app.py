import os

import pandas as pd
import plotly.express as px
import streamlit as st

from chat_interface import render_chat

from databricks import sql
from databricks.sdk.core import Config


# --------------------------------------------------
# Application configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Profitability Intelligence",
    layout="wide",
)

WAREHOUSE_ID = os.environ["DATABRICKS_WAREHOUSE_ID"]
TABLE_NAME = os.environ["FINANCIAL_TABLE"]


# --------------------------------------------------
# Databricks connection
# --------------------------------------------------

@st.cache_data(ttl=300)
def load_data():
    config = Config()

    with sql.connect(
        server_hostname=config.host.split("://")[-1].rstrip("/"),
        http_path=f"/sql/1.0/warehouses/{WAREHOUSE_ID}",
        credentials_provider=lambda: config.authenticate,
    ) as connection:

        with connection.cursor() as cursor:
            cursor.execute(f"""
                SELECT
                    segment,
                    country,
                    product,
                    discount_band,
                    units_sold,
                    gross_sales,
                    discounts,
                    sales,
                    cogs,
                    profit,
                    date,
                    year,
                    year_month
                FROM {TABLE_NAME}
            """)

            df = cursor.fetchall_arrow().to_pandas()

    numeric_columns = [
        "units_sold",
        "gross_sales",
        "discounts",
        "sales",
        "cogs",
        "profit",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column])

    df["date"] = pd.to_datetime(df["date"])

    return df


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("Profitability Intelligence")

st.caption(
    "Databricks-powered financial analytics and "
    "business decision support"
)


# Application navigation
st.sidebar.header("Navigation")

page = st.sidebar.radio(
    "Select view",
    ["Financial Dashboard", "AI Assistant"],
    label_visibility="collapsed",
)

if page == "AI Assistant":
    render_chat()
    st.stop()

try:
    df = load_data()
except Exception as error:
    st.error("Unable to retrieve financial data from Databricks.")
    st.exception(error)
    st.stop()


# --------------------------------------------------
# Interactive filters
# --------------------------------------------------

st.sidebar.header("Business Filters")

filtered = df.copy()

filters = {
    "country": "Country",
    "product": "Product",
    "segment": "Customer Segment",
    "year": "Year",
    "discount_band": "Discount Band",
}

for column, label in filters.items():
    options = sorted(df[column].dropna().unique().tolist())

    selected = st.sidebar.multiselect(
        label,
        options,
        key=column,
    )

    if selected:
        filtered = filtered[
            filtered[column].isin(selected)
        ]

st.sidebar.divider()

st.sidebar.caption(
    f"{len(filtered):,} of {len(df):,} records selected"
)

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()


# --------------------------------------------------
# Financial KPIs
# --------------------------------------------------

revenue = filtered["sales"].sum()
profit = filtered["profit"].sum()
costs = filtered["cogs"].sum()
units = filtered["units_sold"].sum()

margin = (
    100 * profit / revenue
    if revenue != 0
    else 0
)

st.subheader("Executive Overview")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Total Revenue", f"${revenue/1_000_000:,.2f}M")
k2.metric("Total Profit", f"${profit/1_000_000:,.2f}M")
k3.metric("Total Costs", f"${costs/1_000_000:,.2f}M")
k4.metric("Units Sold", f"{units:,.0f}")
k5.metric("Profit Margin", f"{margin:.2f}%")


# --------------------------------------------------
# Monthly trends
# --------------------------------------------------

monthly = (
    filtered.groupby("year_month", as_index=False)
    .agg(
        revenue=("sales", "sum"),
        profit=("profit", "sum"),
    )
    .sort_values("year_month")
)

st.subheader("Financial Performance")

c1, c2 = st.columns(2)

with c1:
    fig = px.line(
        monthly,
        x="year_month",
        y="revenue",
        markers=True,
        title="Monthly Revenue Trend",
        labels={
            "year_month": "Month",
            "revenue": "Revenue ($)",
        },
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.line(
        monthly,
        x="year_month",
        y="profit",
        markers=True,
        title="Monthly Profit Trend",
        labels={
            "year_month": "Month",
            "profit": "Profit ($)",
        },
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# Product and country profitability
# --------------------------------------------------

st.subheader("Profitability Analysis")

products = (
    filtered.groupby("product", as_index=False)
    .agg(
        revenue=("sales", "sum"),
        profit=("profit", "sum"),
    )
    .sort_values("profit", ascending=False)
)

countries = (
    filtered.groupby("country", as_index=False)
    .agg(
        revenue=("sales", "sum"),
        profit=("profit", "sum"),
    )
    .sort_values("profit", ascending=False)
)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        products,
        x="product",
        y="profit",
        color="profit",
        title="Product Profitability",
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        countries,
        x="country",
        y="profit",
        color="profit",
        title="Country Profitability",
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# Customer segmentation and discount analysis
# --------------------------------------------------

segments = (
    filtered.groupby("segment", as_index=False)
    .agg(revenue=("sales", "sum"))
)

discounts = (
    filtered.groupby("discount_band", as_index=False)
    .agg(
        revenue=("sales", "sum"),
        profit=("profit", "sum"),
    )
)

discounts["profit_margin_pct"] = (
    discounts["profit"]
    .div(discounts["revenue"].replace(0, float("nan")))
    .mul(100)
)

c1, c2 = st.columns(2)

with c1:
    fig = px.pie(
        segments,
        names="segment",
        values="revenue",
        hole=0.45,
        title="Revenue by Customer Segment",
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        discounts,
        x="discount_band",
        y="profit_margin_pct",
        color="discount_band",
        title="Profit Margin by Discount Band",
        labels={
            "discount_band": "Discount Band",
            "profit_margin_pct": "Profit Margin (%)",
        },
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# Business insights
# --------------------------------------------------

st.subheader("Business Insights")

best_product = products.iloc[0]
best_country = countries.iloc[0]

c1, c2 = st.columns(2)

with c1:
    st.success(
        f"Most profitable product: "
        f"{best_product['product']} "
        f"(${best_product['profit']:,.2f})"
    )

with c2:
    st.success(
        f"Most profitable market: "
        f"{best_country['country']} "
        f"(${best_country['profit']:,.2f})"
    )

loss_making = filtered[filtered["profit"] < 0]

st.warning(
    f"{len(loss_making)} records have negative profit."
)


# --------------------------------------------------
# Data exploration and export
# --------------------------------------------------

st.subheader("Financial Data Explorer")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True,
)

st.download_button(
    label="Download Filtered Data",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="financial_analysis.csv",
    mime="text/csv",
)

st.divider()

st.caption(
    "Profitability Intelligence | "
    "Databricks · Unity Catalog · Python · Streamlit · Plotly"
)
