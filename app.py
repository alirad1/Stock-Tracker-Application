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

def get_days(range_str):
    return {"30 days": 30, "90 days": 90, "6 months": 180, "1 year": 365}.get(range_str, 180)


def fmt_date(date_obj):
    return date_obj.strftime("%B %d, %Y")

def get_summary(metrics_list):
    if not metrics_list:
        return "no data"
    
    best = max(metrics_list, key=lambda x: x['total_change'])
    worst = min(metrics_list, key=lambda x: x['total_change'])
    
    if len(metrics_list) == 1:
        return f"over the period {best['ticker']} had {best['total_change']:+.2f}% return"
    
    if best['ticker'] == worst['ticker']:
        if best['total_change'] > 0:
            return f"all positive. {best['ticker']} best with {best['total_change']:+.2f}%"
        else:
            return f"all negative. {best['ticker']} smallest drop with {best['total_change']:+.2f}%"
    
    return f"{best['ticker']} best with {best['total_change']:+.2f}%, {worst['ticker']} {'worst' if worst['total_change'] < 0 else 'lowest'} with {worst['total_change']:+.2f}%"


def sort_df(df, sort_by):
    # sort dataframe
    sort_map = {
        "Ticker Name": "Ticker",
        "Latest Price": "Latest Price ($)",
        "Total Percent Change": "Total Change (%)"
    }
    col = sort_map.get(sort_by, "Total Change (%)")
    ascending = sort_by != "Total Percent Change"
    return df.sort_values(by=col, ascending=ascending).reset_index(drop=True)


def highlight_best(df):
    # highlight best row
    if "Total Change (%)" not in df.columns:
        return df
    
    best_idx = df["Total Change (%)"].idxmax()
    
    def highlight_row(row):
        if row.name == best_idx:
            current_color = COLOR_OPTIONS[st.session_state.selected_color]
            return [f'background-color: {current_color}; font-weight: bold'] * len(row)
        return [''] * len(row)
    
    return df.style.apply(highlight_row, axis=1)


# main logic
has_cache = 'cached_metrics' in st.session_state and 'cached_summary' in st.session_state

