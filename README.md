# Nifty 100 Financial Analytics Dashboard

A responsive, multi-page financial intelligence dashboard built entirely in Python using Streamlit and Plotly. This analytics engine tracks, aggregates, and visualizes market statistics and granular historical trends for Nifty 100 benchmark constituents.

---

## 📂 Repository Structure

The layout follows Streamlit’s native multi-page configuration conventions for automatic sidebar population:

```text
day 23/
│
├── src/
│   └── dashboard/
│       ├── app.py             # Main entry point and layout initialization
│       ├── pages/
│       │   ├── 01_home.py     # Home Screen: Market Overview & KPIs
│       │   └── 02_profile.py  # Company Profile: Dynamic data exploration
│       └── utils/
│           └── db.py          # Cached data layer helper utils
│
└── README.md                  # System overview and implementation guide