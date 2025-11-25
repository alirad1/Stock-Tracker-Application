# Stock Performance Dashboard

A web app to track and compare stock performance using Python and Streamlit.

## What it does

- Enter multiple stock tickers (like AAPL, MSFT, TSLA)
- Select a date range (30 days, 90 days, 6 months, or 1 year)
- View performance metrics and charts comparing the stocks

## Technologies

- **yfinance** - Gets stock data from Yahoo Finance
- **pandas** - Processes the data
- **matplotlib** - Creates charts
- **Streamlit** - Web interface






































## Installation

```bash
pip install -r requirements.txt
```

## How to run

```bash
streamlit run app.py
```

Or if that doesn't work:

```bash
python -m streamlit run app.py
```

The app should open in your browser at `http://localhost:8501`

## Features

- Compare multiple stocks at once
- See latest prices, daily changes, and total percent change
- View price trends over time
- See which stock performed best (highlighted in green)
- Sortable metrics table
