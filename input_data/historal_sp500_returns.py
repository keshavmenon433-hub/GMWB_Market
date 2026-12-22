import yfinance as yf
import pandas as pd
import numpy as np

data = yf.download("^GSPC", start = "1975-01-01", end = "2026-01-01", auto_adjust = False)
yearly_close = data["Close"].resample("YE").last()
annual_returns = np.log(yearly_close/yearly_close.shift(1)).dropna()
annual_returns.to_csv("input_data/sp500_yearly_returns.csv", index = False)

