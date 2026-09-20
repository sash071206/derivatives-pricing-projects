"""
scenario_analysis.py
Milestone 8: Scenario Analysis Engine

Instead of random simulation, this stress-tests a position against named,
deterministic market moves (crash, bear, flat, bull, rally) -- the format
risk managers use to check a book isn't dangerously exposed to one
direction.

    Scenario exit price = entry_price * (1 + pct)
"""

import pandas as pd

from pnl import futures_pnl

DEFAULT_SCENARIOS = {
    "Extreme Crash (-30%)": -0.30,
    "Bear Market (-15%)": -0.15,
    "Mild Decline (-5%)": -0.05,
    "Flat (0%)": 0.00,
    "Mild Rally (+5%)": 0.05,
    "Bull Market (+15%)": 0.15,
    "Extreme Rally (+30%)": 0.30,
}


def scenario_analysis(entry_price, contract_size, position="LONG",
                       num_contracts=1, custom_scenarios=None):
    """Compute systematic P&L across market scenarios and return a DataFrame."""
    scenarios = custom_scenarios or DEFAULT_SCENARIOS
    records = []

    for name, pct in scenarios.items():
        exit_p = entry_price * (1.0 + pct)
        res = futures_pnl(entry_price, exit_p, contract_size, position, num_contracts)
        records.append({
            "Scenario": name,
            "Price Shock (%)": f"{pct * 100:+.1f}%",
            "Exit Price ($)": res["exit"],
            "Total P&L ($)": res["pnl"],
            "Outcome": res["outcome"],
        })

    return pd.DataFrame(records)


if __name__ == "__main__":
    df = scenario_analysis(entry_price=1923.90, contract_size=100,
                            position="LONG", num_contracts=2)
    print("SCENARIO ANALYSIS | LONG 2x100 contracts")
    print(f"Entry Price: $1,923.90")
    print("=" * 70)
    print(df.to_string(index=False))
