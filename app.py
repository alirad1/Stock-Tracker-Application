# main file
# uses yfinance and streamlit

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from stock_data import fetch_multiple_stocks, calculate_metrics_for_all, create_metrics_dataframe
from stock_charts import plot_price_trend, plot_performance_comparison
from stock_list import get_stock_options, extract_ticker

st.set_page_config(page_title="Stock Tracker", page_icon="📈", layout="wide")

# color options
COLOR_OPTIONS = {"Green": "#81c784", "Blue": "#64b5f6", "Red": "#e57373"}

# init color
if 'selected_color' not in st.session_state:
    st.session_state.selected_color = "Green"

# get current color
CURRENT_COLOR = COLOR_OPTIONS[st.session_state.selected_color]

# css for colors
st.markdown(f"""
<style>
    .stMultiSelect [data-baseweb="tag"] {{
        background-color: {CURRENT_COLOR} !important;
    }}
    .stMultiSelect [data-baseweb="tag"] button {{
        color: white !important;
    }}
    button[kind="primary"] {{
        background-color: {CURRENT_COLOR} !important;
        border-color: {CURRENT_COLOR} !important;
    }}
    button[kind="primary"]:hover {{
        background-color: {CURRENT_COLOR} !important;
        border-color: {CURRENT_COLOR} !important;
        opacity: 0.9;
    }}
    div[data-testid="stSuccess"] {{
        background-color: {CURRENT_COLOR} !important;
        border-color: {CURRENT_COLOR} !important;
    }}
    div[data-testid="stSuccess"] > div {{
        color: white !important;
    }}
    div[data-testid="stSuccess"] svg {{
        color: white !important;
    }}
    div[data-baseweb="notification"] {{
        background-color: {CURRENT_COLOR} !important;
        border-color: {CURRENT_COLOR} !important;
    }}
    div[data-baseweb="notification"] > div {{
        color: white !important;
    }}
</style>
""", unsafe_allow_html=True)

# title and color selector
col_title, col_color = st.columns([3, 1])
with col_title:
    st.title("Stock Tracker - Ali Rad")
with col_color:
    st.write("")
    st.write("")
    color_choice = st.selectbox(
        "Color",
        options=list(COLOR_OPTIONS.keys()),
        index=list(COLOR_OPTIONS.keys()).index(st.session_state.selected_color),
        label_visibility="collapsed"
    )
    if color_choice != st.session_state.selected_color:
        st.session_state.selected_color = color_choice
        st.rerun()

# top controls
col1, col2, col3, col4 = st.columns([4, 2, 2, 2])

with col1:
    stock_options = get_stock_options()
    selected_stocks = st.multiselect("Select Stocks",options=stock_options,default=["Apple (AAPL)", "Microsoft (MSFT)", "Tesla (TSLA)"],label_visibility="collapsed",placeholder="Search and select stocks...")

with col2:
    date_range = st.selectbox("Date Range", ["30 days", "90 days", "6 months", "1 year"], index=2, label_visibility="collapsed")

with col3:
    sort_order = st.selectbox("Sort By", ["Ticker Name", "Latest Price", "Total Percent Change"], index=2, label_visibility="collapsed")

with col4:
    analyze_button = st.button("Analyze Stocks", type="primary", use_container_width=True)
