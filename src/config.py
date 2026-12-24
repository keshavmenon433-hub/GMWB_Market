import yaml

class life_and_mortality_class:
    def __init__(self, data):
        self.life_table = data["life_table"]
        self.max_age = data["max_age"]

class simulation_class:
    def __init__(self, data):
        self.num_paths = data["num_paths"]
        self.seed = data["seed"]
        self.time_step_years = data["time_step_years"]
        self.model_type = data["model_type"]
        self.real_world_rate = data["real_world_rate"]
        self.market_volatility = data["market_volatility"]
        self.risk_free_rate = data["risk_free_rate"]

class contract_class:
    def __init__(self, data):
        self.initial_account_value = data["initial_account_value"]
        self.fund_management_fee = data["fund_management_fee"]
        self.benefit_base_fee = data["benefit_base_fee"]
        self.benefit_base = data["benefit_base"]
        self.starting_age = data["starting_age"]
        self.withdrawal_start_age = data["withdrawal_start_age"]
        self.withdrawal_rate = data["withdrawal_rate"]
        self.step_up_interval = data["step_up_interval"]

class stats_class:
    def __init__(self, data):
        self.var_conf = data["var_conf"]
        self.tvar_conf = data["tvar_conf"]
        self.monte_carlo_conf = data["monte_carlo_conf"]
        self.save_visuals = data["save_visuals"]
        self.results_directory = data["results_directory"]

class Config:
    def __init__(self, data):
        self.life_and_mortality = life_and_mortality_class(data["life_and_mortality"])
        self.simulation = simulation_class(data["simulation"])
        self.contract = contract_class(data["contract"])
        self.stats = stats_class(data["stats"])

with open("config.yaml", "r") as f:
    config = Config(yaml.safe_load(f))
