import numpy as np, pandas as pd, os
from src.config import config
from src.sim_market import market_sim
from src.GMWB import run_GMWB
from src.mortality import payment_survival, draw_death_years, alive_at_payments

os.makedirs(config.stats.results_directory, exist_ok=True)
model = config.simulation.model_type
sigma = config.simulation.market_volatility
tag = f"{model}_sigma{sigma}"

R = market_sim(model)
n_paths, n_years = R.shape


fund = np.zeros((n_paths, n_years))
insurer = np.zeros((n_paths, n_years))
for i in range(n_paths):
    f, bb, w, fee, cost = run_GMWB(R[i])
    fund[i] = f
    insurer[i] = cost

def tail(x, conf):
    var = np.quantile(x, conf)
    return var, x[x >= var].mean()

paid = insurer > 1e-9
depleted = paid.any(axis=1)
first_pay = np.where(depleted, paid.argmax(axis=1), -1)
total_insurer = insurer.sum(axis=1)

r = config.simulation.risk_free_rate
disc = np.exp(-r * np.arange(n_years))
surv = payment_survival()
pv_cost = insurer @ (disc * surv) 
death = draw_death_years(n_paths)
pv_cost_life = (insurer * alive_at_payments(death)) @ disc

ruin_before_death = depleted & (death >= first_pay)

var_m, tvar_m = tail(pv_cost, config.stats.var_conf)
var_l, tvar_l = tail(pv_cost_life, config.stats.var_conf)

mean_cost = pv_cost.mean()
se = pv_cost.std(ddof=1) / np.sqrt(n_paths)

summary = {
    "model": model,
    "sigma": sigma,
    "mean_cost": mean_cost,
    "se": se,
    "ci_low": mean_cost - 1.96 * se,
    "ci_high": mean_cost + 1.96 * se,
    "mean_cost_life": pv_cost_life.mean(),
    "depletion_before_death": ruin_before_death.mean(),
    "var_market": var_m, "tvar_market": tvar_m,
    "var_life": var_l, "tvar_life": tvar_l,
}
print(summary)
path = config.stats.results_directory + "summary.csv"
pd.DataFrame([summary]).to_csv(path, mode="a", index=False, header=not os.path.exists(path))
np.save(config.stats.results_directory + f"pv_cost_{tag}.npy", pv_cost)