import runpy
from src.config import config

for model in ("RF", "RW"):
    for s in (0.15, 0.20, 0.25, 0.30):
        config.simulation.model_type = model
        config.simulation.market_volatility = s
        runpy.run_module("src.run_baseline", run_name="__main__")