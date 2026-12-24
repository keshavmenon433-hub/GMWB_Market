import numpy as np
from src.config import config

def sim_years():
    num_years = config.life_and_mortality.max_age - config.contract.starting_age
    return num_years

def random_nums():
    num_paths = config.simulation.num_paths
    num_years = sim_years()
    seed = config.simulation.seed
    randoms = np.random.default_rng(seed).standard_normal(num_paths, num_years)
    return randoms

def years_returns(drift, sigma, Z):
    return np.exp((drift - 0.5 * sigma**2) + sigma * Z) - 1.0

def choose_drift(model_type):
    if model_type == "RW" :
        return config.simulation.real_world_rate
    elif model_type == "RF" :
        return config.simulation.risk_free_rate
    print("Not a valid model")

def market_sim(model_type):
    vector = random_nums()
    final_returns = years_returns(choose_drift(model_type), config.simulation.market_volatility, vector)
    return final_returns

