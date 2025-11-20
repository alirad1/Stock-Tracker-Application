# fetch stock data and calc metrics
# uses yfinance

import yfinance as yf
import pandas as pd

def fetch_stock_data(ticker_symbol, start_date, end_date):
    # get data for one ticker
    stock_data = yf.download(ticker_symbol, start=start_date, end=end_date, progress=False)
    if len(stock_data.columns) == 0:
        return None
    return stock_data

def fetch_multiple_stocks(tickers_list, start_date, end_date):
    # get data for multiple tickers
    all_stock_data = yf.download(tickers_list, start=start_date, end=end_date, progress=False)
    return all_stock_data

def get_latest_close_price(df, ticker):
    # get latest close price
    if ('Close', ticker) in df.columns:
        close_col = ('Close', ticker)
    else:
        close_col = 'Close' if 'Close' in df.columns else df.columns[0]
    return float(df[close_col].iloc[-1])

def get_daily_percent_change(df, ticker):
    # calc daily percent change
    if ('Close', ticker) in df.columns:
        close_col = ('Close', ticker)
    else:
        close_col = 'Close' if 'Close' in df.columns else df.columns[0]
    
    last_two = df[close_col].tail(2)
    if len(last_two) >= 2:
        prev = last_two.iloc[0]
        curr = last_two.iloc[1]
        return float(((curr - prev) / prev) * 100)
    return 0.0

def get_total_percent_change(df, ticker):
    # calc total percent change
    if ('Close', ticker) in df.columns:
        close_col = ('Close', ticker)
    else:
        close_col = 'Close' if 'Close' in df.columns else df.columns[0]
    
    first = df[close_col].iloc[0]
    last = df[close_col].iloc[-1]
    return float(((last - first) / first) * 100)

def get_high_low_prices(df, ticker):
    # get high and low prices
    if ('Close', ticker) in df.columns:
        close_col = ('Close', ticker)
    else:
        close_col = 'Close' if 'Close' in df.columns else df.columns[0]
    
    return float(df[close_col].max()), float(df[close_col].min())
