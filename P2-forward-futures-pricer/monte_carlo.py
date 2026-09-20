"""
monte_carlo.py
Milestone 7: Monte Carlo Path Generator

Simulates multiple random future price paths using Geometric Brownian
Motion, then reports the final P&L outcome for each simulated path.

    dS = S * sigma * sqrt(dt) * Z,   Z ~ N(0, 1)
    dt = 1/252  (one trading day, in years)
"""

import numpy as np


def simulate_futures_pnl(entry_price, t_days, volatility=0.15,
                          contract_size=100, position="LONG",
                          n_sims=5, seed=42):
    """Simulate multiple GBM price paths and the resulting P&L for each."""
    np.random.seed(seed)
    dt = 1 / 252

    paths, results = [], []

    for sim in range(n_sims):
        price = entry_price
        prices = [price]
        for _ in range(t_days):
            z = np.random.standard_normal()
            price += price * volatility * np.sqrt(dt) * z
            prices.append(round(price, 2))
        paths.append(prices)

        final = prices[-1]
        if position.upper() == "LONG":
            pnl = (final - entry_price) * contract_size
        else:
            pnl = (entry_price - final) * contract_size

        results.append({
            "sim": sim + 1,
            "final_price": round(final, 2),
            "pnl": round(pnl, 2),
            "outcome": "PROFIT" if pnl > 0 else "LOSS",
        })

    return paths, results


if __name__ == "__main__":
    paths, results = simulate_futures_pnl(
        entry_price=1923.90, t_days=20, volatility=0.15,
        contract_size=100, position="LONG", n_sims=5, seed=42,
    )

    print(f"{'Sim':>4}{'Final Price':>14}{'P&L':>12}  Outcome")
    for r in results:
        print(f"{r['sim']:>4}{r['final_price']:>14.2f}{r['pnl']:>12.2f}  {r['outcome']}")