if analyze_button:
    if not selected_stocks:
        st.error("need at least one stock")
        st.stop()
    
    # get tickers
    tickers_list = [extract_ticker(stock) for stock in selected_stocks if extract_ticker(stock)]
    
    if not tickers_list:
        st.error("no valid tickers")
        st.stop()
    
    # get dates
    days_back = get_days(date_range)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days_back)
    
    with st.spinner("fetching data..."):
        try:
            # get data
            all_stock_data = fetch_multiple_stocks(tickers_list, start_date, end_date)
            
            if all_stock_data.empty:
                st.error("no data found")
                st.stop()
            
            # calc metrics
            all_metrics = calculate_metrics_for_all(all_stock_data, tickers_list)
            
            if not all_metrics:
                st.error("cant calculate metrics")
                st.stop()
            
            # check failed
            good_ticks = [m['ticker'] for m in all_metrics]
            bad_ticks = [t for t in tickers_list if t not in good_ticks]
            
            if bad_ticks:
                st.warning(f"couldnt get data for: {', '.join(bad_ticks)}")
            
            # cache results
            summary = get_summary(all_metrics)
            metrics_df = create_metrics_dataframe(all_metrics)
            st.session_state.cached_metrics = all_metrics
            st.session_state.cached_summary = summary
            st.session_state.cached_metrics_df = metrics_df
            
            # show metrics
            metrics_df_sorted = sort_df(metrics_df, sort_order)
            st.markdown("<h2 style='text-align: center;'>performance metrics</h2>", unsafe_allow_html=True)
            st.markdown(f"""<div style="background-color: {CURRENT_COLOR}; color: white; padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">{summary}</div>""", unsafe_allow_html=True)
            
            st.markdown("<h3 style='text-align: center;'>metrics table</h3>", unsafe_allow_html=True)
            styled_df = highlight_best(metrics_df_sorted)
            st.dataframe(styled_df, use_container_width=True, hide_index=True)
            color_name = st.session_state.selected_color.lower()
            st.markdown(f"<p style='text-align: center; font-style: italic;'>(best performer highlighted in {color_name})</p>", unsafe_allow_html=True)
            
            # top 3 cards
            sorted_met = sorted(all_metrics, key=lambda x: x['total_change'], reverse=True)
            top_3 = sorted_met[:3]
            
            st.markdown("<h2 style='text-align: center;'>top 3 performers</h2>", unsafe_allow_html=True)
            # center cards
            e1, c1, c2, c3, e2 = st.columns([1, 1, 1, 1, 1])
            
            with c1:
                if len(top_3) > 0:
                    st.subheader(top_3[0]['ticker'])
                    st.metric("Latest Price", f"${top_3[0]['latest_price']:.2f}")
                    st.metric("Daily Change", f"{top_3[0]['daily_change']:+.2f}%", delta=f"{top_3[0]['daily_change']:+.2f}%")
                    st.metric("Total Change", f"{top_3[0]['total_change']:+.2f}%", delta=f"{top_3[0]['total_change']:+.2f}%")
                    st.write(f"**High:** ${top_3[0]['highest']:.2f}")
                    st.write(f"**Low:** ${top_3[0]['lowest']:.2f}")
            
            with c2:
                if len(top_3) > 1:
                    st.subheader(top_3[1]['ticker'])
                    st.metric("Latest Price", f"${top_3[1]['latest_price']:.2f}")
                    st.metric("Daily Change", f"{top_3[1]['daily_change']:+.2f}%", delta=f"{top_3[1]['daily_change']:+.2f}%")
                    st.metric("Total Change", f"{top_3[1]['total_change']:+.2f}%", delta=f"{top_3[1]['total_change']:+.2f}%")
                    st.write(f"**High:** ${top_3[1]['highest']:.2f}")
                    st.write(f"**Low:** ${top_3[1]['lowest']:.2f}")
            
            with c3:
                if len(top_3) > 2:
                    st.subheader(top_3[2]['ticker'])
                    st.metric("Latest Price", f"${top_3[2]['latest_price']:.2f}")
                    st.metric("Daily Change", f"{top_3[2]['daily_change']:+.2f}%", delta=f"{top_3[2]['daily_change']:+.2f}%")
                    st.metric("Total Change", f"{top_3[2]['total_change']:+.2f}%", delta=f"{top_3[2]['total_change']:+.2f}%")
                    st.write(f"**High:** ${top_3[2]['highest']:.2f}")
                    st.write(f"**Low:** ${top_3[2]['lowest']:.2f}")
            
            # charts
            chart1, chart2 = st.columns(2)
            
            with chart1:
                st.markdown("<h3 style='text-align: center;'>price trend</h3>", unsafe_allow_html=True)
                try:
                    fig1 = plot_price_trend(all_metrics)
                    st.pyplot(fig1)
                except Exception as e:
                    st.error(f"error creating chart: {str(e)}")
            
            with chart2:
                st.markdown("<h3 style='text-align: center;'>performance comparison</h3>", unsafe_allow_html=True)
                try:
                    fig2 = plot_performance_comparison(all_metrics)
                    st.pyplot(fig2)
                except Exception as e:
                    st.error(f"error creating chart: {str(e)}")
            
        except Exception as e:
            st.error(f"error: {str(e)}")
            st.success("check tickers and internet")

