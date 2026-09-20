"""
mtm_simulator.py
Milestone 6: Daily Mark-to-Market (MTM) Simulator  (+ Improvement #6: pandas)

Models what actually happens to a futures margin account, day by day:
gains/losses are credited or debited to the margin balance every trading
day, and if the balance drops below the maintenance margin, a margin call
tops it back up to the initial margin.

    Daily price change:  dP = P_today - P_yesterday
    Daily P&L:            Long:  dP * contract_size
                           Short: -dP * contract_size
    Margin balance:       new_margin = old_margin + daily_pnl
    Margin call:          triggered if margin_balance < maintenance_margin
    Top-up:               initial_margin - current_margin

Improvement #6 -- pandas DataFrames
------------------------------------
The original version returned a plain list of dicts. Returning a
DataFrame instead means one-line aggregation (win/loss days, best/worst
day) and a one-line CSV export -- both added below.
"""

import pandas as pd


def run_daily_mtm(entry_price, daily_prices, contract_size,
                   position="LONG", initial_margin=10_000,
                   maintenance_margin=7_500):
    """Simulate daily mark-to-market settlement for a futures position.

    Returns a pandas DataFrame (one row per trading day) instead of a
    raw list of dicts, so the result can be aggregated, filtered, or
    exported with the usual pandas one-liners.
    """
    margin_balance = initial_margin
    cumulative_pnl = 0
    prev_price = entry_price
    records = []

    for day, price in enumerate(daily_prices, start=1):
        price_change = price - prev_price

        if position.upper() == "LONG":
            daily_pnl = price_change * contract_size
        else:
            daily_pnl = -price_change * contract_size

        margin_balance += daily_pnl
        cumulative_pnl += daily_pnl

        margin_call = margin_balance < maintenance_margin
        if margin_call:
            top_up = initial_margin - margin_balance
            margin_balance = initial_margin
        else:
            top_up = 0

        records.append({
            "day": day,
            "price": price,
            "daily_pnl": round(daily_pnl, 2),
            "cum_pnl": round(cumulative_pnl, 2),
            "margin": round(margin_balance, 2),
            "margin_call": margin_call,
            "top_up": round(top_up, 2) if top_up > 0 else 0,
        })

        prev_price = price

    return pd.DataFrame(records)


def summarize_mtm(df):
    """One-line aggregation on top of the daily MTM DataFrame."""
    win_days = int((df["daily_pnl"] > 0).sum())
    loss_days = int((df["daily_pnl"] < 0).sum())
    best_day = df.loc[df["daily_pnl"].idxmax()]
    worst_day = df.loc[df["daily_pnl"].idxmin()]
    return {
        "win_days": win_days,
        "loss_days": loss_days,
        "flat_days": len(df) - win_days - loss_days,
        "best_day": {"day": int(best_day["day"]), "pnl": float(best_day["daily_pnl"])},
        "worst_day": {"day": int(worst_day["day"]), "pnl": float(worst_day["daily_pnl"])},
        "total_margin_calls": int(df["margin_call"].sum()),
        "final_cum_pnl": float(df["cum_pnl"].iloc[-1]),
    }


def export_mtm_csv(df, path):
    """Save the daily MTM history to a CSV file (e.g. for a spreadsheet review)."""
    df.to_csv(path, index=False)
    return path


if __name__ == "__main__":
    entry = 1923.90
    prices = [1918.00, 1910.00, 1905.00, 1915.00, 1925.00,
              1932.00, 1928.00, 1940.00, 1955.00, 1945.00]

    df = run_daily_mtm(entry, prices, 100, "LONG", 10_000, 7_500)
    print(df.to_string(index=False))

    summary = summarize_mtm(df)
    print("\nSUMMARY")
    for k, v in summary.items():
        print(f"  {k}: {v}")
