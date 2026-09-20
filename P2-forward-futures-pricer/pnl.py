"""
pnl.py
Milestone 5: Realized P&L Calculator

Computes realized profit/loss for a futures position (long or short)
between entry and exit.

    Long P&L  =  (Exit - Entry) * contract_size * num_contracts
    Short P&L =  (Entry - Exit) * contract_size * num_contracts
"""


def futures_pnl(entry_price, exit_price, contract_size,
                 position="LONG", num_contracts=1):
    """Calculate realized P&L for a futures position (long or short)."""
    diff = exit_price - entry_price
    if position.upper() == "LONG":
        pnl = diff * contract_size * num_contracts
    else:
        pnl = -diff * contract_size * num_contracts

    return {
        "position": position.upper(),
        "entry": round(entry_price, 2),
        "exit": round(exit_price, 2),
        "diff": round(diff, 2),
        "pnl": round(pnl, 2),
        "outcome": "PROFIT" if pnl > 0 else ("LOSS" if pnl < 0 else "FLAT"),
    }


if __name__ == "__main__":
    entry = 1923.90
    print("GOLD FUTURES -- LONG 2 CONTRACTS (100 oz each)")
    print(f"Entry Price: ${entry}")
    print(f"{'Exit Price':>12}{'P&L/contract':>16}{'Total P&L':>14}{'Outcome':>10}")
    for exit_p in [1870, 1900, 1923.90, 1950, 1970, 2000]:
        r = futures_pnl(entry, exit_p, 100, "LONG", 2)
        per_contract = r["pnl"] / 2
        print(f"{exit_p:>12.2f}{per_contract:>16.2f}{r['pnl']:>14.2f}{r['outcome']:>10}")
