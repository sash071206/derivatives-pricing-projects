"""
contract.py
Milestone 1: Contract Input

Stores every trade parameter in one structured, reusable object instead of
scattering them across separate variables.
"""


def create_contract(asset, spot_price, risk_free_rate, time_to_maturity,
                     contract_size, position="LONG",
                     initial_margin=10_000, maintenance_margin=7_500):
    """Build a dictionary describing one forward/futures trade."""
    return {
        "asset": asset,
        "spot_price": spot_price,          # S0: current market price
        "risk_free_rate": risk_free_rate,  # r: annualized rate as a decimal
        "time_to_maturity": time_to_maturity,  # T, in years
        "contract_size": contract_size,    # units per contract
        "position": position,              # 'LONG' or 'SHORT'
        "initial_margin": initial_margin,          # $ deposit to open position
        "maintenance_margin": maintenance_margin,  # $ floor before a margin call
    }


def display_contract(contract):
    """Pretty-print a contract's specification."""
    print("CONTRACT SPECIFICATION")
    print("=" * 40)
    for key, value in contract.items():
        print(f"{key:22}: {value}")
