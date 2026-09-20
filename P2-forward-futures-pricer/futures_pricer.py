"""
futures_pricer.py
Milestone 4: Futures Notional Pricer

Adds contract size and notional value on top of Milestone 3's forward
price -- function composition keeps the pure-math forward pricer clean
while this layer adds trade sizing.

    Notional value = F * contract_size
    USD/INR uses covered interest rate parity, reusing dividend_yield
    as the foreign interest rate: F = S0 * e^((r_domestic - r_foreign) * T)
"""

from forward_pricer import price_forward


def price_futures(spot, rate, time, dividend_yield=0.0, storage_cost=0.0,
                   contract_size=1):
    """Price a futures contract: forward price + notional value."""
    fwd = price_forward(spot, rate, time, dividend_yield, storage_cost)
    notional = round(fwd["forward price"] * contract_size, 2)
    return {**fwd, "contract_size": contract_size, "notional": notional}


if __name__ == "__main__":
    assets = {
        "Gold": dict(spot=1900, rate=0.05, time=0.25, contract_size=100),
        "Nifty": dict(spot=19000, rate=0.065, time=0.0822,
                      dividend_yield=0.015, contract_size=50),
        "WTI": dict(spot=80, rate=0.05, time=0.25,
                    storage_cost=0.03, contract_size=1000),
        "USD/INR": dict(spot=83.5, rate=0.065, time=0.0822,
                        dividend_yield=0.053, contract_size=1000),
    }

    print(f"{'Asset':10}{'Spot':>10}{'Futures':>12}{'Basis':>10}{'Notional':>15}")
    for name, params in assets.items():
        r = price_futures(**params)
        print(f"{name:10}{r['spot price']:>10.2f}{r['forward price']:>12.2f}"
              f"{r['basis']:>10.4f}{r['notional']:>15.2f}")
