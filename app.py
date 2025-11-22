# main file
# uses yfinance and streamlit

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from stock_data import fetch_multiple_stocks, calculate_metrics_for_all, create_metrics_dataframe
from stock_charts import plot_price_trend, plot_performance_comparison
from stock_list import get_stock_options, extract_ticker

st.set_page_config(page_title="Stock Tracker", page_icon="📈", layout="wide")
