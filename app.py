import streamlit as st
import pandas as pd

st.set_page_config(page_title="InsightIQ", layout="wide")

st.title("InsightIQ | Retail Sales Dashboard")
st.caption("Sales Analytics Project by Manjot Kaur")

file = st.file_uploader("Upload Cleaned Sales Dataset", type="csv")

if file is None:
    st.info("Upload Cleaned_Sales.csv to explore the dashboard.")
    st.stop()

df = pd.read_csv(file)

region = st.sidebar.multiselect(
    "Select Region", df["Region"].dropna().unique()
)

category = st.sidebar.multiselect(
    "Select Category", df["Category"].dropna().unique()
)

if region:
    df = df[df["Region"].isin(region)]

if category:
    df = df[df["Category"].isin(category)]

a, b, c, d = st.columns(4)

a.metric("Total Revenue", f"£{df['Revenue'].sum():,.2f}")
b.metric("Total Orders", df["InvoiceNo"].nunique())
c.metric("Total Customers", df["CustomerID"].nunique())
d.metric("Units Sold", f"{df['Quantity'].sum():,}")

st.subheader("Monthly Revenue Trend")
st.line_chart(df.groupby("Month")["Revenue"].sum())

left, right = st.columns(2)

with left:
    st.subheader("Category-wise Revenue")
    st.bar_chart(df.groupby("Category")["Revenue"].sum())

with right:
    st.subheader("Region-wise Revenue")
    st.bar_chart(df.groupby("Region")["Revenue"].sum())

st.caption("Developed by Manjot Kaur | InsightIQ")
