import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="E-Commerce Sales Analyzer")

@st.cache_data
def load_data():
    df = pd.read_csv("data/ecommerce_sales.csv", parse_dates=["Date"])
    return df

df = load_data()
st.title("📊 E-Commerce Sales Analyzer Dashboard")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Sales Overview", "Product Performance", "Regional Insights", "Customer Segmentation", "Trend Analysis"])

with tab1:
    st.header("Sales Overview")
    total_sales = df["Revenue"].sum()
    total_orders = df["Order ID"].nunique()
    avg_order_value = total_sales / total_orders if total_orders else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Sales", f"${total_sales:,.2f}")
    col2.metric("Total Orders", total_orders)
    col3.metric("Avg. Order Value", f"${avg_order_value:,.2f}")

with tab2:
    st.header("Product Performance")
    prod_perf = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).reset_index()
    fig = px.bar(prod_perf, x="Product", y="Revenue", title="Revenue by Product")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.header("Regional Insights")
    region_perf = df.groupby("City")["Revenue"].sum().sort_values(ascending=False).reset_index()
    fig = px.bar(region_perf, x="City", y="Revenue", title="Revenue by City")
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.header("Customer Segmentation")
    cust_seg = df.groupby("Customer Type")["Revenue"].sum().reset_index()
    fig = px.pie(cust_seg, names="Customer Type", values="Revenue", title="Revenue by Customer Type")
    st.plotly_chart(fig, use_container_width=True)

with tab5:
    st.header("Trend Analysis")
    trend = df.groupby("Date")["Revenue"].sum().reset_index()
    fig = px.line(trend, x="Date", y="Revenue", title="Revenue Over Time")
    st.plotly_chart(fig, use_container_width=True)