# list of top stocks
# format: (ticker, company_name)

TOP_STOCKS = [
    ("AAPL", "Apple"),
    ("MSFT", "Microsoft"),
    ("GOOGL", "Alphabet"),
    ("AMZN", "Amazon"),
    ("NVDA", "NVIDIA"),
    ("META", "Meta"),
    ("TSLA", "Tesla"),
    ("BRK.B", "Berkshire Hathaway"),
    ("V", "Visa"),
    ("JNJ", "Johnson & Johnson"),
    ("WMT", "Walmart"),
    ("JPM", "JPMorgan Chase"),
    ("MA", "Mastercard"),
    ("PG", "Procter & Gamble"),
    ("UNH", "UnitedHealth"),
    ("HD", "Home Depot"),
    ("DIS", "Disney"),
    ("BAC", "Bank of America"),
    ("ADBE", "Adobe"),
]

def get_stock_options():
    return [f"{name} ({ticker})" for ticker, name in TOP_STOCKS]

def extract_ticker(selection):
    return None
