# create charts with matplotlib
# returns figure objects

import matplotlib.pyplot as plt
import pandas as pd

def get_close_column(df, ticker):
    # get close column
    if ('Close', ticker) in df.columns:
        return df[('Close', ticker)]
    elif 'Close' in df.columns:
        return df['Close']
    else:
        return df.iloc[:, 0]


def plot_price_trend(metrics_list):
    # line chart for price over time
    fig, ax = plt.subplots(figsize=(12, 7))
    
    colors = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray']
    
    for i, metrics in enumerate(metrics_list):
        ticker = metrics['ticker']
        
        if 'close_prices' in metrics:
            close_prices = metrics['close_prices']
        else:
            close_prices = metrics['data']['Close']
        
        color = colors[i % len(colors)]
        ax.plot(close_prices.index, close_prices.values, 
                linewidth=2, label=ticker, color=color, marker='o', markersize=3, alpha=0.8)
    
    ax.set_title('stock price comparison', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Closing Price ($)', fontsize=12)
    ax.legend(loc='best', fontsize=10)
    ax.grid(True, alpha=0.3, linestyle='--')
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
    plt.tight_layout()
    
    return fig


def plot_performance_comparison(metrics_list):
    # bar chart for total percent change
    tickers = [m['ticker'] for m in metrics_list]
    total_changes = [m['total_change'] for m in metrics_list]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['green' if x >= 0 else 'red' for x in total_changes]
    ax.bar(tickers, total_changes, color=colors, alpha=0.7, edgecolor='black', linewidth=1.2)
    
    # Add value labels
    for i, (ticker, change) in enumerate(zip(tickers, total_changes)):
        ax.text(i, change + (0.5 if change >= 0 else -1.5), 
                f'{change:+.2f}%', 
                ha='center', va='bottom' if change >= 0 else 'top',
                fontsize=10, fontweight='bold')
    
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    ax.set_title('total percent change comparison', fontsize=14, fontweight='bold')
    ax.set_xlabel('stock ticker', fontsize=12)
    ax.set_ylabel('total percent change (%)', fontsize=12)
    ax.grid(True, alpha=0.3, linestyle='--', axis='y')
    plt.tight_layout()
    
    return fig


def plot_daily_change(df, ticker):
    # bar chart for daily percent changes
    close_prices = get_close_column(df, ticker)
    daily_pct_change = close_prices.pct_change() * 100
    daily_pct_change = daily_pct_change.dropna()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['green' if x >= 0 else 'red' for x in daily_pct_change.values]
    ax.bar(daily_pct_change.index, daily_pct_change.values, 
           color=colors, alpha=0.7, label=f'{ticker} Daily Change')
    
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    ax.set_title(f'{ticker} - Daily Percent Change', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Daily Percent Change (%)', fontsize=12)
    ax.legend(loc='best', fontsize=10)
    ax.grid(True, alpha=0.3, linestyle='--', axis='y')
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
    plt.tight_layout()
    
    return fig


def plot_single_stock_price(df, ticker):
    # line chart for one stock
    close_prices = get_close_column(df, ticker)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(close_prices.index, close_prices.values, 
            linewidth=2, label=f'{ticker} Closing Price', color='blue')
    
    ax.set_title(f'{ticker} - Closing Price Over Time', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Closing Price ($)', fontsize=12)
    ax.legend(loc='best', fontsize=10)
    ax.grid(True, alpha=0.3, linestyle='--')
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
    plt.tight_layout()
    
    return fig