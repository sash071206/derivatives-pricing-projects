"""
main.py
Milestone 10: Integrated Module & Dashboard

The notes for this project stop at Milestone 9 (Sensitivity Matrix) --
this file is the missing final milestone: it wires all nine engines
together into one reusable workflow and renders a single-page visual
dashboard, the way a real trading desk tool would present a position.

Also demonstrates two later improvements: forward_value() (mark-to-market
value of an existing position, not a new quote) and the pandas-backed MTM
simulator (win/loss summary + CSV export). See test_pricing.py and safe.py
for the unit tests and exception-handling improvements.

Run:  python main.py
"""

import os

import matplotlib.pyplot as plt

from contract import create_contract, display_contract
from compounding import simple_interest, annual_compounding, continuous_compounding
from forward_pricer import price_forward, forward_value
from futures_pricer import price_futures
from pnl import futures_pnl
from mtm_simulator import run_daily_mtm, summarize_mtm, export_mtm_csv
from monte_carlo import simulate_futures_pnl
from scenario_analysis import scenario_analysis
from sensitivity import sensitivity_analysis

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def main():
    # ------------------------------------------------------------------
    # 1. Define the contract (Milestone 1)
    # ------------------------------------------------------------------
    contract = create_contract(
        asset="Gold", spot_price=1900.00, risk_free_rate=0.05,
        time_to_maturity=0.25, contract_size=100, position="LONG",
        initial_margin=10_000, maintenance_margin=7_500,
    )
    display_contract(contract)

    # ------------------------------------------------------------------
    # 2. Price the forward and the futures contract (Milestones 3-4)
    # ------------------------------------------------------------------
    fwd = price_forward(contract["spot_price"], contract["risk_free_rate"],
                         contract["time_to_maturity"])
    fut = price_futures(contract["spot_price"], contract["risk_free_rate"],
                         contract["time_to_maturity"],
                         contract_size=contract["contract_size"])
    print(f"\nForward price: ${fwd['forward price']:.2f}  "
          f"(basis {fwd['basis']:.2f})")
    print(f"Futures notional: ${fut['notional']:,.2f}")

    entry_price = fwd["forward price"]

    # ------------------------------------------------------------------
    # 3. Daily mark-to-market over a 10-day sample price path (Milestone 6)
    # ------------------------------------------------------------------
    daily_prices = [1918.00, 1910.00, 1905.00, 1915.00, 1925.00,
                    1932.00, 1928.00, 1940.00, 1955.00, 1945.00]
    mtm_df = run_daily_mtm(
        entry_price, daily_prices, contract["contract_size"],
        contract["position"], contract["initial_margin"],
        contract["maintenance_margin"],
    )
    mtm_summary = summarize_mtm(mtm_df)
    export_mtm_csv(mtm_df, os.path.join(OUTPUT_DIR, "mtm_history.csv"))
    print(f"\nMTM over 10 days: {mtm_summary['win_days']} win / "
          f"{mtm_summary['loss_days']} loss / {mtm_summary['flat_days']} flat days, "
          f"best day ${mtm_summary['best_day']['pnl']:,.2f} "
          f"(day {mtm_summary['best_day']['day']})")

    exit_price = daily_prices[-1]
    realized = futures_pnl(entry_price, exit_price, contract["contract_size"],
                            contract["position"])
    print(f"Realized P&L after 10 days: ${realized['pnl']:,.2f} ({realized['outcome']})")

    # Forward VALUE (Improvement #1): what the position was worth mid-way
    # through, before it was ever closed out -- not to be confused with the
    # forward PRICE computed above.
    mid_value = forward_value(forward_current=1932.00, strike=entry_price,
                               rate=contract["risk_free_rate"], time=0.25 - 6 / 365)
    print(f"Mark-to-market value after day 6 (F={1932.00}, "
          f"still struck at K=${entry_price:.2f}): ${mid_value:,.2f}")

    # ------------------------------------------------------------------
    # 4. Monte Carlo simulation of 200 possible 20-day paths (Milestone 7)
    # ------------------------------------------------------------------
    mc_paths, mc_results = simulate_futures_pnl(
        entry_price, t_days=20, volatility=0.15,
        contract_size=contract["contract_size"], position=contract["position"],
        n_sims=200, seed=42,
    )
    profitable = sum(1 for r in mc_results if r["outcome"] == "PROFIT")
    print(f"Monte Carlo (200 sims, 20 days): {profitable}/200 paths profitable")

    # ------------------------------------------------------------------
    # 5. Scenario analysis (Milestone 8)
    # ------------------------------------------------------------------
    scenarios_df = scenario_analysis(entry_price, contract["contract_size"],
                                      contract["position"])

    # ------------------------------------------------------------------
    # 6. Sensitivity matrix (Milestone 9)
    # ------------------------------------------------------------------
    sens = sensitivity_analysis(base_spot=contract["spot_price"],
                                 base_rate=contract["risk_free_rate"],
                                 base_time=contract["time_to_maturity"])

    # ------------------------------------------------------------------
    # 7. Combined dashboard (this milestone)
    # ------------------------------------------------------------------
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f"{contract['asset']} Futures Desk Dashboard "
                 f"({contract['position']}, entry ${entry_price:,.2f})",
                 fontsize=14, fontweight="bold")

    # Top left: MTM equity curve
    axs[0, 0].plot(mtm_df["day"], mtm_df["margin"], marker="o",
                    color="steelblue", label="Margin balance")
    axs[0, 0].axhline(contract["maintenance_margin"], color="red", ls="--",
                       lw=1, label="Maintenance margin")
    axs[0, 0].set_title("Daily Mark-to-Market: Margin Balance")
    axs[0, 0].set_xlabel("Trading day")
    axs[0, 0].set_ylabel("Margin ($)")
    axs[0, 0].legend()
    axs[0, 0].grid(alpha=0.3)

    # Top right: Monte Carlo simulated paths
    for path in mc_paths[:100]:
        axs[0, 1].plot(path, color="steelblue", alpha=0.15, lw=0.8)
    axs[0, 1].axhline(entry_price, color="black", ls="--", lw=1, label="Entry price")
    axs[0, 1].set_title("Monte Carlo Simulated Price Paths (100 of 200 shown)")
    axs[0, 1].set_xlabel("Trading day")
    axs[0, 1].set_ylabel("Price ($)")
    axs[0, 1].legend()
    axs[0, 1].grid(alpha=0.3)

    # Bottom left: scenario analysis bar chart
    colors = ["red" if p < 0 else ("gray" if p == 0 else "green")
              for p in scenarios_df["Total P&L ($)"]]
    axs[1, 0].barh(scenarios_df["Scenario"], scenarios_df["Total P&L ($)"], color=colors)
    axs[1, 0].axvline(0, color="black", lw=1)
    axs[1, 0].set_title("Scenario Analysis: P&L Under Named Market Moves")
    axs[1, 0].set_xlabel("Total P&L ($)")
    axs[1, 0].grid(alpha=0.3, axis="x")

    # Bottom right: sensitivity of forward price to spot
    axs[1, 1].plot(sens["spot_sensitivity"]["Spot ($)"],
                    sens["spot_sensitivity"]["Forward Price ($)"],
                    marker="o", color="darkorange")
    axs[1, 1].set_title("Sensitivity: Forward Price vs. Spot Price")
    axs[1, 1].set_xlabel("Spot Price ($)")
    axs[1, 1].set_ylabel("Forward Price ($)")
    axs[1, 1].grid(alpha=0.3)

    plt.tight_layout()
    save_path = os.path.join(OUTPUT_DIR, "dashboard.png")
    plt.savefig(save_path, dpi=150)
    print(f"\nSaved dashboard: {save_path}")
    plt.show()


if __name__ == "__main__":
    main()
