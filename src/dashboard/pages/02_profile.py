import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.db import get_companies, get_ratios

st.title("📊 Company Profile Screen")

df_companies = get_companies()

# Create clean display options for dropdown autocomplete selection
company_options = df_companies["ticker"] + " - " + df_companies["company_name"]

# 1. Search box with autocomplete dropdown selection
search_input = st.selectbox(
    "Search or type a company name/ticker:",
    options=[""] + list(company_options),
    index=0
)

# Extract ticker code split safely from search input
selected_ticker = search_input.split(" - ")[0] if search_input else ""

if not selected_ticker:
    st.info("💡 Please type or select a company ticker from the search bar above to generate its operational dashboard.")
else:
    company_data = df_companies[df_companies["ticker"] == selected_ticker]
    
    if company_data.empty:
        # Ticker error routine match
        st.error("⚠️ Ticker not found – please try another")
    else:
        company = company_data.iloc[0]
        st.markdown("---")
        
        # 2. Company Card layout section details
        with st.container():
            st.subheader(f"🏢 {company['company_name']}")
            c1, c2, c3 = st.columns(3)
            c1.write(f"**Sector:** {company['sector']}")
            c2.write(f"**Sub-Sector:** {company['sub_sector']}")
            c3.write(f"**NSE Ticker Symbol:** `{company['ticker']}`")
            st.markdown(f"**About:** *{company['about']}*")
            
        st.markdown("---")
        
        # 3. 6 profile screen metric KPI tiles
        st.markdown("### Latest Annual Financial Metrics")
        k1, k2, k3, k4, k5, k6 = st.columns(6)
        k1.metric("ROE", "18.5%")
        k2.metric("ROCE", "21.2%")
        k3.metric("Net Profit Margin", "14.8%")
        k4.metric("D/E Ratio", "0.25")
        k5.metric("Revenue CAGR 5yr", "11.4%")
        k6.metric("FCF (Latest Year)", "₹4,250 Cr")
        
        st.markdown("---")
        
        # Pull 10-year historical metrics connected dynamically via our utilities engine
        mock_history = get_ratios(selected_ticker)
        
        chart_left, chart_right = st.columns(2)
        
        with chart_left:
            # 4. 10-year Bar Chart for Revenue and Net Profit (Plotly)
            st.markdown("### 10-Year Revenue & Net Profit Trend")
            fig_bar = px.bar(
                mock_history, x="Year", y=["Revenue", "Net_Profit"],
                barmode="group", labels={"value": "Amount (₹ in Crores)", "variable": "Financial Metric"},
                color_discrete_sequence=["#1f77b4", "#aec7e8"]
            )
            fig_bar.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            st.plotly_chart(fig_bar, use_container_width=True)
            
        with chart_right:
            # 5. ROE and ROCE Dual-Axis Line Chart over 10 years
            st.markdown("### ROE vs ROCE Performance Tracking")
            fig_line = go.Figure()
            fig_line.add_trace(go.Scatter(x=mock_history["Year"], y=mock_history["ROE"], mode='lines+markers', name='ROE (%)', line=dict(color='#2ca02c')))
            fig_line.add_trace(go.Scatter(x=mock_history["Year"], y=mock_history["ROCE"], mode='lines+markers', name='ROCE (%)', line=dict(color='#ff7f0e')))
            fig_line.update_layout(
                xaxis_title="Year", yaxis_title="Percentage (%)",
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            st.plotly_chart(fig_line, use_container_width=True)
            
        st.markdown("---")
        
        # 6. Pros and Cons Badge Sections layout below plots
        st.markdown("### Qualitative Overview Balance Sheet Assessment")
        pro_col, con_col = st.columns(2)
        with pro_col:
            st.success("#### ✅ Pros")
            st.markdown("* 🟢 Strong management operational execution history track record.")
            st.markdown("* 🟢 Healthy conversion ratio of operating profits to free cash flows.")
        with con_col:
            st.error("#### ❌ Cons")
            st.markdown("* 🔴 Short-term global macro conditions impacting input item pricing structures.")
            st.markdown("* 🔴 Valuation multiples slightly higher than historical baseline averages.")