elif has_cache:
    # show cached results
    all_metrics = st.session_state.cached_metrics
    summary = st.session_state.cached_summary
    metrics_df = st.session_state.cached_metrics_df
    
    # show metrics
    metrics_df_sorted = sort_df(metrics_df, sort_order)
    st.markdown("<h2 style='text-align: center;'>performance metrics</h2>", unsafe_allow_html=True)
    st.markdown(f"""<div style="background-color: {CURRENT_COLOR}; color: white; padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">{summary}</div>""", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>metrics table</h3>", unsafe_allow_html=True)
    styled_df = highlight_best(metrics_df_sorted)
    st.dataframe(styled_df, use_container_width=True, hide_index=True)
    color_name = st.session_state.selected_color.lower()
    st.markdown(f"<p style='text-align: center; font-style: italic;'>(best performer highlighted in {color_name})</p>", unsafe_allow_html=True)
    
    # top 3 cards
    sorted_met = sorted(all_metrics, key=lambda x: x['total_change'], reverse=True)
    top_3 = sorted_met[:3]
    
    st.markdown("<h2 style='text-align: center;'>top 3 performers</h2>", unsafe_allow_html=True)
    # center cards
    e1, c1, c2, c3, e2 = st.columns([1, 1, 1, 1, 1])
    
    with c1:
        if len(top_3) > 0:
            st.subheader(top_3[0]['ticker'])
            st.metric("Latest Price", f"${top_3[0]['latest_price']:.2f}")
            st.metric("Daily Change", f"{top_3[0]['daily_change']:+.2f}%", delta=f"{top_3[0]['daily_change']:+.2f}%")
            st.metric("Total Change", f"{top_3[0]['total_change']:+.2f}%", delta=f"{top_3[0]['total_change']:+.2f}%")
            st.write(f"**High:** ${top_3[0]['highest']:.2f}")
            st.write(f"**Low:** ${top_3[0]['lowest']:.2f}")
    
    with c2:
        if len(top_3) > 1:
            st.subheader(top_3[1]['ticker'])
            st.metric("Latest Price", f"${top_3[1]['latest_price']:.2f}")
            st.metric("Daily Change", f"{top_3[1]['daily_change']:+.2f}%", delta=f"{top_3[1]['daily_change']:+.2f}%")
            st.metric("Total Change", f"{top_3[1]['total_change']:+.2f}%", delta=f"{top_3[1]['total_change']:+.2f}%")
            st.write(f"**High:** ${top_3[1]['highest']:.2f}")
            st.write(f"**Low:** ${top_3[1]['lowest']:.2f}")
    
    with c3:
        if len(top_3) > 2:
            st.subheader(top_3[2]['ticker'])
            st.metric("Latest Price", f"${top_3[2]['latest_price']:.2f}")
            st.metric("Daily Change", f"{top_3[2]['daily_change']:+.2f}%", delta=f"{top_3[2]['daily_change']:+.2f}%")
            st.metric("Total Change", f"{top_3[2]['total_change']:+.2f}%", delta=f"{top_3[2]['total_change']:+.2f}%")
            st.write(f"**High:** ${top_3[2]['highest']:.2f}")
            st.write(f"**Low:** ${top_3[2]['lowest']:.2f}")
    
    # charts
    chart1, chart2 = st.columns(2)
    
    with chart1:
        st.markdown("<h3 style='text-align: center;'>price trend</h3>", unsafe_allow_html=True)
        try:
            fig1 = plot_price_trend(all_metrics)
            st.pyplot(fig1)
        except Exception as e:
            st.error(f"error creating chart: {str(e)}")
    
    with chart2:
        st.markdown("<h3 style='text-align: center;'>performance comparison</h3>", unsafe_allow_html=True)
        try:
            fig2 = plot_performance_comparison(all_metrics)
            st.pyplot(fig2)
        except Exception as e:
            st.error(f"error creating chart: {str(e)}")

else:
    st.markdown("<h2 style='text-align: center;'>performance metrics</h2>", unsafe_allow_html=True)
    st.markdown(f"""<div style="background-color: {CURRENT_COLOR}; color: white; padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;"> venter tickers and click analyze </div>""", unsafe_allow_html=True)
# chart error handling complete
