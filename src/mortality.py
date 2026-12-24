import numpy as np
import pandas as pd
from src.config import config


def load_qx():
    table = pd.read_csv(config.life_and_mortality.life_table).set_index("age")["qx"]
    start = config.contract.starting_age
    end = config.life_and_mortality.max_age
    return table.loc[start:end].to_numpy()          # ages start, start+1, ..., end


def survival_curve(n_years=None):
    qx = load_qx()
    if n_years is None:
        n_years = config.life_and_mortality.max_age - config.contract.starting_age
    surv = np.ones(n_years + 1)
    surv[1:] = np.cumprod(1.0 - qx[:n_years])
    return surv


def payment_survival(n_years=None):
    if n_years is None:
        n_years = config.life_and_mortality.max_age - config.contract.starting_age
    return survival_curve(n_years)[:n_years]


def draw_death_years(num_paths, n_years=None, seed=None):
    if n_years is None:
        n_years = config.life_and_mortality.max_age - config.contract.starting_age
    seed = config.simulation.seed + 1 if seed is None else seed   # different stream from the market
    surv = survival_curve(n_years)
    cdf = 1.0 - surv[1:]                     # cdf[k] = P(die during year k or earlier)
    u = np.random.default_rng(seed).random(num_paths)
    return np.searchsorted(cdf, u, side="right")


def alive_at_payments(death_years, n_years=None):
    if n_years is None:
        n_years = config.life_and_mortality.max_age - config.contract.starting_age
    t = np.arange(n_years)
    return t[None, :] <= death_years[:, None]

