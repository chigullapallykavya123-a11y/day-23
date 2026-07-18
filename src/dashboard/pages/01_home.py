import streamlit as st
import pandas as pd
import plotly.express as px
from utils.db import get_companies, get_sectors

st.title("🏠 Home Screen - Market Overview")

# 1. Year selector (2019 to 2024) in the sidebar
st.sidebar.header("Navigation Filters")
selected_year = st.sidebar.selectbox("Select Year", list(range(2024, 2018, -1)))
st.caption(f"Displaying consolidated metrics for Financial Year: **{selected_year}**")

# Get live metrics from db utility layer
df_companies = get_companies()
total_companies_count = len(df_companies)

# 2. 6 Summary KPI Tiles at the top
st.markdown("### Key Performance Indicators")
kpi1, kpi2, kpi3, kpi4, kpi5, kpi6 = st.columns(6)
kpi1.metric(label="Average ROE", value="16.4%", delta="1.2%")
kpi2.metric(label="Median P/E", value="24.5", delta="-0.8")
kpi3.metric(label="Median D/E", value="0.42", delta="0.01")
kpi4.metric(label="Total Companies", value=str(total_companies_count))
kpi5.metric(label="Median Rev CAGR 5yr", value="12.8%")
kpi6.metric(label="Debt-Free Companies", value="28")

st.markdown("---")

col_left, col_right = st.columns([1, 1])

with col_left:
    # 3. Sector Breakdown Donut Chart using Plotly
    st.markdown("### Sector Breakdown")
    sector_counts = get_sectors()
    
    fig = px.pie(
        sector_counts, 
        values='Company Count', 
        names='Sector', 
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Safe
    )
    fig.update_layout(margin=dict(t=20, b=20, l=20, r=20))
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    # 4. Top-5 Companies Table by Quality Score
    st.markdown("### Top-5 Companies by Composite Quality Score")
    top_5_mock = pd.DataFrame({
        "Ticker": ["TCS", "INFY", "RELIANCE", "HDFCBANK"],
        "Company Name": ["Tata Consultancy Services Ltd.", "Infosys Ltd.", "Reliance Industries Ltd.", "HDFC Bank Ltd."],
        "Composite Quality Score": [94, 89, 85, 82]
    }).sort_values(by="Composite Quality Score", ascending=False)
    
    st.dataframe(top_5_mock, hide_index=True, use_container_width=True)