import streamlit as st
import plotly.express as px
import pandas as pd

from src.etl import load_sales, load_inventory, monthly_summary, export_excel_report
from src.analytics import kpi_cards, top_products, customer_segments, ai_style_insights
from src.forecast import forecast_monthly_revenue

st.set_page_config(page_title="InsightIQ BI Dashboard", layout="wide")
st.title("InsightIQ — Retail Business Intelligence & Data Analytics Platform")
st.caption("Executive KPIs, sales analytics, customer segmentation, inventory alerts, and revenue forecasting.")

@st.cache_data
def get_data():
    return load_sales(), load_inventory()

sales, inventory = get_data()

with st.sidebar:
    st.header("Filters")
    regions = st.multiselect("Region", sorted(sales["region"].unique()), default=sorted(sales["region"].unique()))
    categories = st.multiselect("Category", sorted(sales["category"].unique()), default=sorted(sales["category"].unique()))
    channels = st.multiselect("Channel", sorted(sales["channel"].unique()), default=sorted(sales["channel"].unique()))
    date_range = st.date_input("Date Range", [sales["order_date"].min(), sales["order_date"].max()])

filtered = sales[
    sales["region"].isin(regions)
    & sales["category"].isin(categories)
    & sales["channel"].isin(channels)
]
if len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[(filtered["order_date"] >= start) & (filtered["order_date"] <= end)]

kpis = kpi_cards(filtered)
cols = st.columns(5)
cols[0].metric("Revenue", f"${kpis['Revenue']:,.0f}")
cols[1].metric("Profit", f"${kpis['Profit']:,.0f}")
cols[2].metric("Orders", f"{kpis['Orders']:,}")
cols[3].metric("Customers", f"{kpis['Customers']:,}")
cols[4].metric("Margin", f"{kpis['Profit Margin']:.1%}")

st.divider()

monthly = monthly_summary(filtered)
left, right = st.columns(2)
with left:
    st.subheader("Monthly Revenue Trend")
    st.plotly_chart(px.line(monthly, x="month", y="revenue", markers=True), use_container_width=True)
with right:
    st.subheader("Profit by Region")
    region_profit = filtered.groupby("region", as_index=False)["profit"].sum().sort_values("profit", ascending=False)
    st.plotly_chart(px.bar(region_profit, x="region", y="profit"), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Revenue by Category")
    cat = filtered.groupby("category", as_index=False)["revenue"].sum()
    st.plotly_chart(px.pie(cat, names="category", values="revenue", hole=0.45), use_container_width=True)
with right:
    st.subheader("Top Products")
    st.dataframe(top_products(filtered), use_container_width=True)

st.subheader("AI-Style Business Insights")
for insight in ai_style_insights(filtered):
    st.info(insight)

st.subheader("Revenue Forecast")
forecast = forecast_monthly_revenue(monthly, periods=3) if len(monthly) > 3 else pd.DataFrame()
if not forecast.empty:
    st.dataframe(forecast, use_container_width=True)
    forecast_plot = pd.concat([
        monthly[["month", "revenue"]].rename(columns={"revenue": "value"}).assign(type="Actual"),
        forecast.rename(columns={"forecast_revenue": "value"}).assign(type="Forecast")
    ])
    st.plotly_chart(px.line(forecast_plot, x="month", y="value", color="type", markers=True), use_container_width=True)

st.subheader("Customer Segmentation")
segments = customer_segments(filtered)
segment_counts = segments["segment"].value_counts().reset_index()
segment_counts.columns = ["segment", "customers"]
st.plotly_chart(px.bar(segment_counts, x="segment", y="customers"), use_container_width=True)

st.subheader("Inventory Alerts")
inv = inventory.copy()
inv["status"] = inv.apply(lambda r: "Low Stock" if r["stock"] <= r["reorder_level"] else "Healthy", axis=1)
st.dataframe(inv.sort_values(["status", "stock"]), use_container_width=True)

if st.button("Generate Excel Executive Report"):
    path = export_excel_report()
    st.success(f"Report generated: {path}")
