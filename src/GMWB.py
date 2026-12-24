import numpy as np
from src.config import config


def run_GMWB(r):
    Benefit_Base = config.contract.benefit_base
    Account_Value = config.contract.initial_account_value
    Num_Years = 0
    total_years = config.life_and_mortality.max_age - config.contract.starting_age
    Withdrawal = 0

    fund_balance_prog = []
    benefit_base_prog = []
    withdrawal_prog = []
    fees_prog = []
    cost_prog = []

    while(Num_Years<total_years):
        if (Num_Years != 0) and (Num_Years%config.contract.step_up_interval==0):
            Benefit_Base = max(Benefit_Base, Account_Value)
        if(Num_Years >= config.contract.withdrawal_start_age - config.contract.starting_age):
            Withdrawal = config.contract.withdrawal_rate * Benefit_Base
        if Account_Value>0:
            Insurer_Costs = max(Withdrawal-Account_Value, 0)
            cost_prog.append(max(Insurer_Costs, 0))
            fees = ((config.contract.fund_management_fee * Account_Value) + (Benefit_Base * config.contract.benefit_base_fee))
        else:
            Insurer_Costs = Withdrawal
            cost_prog.append(Insurer_Costs)
            fees = 0
        fund_balance_prog.append(Account_Value)
        benefit_base_prog.append(Benefit_Base)
        withdrawal_prog.append(Withdrawal)
        fees_prog.append(fees)
        Account_Value=max((Account_Value-fees-Withdrawal)*(1+r[Num_Years]), 0)
        Num_Years+=1

    return fund_balance_prog, benefit_base_prog, withdrawal_prog, fees_prog, cost_prog
        
    
