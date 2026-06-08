import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Sales Performance Dashboard", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv(Path("data/SampleSuperstore.csv"))
    df.columns = df.columns.str.strip()
    return df

df = load_data()

st.title("📊 Sales Performance Dashboard")
st.caption("Interactive sales analytics dashboard for business insights")

st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

segments = st.sidebar.multiselect(
    "Select Segment",
    options=sorted(df["Segment"].dropna().unique()),
    default=sorted(df["Segment"].dropna().unique())
)

filtered = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Segment"].isin(segments))
]

total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
total_rows = len(filtered)
avg_sales = filtered["Sales"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${total_sales:,.0f}")
c2.metric("Total Profit", f"${total_profit:,.0f}")
c3.metric("Total Orders", f"{total_rows}")
c4.metric("Average Order Value", f"${avg_sales:,.0f}")

st.divider()

left, right = st.columns(2)

with left:
    region_sales = filtered.groupby("Region", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    fig1 = px.bar(region_sales, x="Region", y="Sales", title="Sales by Region", color="Region")
    st.plotly_chart(fig1, use_container_width=True)

with right:
    seg_profit = filtered.groupby("Segment", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
    fig2 = px.pie(seg_profit, names="Segment", values="Profit", title="Profit Share by Segment")
    st.plotly_chart(fig2, use_container_width=True)

left2, right2 = st.columns(2)

with left2:
    cat_profit = filtered.groupby("Category", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
    fig3 = px.bar(cat_profit, x="Category", y="Profit", title="Profit by Category", color="Category")
    st.plotly_chart(fig3, use_container_width=True)

with right2:
    top_sub = filtered.groupby("Sub-Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False).head(10)
    fig4 = px.bar(top_sub, x="Sales", y="Sub-Category", orientation="h", title="Top 10 Sub-Categories by Sales")
    st.plotly_chart(fig4, use_container_width=True)

st.subheader("Sales vs Profit")
fig5 = px.scatter(filtered, x="Sales", y="Profit", color="Region", title="Sales vs Profit Relationship")
st.plotly_chart(fig5, use_container_width=True)

st.divider()

st.subheader("Filtered Data")
st.dataframe(filtered, use_container_width=True)

st.subheader("Key Insights")
top_region = region_sales.iloc[0]["Region"] if not region_sales.empty else "N/A"
top_category = cat_profit.iloc[0]["Category"] if not cat_profit.empty else "N/A"
top_subcat = top_sub.iloc[0]["Sub-Category"] if not top_sub.empty else "N/A"

st.write(f"- Highest sales region: **{top_region}**")
st.write(f"- Highest profit category: **{top_category}**")
st.write(f"- Best-performing sub-category: **{top_subcat}**")