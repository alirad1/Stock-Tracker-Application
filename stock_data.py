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

def calculate_metrics_for_all(all_stock_data, tickers_list):
    # calc all metrics
    all_metrics = []
    
    for ticker in tickers_list:
        close_col = ('Close', ticker)
        
        if close_col in all_stock_data.columns:
            close_prices = all_stock_data[close_col]
            
            # calc metrics
            latest_price = float(close_prices.iloc[-1])
            
            # daily change
            last_two = close_prices.tail(2)
            if len(last_two) >= 2:
                daily_change = ((last_two.iloc[1] - last_two.iloc[0]) / last_two.iloc[0]) * 100
            else:
                daily_change = 0.0
            
            # total change
            first_close = close_prices.iloc[0]
            last_close = close_prices.iloc[-1]
            total_change = ((last_close - first_close) / first_close) * 100
            
            # high and low
            highest = float(close_prices.max())
            lowest = float(close_prices.min())
            
            # get ticker data
            ticker_columns = [col for col in all_stock_data.columns if col[1] == ticker]
            ticker_data = all_stock_data[ticker_columns].copy()
            ticker_data.columns = [col[0] for col in ticker_columns]
            
            metrics = {'ticker': ticker, 'latest_price': latest_price, 'daily_change': daily_change, 'total_change': total_change, 'highest': highest, 'lowest': lowest, 'data': ticker_data, 'close_prices': close_prices}
            all_metrics.append(metrics)
        else:
            print(f"Warning: Could not find data for {ticker}")
    
    return all_metrics

def create_metrics_dataframe(metrics_list):
    # convert to dataframe
    metrics_for_df = []
    for m in metrics_list:
        metrics_for_df.append({
            'Ticker': m['ticker'],
            'Latest Price ($)': m['latest_price'],
            'Daily Change (%)': m['daily_change'],
            'Total Change (%)': m['total_change'],
            'Highest ($)': m['highest'],
            'Lowest ($)': m['lowest']
        })
    return pd.DataFrame(metrics_for_df)

def analyze_stock(ticker_symbol, start_date, end_date):
    # get data and calc metrics for one ticker
    stock_data = fetch_stock_data(ticker_symbol, start_date, end_date)
    if stock_data is None:
        return None
    
    latest_price = get_latest_close_price(stock_data, ticker_symbol)
    daily_change = get_daily_percent_change(stock_data, ticker_symbol)
    total_change = get_total_percent_change(stock_data, ticker_symbol)
    highest, lowest = get_high_low_prices(stock_data, ticker_symbol)
    
    return {'ticker': ticker_symbol, 'latest_price': latest_price, 'daily_change': daily_change, 'total_change': total_change, 'highest': highest, 'lowest': lowest, 'data': stock_data}