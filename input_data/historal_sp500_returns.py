import pandas as pd
import numpy as np

data = pd.read_csv("input_data/sp500_with_dividends.csv", index_col = "Year")
yearly_close = data["S&P 500 value with dividends"]
annual_returns = np.log(yearly_close/yearly_close.shift(1)).dropna()
annual_returns.rename("^GSPC").to_csv("input_data/sp500_yearly_returns.csv", index = False)
