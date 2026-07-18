import streamlit as st
import pandas as pd

# -------------------------------------------------------------
# SHARED DATA LOADER UTILITIES
# -------------------------------------------------------------

@st.cache_data(ttl=600)
def get_companies():
    """Returns a dataframe of Nifty 100 sample companies."""
    return pd.DataFrame({
        "ticker": ["RELIANCE", "TCS", "INFY", "HDFCBANK"],
        "company_name": ["Reliance Industries Ltd.", "Tata Consultancy Services Ltd.", "Infosys Ltd.", "HDFC Bank Ltd."],
        "sector": ["Energy", "Technology", "Technology", "Financial Services"],
        "sub_sector": ["Oil & Gas", "IT Services", "IT Services", "Banking"],
        "about": [
            "Reliance Industries Limited is an Indian multinational conglomerate headquartered in Mumbai, engaged in energy, petrochemicals, natural gas, retail, telecommunications, mass media, and textiles.",
            "Tata Consultancy Services Limited is an Indian multinational information technology services and consulting company headquartered in Mumbai.",
            "Infosys Limited is an Indian multinational information technology company that provides business consulting, information technology and outsourcing services.",
            "HDFC Bank Limited is an Indian banking and financial services company headquartered in Mumbai. It is India's largest private sector bank by assets."
        ]
    })

@st.cache_data(ttl=600)
def get_sectors():
    """Returns calculated unique sectors and their company counts for the donut chart."""
    df = get_companies()
    sector_counts = df['sector'].value_counts().reset_index()
    sector_counts.columns = ['Sector', 'Company Count']
    return sector_counts

@st.cache_data(ttl=600)
def get_ratios(ticker: str, year: int = None):
    """Returns mock 10-year historical metrics for charts based on the selected ticker."""
    years = list(range(2015, 2025))
    
    # Adjust base multipliers slightly per ticker to show dynamic chart changes
    multiplier = 1.2 if ticker == "RELIANCE" else (1.5 if ticker == "TCS" else 1.0)
    
    return pd.DataFrame({
        "Year": years,
        "Revenue": [int((100 + i*15 + (i**1.2)*2) * multiplier) for i in range(10)],
        "Net_Profit": [int((10 + i*2.5 + i*0.8) * multiplier) for i in range(10)],
        "ROE": [round(14 + (i % 3) * 1.5 * multiplier, 2) for i in range(10)],
        "ROCE": [round(17 + (i % 2) * 2.1 * multiplier, 2) for i in range(10)]
    })