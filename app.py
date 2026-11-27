from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "business_sales.csv"

st.set_page_config(page_title="Business KPI Dashboard", page_icon="📊", layout="wide")
st.title("📊 Business KPI Dashboard")
st.caption("Interactive overview of sales, profit, orders, products, and regions.")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA, parse_dates=["order_date"])
    return data

df = load_data()

st.sidebar.header("Dashboard Filters")
min_date, max_date = df["order_date"].min().date(), df["order_date"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
regions = st.sidebar.multiselect("Region", sorted(df["region"].unique()),
                                 default=sorted(df["region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["category"].unique()),
                                    default=sorted(df["category"].unique()))
channels = st.sidebar.multiselect("Sales channel", sorted(df["sales_channel"].unique()),
                                   default=sorted(df["sales_channel"].unique()))

filtered = df.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    filtered = filtered[filtered["order_date"].between(start, end + pd.Timedelta(days=1) - pd.Timedelta(seconds=1))]
filtered = filtered[
    filtered["region"].isin(regions) &
    filtered["category"].isin(categories) &
    filtered["sales_channel"].isin(channels)
]

if filtered.empty:
    st.warning("No records match the selected filters. Please adjust the filters.")
    st.stop()

revenue = filtered["sales"].sum()
profit = filtered["profit"].sum()
orders = filtered["order_id"].nunique()
units = filtered["quantity"].sum()
aov = revenue / orders if orders else 0
margin = (profit / revenue * 100) if revenue else 0

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Revenue", f"${revenue:,.2f}")
c2.metric("Total Profit", f"${profit:,.2f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Average Order Value", f"${aov:,.2f}")
c5.metric("Profit Margin", f"{margin:.1f}%")

st.divider()
left, right = st.columns(2)
with left:
    monthly = filtered.set_index("order_date").resample("MS").agg(
        Revenue=("sales", "sum"), Profit=("profit", "sum")).reset_index()
    fig = px.line(monthly, x="order_date", y=["Revenue", "Profit"],
                  markers=True, title="Monthly Revenue and Profit")
    fig.update_layout(xaxis_title="Month", yaxis_title="Amount ($)", legend_title="")
    st.plotly_chart(fig, use_container_width=True)

with right:
    category_sales = filtered.groupby("category", as_index=False)["sales"].sum().sort_values("sales", ascending=False)
    fig = px.bar(category_sales, x="category", y="sales", color="category",
                 title="Revenue by Product Category", text_auto=".2s")
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    region_sales = filtered.groupby("region", as_index=False).agg(
        Revenue=("sales", "sum"), Profit=("profit", "sum"))
    fig = px.bar(region_sales, x="region", y="Revenue", color="region",
                 title="Revenue by Region", text_auto=".2s")
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)

with right:
    channel = filtered.groupby("sales_channel", as_index=False)["sales"].sum()
    fig = px.pie(channel, names="sales_channel", values="sales",
                 title="Revenue Share by Sales Channel", hole=.45)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Top 10 Products by Revenue")
top_products = (filtered.groupby("product", as_index=False)
                .agg(Revenue=("sales", "sum"), Profit=("profit", "sum"), Units=("quantity", "sum"))
                .sort_values("Revenue", ascending=False).head(10))
st.dataframe(top_products.style.format({"Revenue": "${:,.2f}", "Profit": "${:,.2f}"}),
             use_container_width=True, hide_index=True)

st.subheader("Filtered Sales Data")
st.dataframe(filtered.sort_values("order_date", ascending=False),
             use_container_width=True, hide_index=True)
csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download filtered data (CSV)", data=csv,
                   file_name="filtered_business_sales.csv", mime="text/csv")

st.caption("Demo dashboard using synthetic sample data. Replace the CSV with authorized business data for real reporting.")
