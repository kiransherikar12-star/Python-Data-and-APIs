import io
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from src.analysis import clean_sales_data, create_summary
from src.api_utils import fetch_jsonplaceholder_posts

st.set_page_config(page_title="Python Data & APIs Dashboard", page_icon="📊", layout="wide")
st.title("📊 Python Data & APIs — Sales Analysis Dashboard")
st.write("Upload a CSV file or use the included sample dataset to clean, analyse and visualise data.")

with st.sidebar:
    st.header("Data source")
    source = st.radio("Choose data source", ["Sample dataset", "Upload CSV", "REST API demo"])
    uploaded = None
    if source == "Upload CSV":
        uploaded = st.file_uploader("Upload a CSV file", type=["csv"])

if source == "REST API demo":
    st.subheader("REST API data")
    st.caption("Fetches sample posts from JSONPlaceholder and converts the JSON response into a table.")
    if st.button("Fetch API data"):
        try:
            api_df = fetch_jsonplaceholder_posts()
            st.session_state["api_df"] = api_df
            st.success(f"Fetched {len(api_df)} records successfully.")
        except Exception as exc:
            st.error(f"API request failed: {exc}")
    if "api_df" in st.session_state:
        st.dataframe(st.session_state["api_df"], use_container_width=True)
        st.download_button(
            "Download API data as CSV",
            st.session_state["api_df"].to_csv(index=False).encode("utf-8"),
            file_name="api_posts.csv",
            mime="text/csv",
        )
    st.info("Switch to Sample dataset or Upload CSV to use the sales analysis dashboard.")
    st.stop()

try:
    if source == "Upload CSV":
        if uploaded is None:
            st.info("Upload a CSV file to continue.")
            st.stop()
        raw_df = pd.read_csv(uploaded)
    else:
        raw_df = pd.read_csv("data/sample_sales.csv")
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()

st.subheader("1. Dataset preview")
st.dataframe(raw_df.head(20), use_container_width=True)
c1, c2, c3 = st.columns(3)
c1.metric("Rows", f"{len(raw_df):,}")
c2.metric("Columns", len(raw_df.columns))
c3.metric("Missing values", int(raw_df.isna().sum().sum()))

st.subheader("2. Data cleaning")
st.write("The sample sales workflow removes duplicate rows, standardises column names, converts dates and fills missing text values.")
cleaned_df = clean_sales_data(raw_df)
st.dataframe(cleaned_df.head(20), use_container_width=True)
st.success("Cleaning completed.")
with st.expander("Cleaning summary"):
    st.write({
        "Rows before cleaning": len(raw_df),
        "Rows after cleaning": len(cleaned_df),
        "Missing values after cleaning": int(cleaned_df.isna().sum().sum()),
    })

required = {"product", "quantity", "unit_price", "sales"}
if not required.issubset(cleaned_df.columns):
    st.warning("For sales analysis, your CSV must contain: product, quantity, unit_price and sales. You can still download the cleaned file.")
    st.download_button("Download cleaned CSV", cleaned_df.to_csv(index=False).encode("utf-8"), "cleaned_data.csv", "text/csv")
    st.stop()

summary = create_summary(cleaned_df)
st.subheader("3. Key business insights")
a, b, c = st.columns(3)
a.metric("Total sales", f"₹{summary['total_sales']:,.0f}")
b.metric("Total quantity", f"{summary['total_quantity']:,}")
c.metric("Average order value", f"₹{summary['average_order_value']:,.0f}")

left, right = st.columns(2)
with left:
    st.markdown("**Sales by product**")
    product_sales = cleaned_df.groupby("product", as_index=False)["sales"].sum().sort_values("sales", ascending=False)
    fig, ax = plt.subplots()
    sns.barplot(data=product_sales, x="sales", y="product", ax=ax)
    ax.set_xlabel("Sales (₹)")
    ax.set_ylabel("Product")
    st.pyplot(fig)
    plt.close(fig)

with right:
    st.markdown("**Sales by region**")
    if "region" in cleaned_df.columns:
        region_sales = cleaned_df.groupby("region", as_index=False)["sales"].sum()
        fig, ax = plt.subplots()
        ax.pie(region_sales["sales"], labels=region_sales["region"], autopct="%1.1f%%")
        ax.set_title("Regional sales distribution")
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("Add a region column to see regional analysis.")

st.subheader("4. Summary table")
st.dataframe(product_sales, use_container_width=True)

st.subheader("5. Download reports")
csv_bytes = cleaned_df.to_csv(index=False).encode("utf-8")
st.download_button("Download cleaned dataset (CSV)", csv_bytes, "cleaned_sales_data.csv", "text/csv")

report = [
    "PYTHON DATA & APIs — SALES ANALYSIS REPORT",
    f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
    "",
    f"Total records analysed: {len(cleaned_df)}",
    f"Total sales: ₹{summary['total_sales']:,.2f}",
    f"Total quantity sold: {summary['total_quantity']:,}",
    f"Average order value: ₹{summary['average_order_value']:,.2f}",
    "",
    "SALES BY PRODUCT",
    product_sales.to_string(index=False),
]
st.download_button("Download analysis report (TXT)", "\n".join(report), "sales_analysis_report.txt", "text/plain")
