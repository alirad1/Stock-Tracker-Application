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
