import json
import pandas as pd

yearly_returns = pd.read_csv("input_data/sp500_yearly_returns.csv")
log_returns = yearly_returns["^GSPC"]

expected_return = log_returns.mean()   
sigma = log_returns.std()              
mu = expected_return + 0.5 * sigma**2  

data = {
    "yearly_return_rate": float(expected_return),
    "mu": float(mu),
    "sigma": float(sigma)
}

with open("input_data/market_parameters.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
