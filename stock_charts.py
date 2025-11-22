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
