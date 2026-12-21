import json
import pandas as pd

yearly_returns = pd.read_csv("input_data/sp500_yearly_returns.csv")
expected_return = yearly_returns["^GSPC"].mean()

data = {
    "yearly_return_rate": float(expected_return)
}

with open("input_data/market_parameters.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)