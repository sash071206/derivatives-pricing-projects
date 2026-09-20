"""
main.py
P3: Black-Scholes Pricer -- integration + dashboard

Prices a European call and put, verifies put-call parity across a range
of strikes, and visualizes how the price responds to spot, volatility,
and time to maturity.

Run:  python main.py
"""

import os

import numpy as np
import matplotlib.pyplot as plt

from black_scholes import black_scholes_price, verify_put_call_parity

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def main():
    S0, K0, T0, r0, sigma0 = 100, 100, 1.0, 0.05, 0.2

    call = black_scholes_price(S0, K0, T0, r0, sigma0, "call")
    put = black_scholes_price(S0, K0, T0, r0, sigma0, "put")
    print(f"S={S0}, K={K0}, T={T0}, r={r0}, sigma={sigma0}")
    print(f"  Call price: ${call}")
    print(f"  Put price:  ${put}")

    # ------------------------------------------------------------------
    # Verify put-call parity across a range of strikes (ITM to OTM)
    # ------------------------------------------------------------------
    strikes = [70, 85, 100, 115, 130]
    parity_rows = [verify_put_call_parity(S0, K, T0, r0, sigma0) for K in strikes]
    all_hold = all(row["parity_holds"] for row in parity_rows)
    print(f"\nPut-call parity holds across all {len(strikes)} strikes tested: {all_hold}")
    for K, row in zip(strikes, parity_rows):
        print(f"  K={K:>4}: C-P={row['C - P']:>9.4f}  "
              f"S-Ke^(-rT)={row['S - K*e^(-rT)']:>9.4f}")

    # ------------------------------------------------------------------
    # Dashboard
    # ------------------------------------------------------------------
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f"Black-Scholes Pricer  (S0={S0}, K={K0}, T={T0}y, "
                 f"r={r0*100:.0f}%, sigma={sigma0*100:.0f}%)",
                 fontsize=14, fontweight="bold")

    # Top left: price vs spot
    spots = np.linspace(50, 150, 200)
    call_vs_spot = [black_scholes_price(s, K0, T0, r0, sigma0, "call") for s in spots]
    put_vs_spot = [black_scholes_price(s, K0, T0, r0, sigma0, "put") for s in spots]
    axs[0, 0].plot(spots, call_vs_spot, color="steelblue", lw=2.5, label="Call")
    axs[0, 0].plot(spots, put_vs_spot, color="salmon", lw=2.5, label="Put")
    axs[0, 0].axvline(K0, color="gray", ls="--", lw=1, label=f"Strike K={K0}")
    axs[0, 0].set_title("Option Price vs. Spot Price")
    axs[0, 0].set_xlabel("Spot Price ($)")
    axs[0, 0].set_ylabel("Option Price ($)")
    axs[0, 0].legend()
    axs[0, 0].grid(alpha=0.3)

    # Top right: price vs volatility
    vols = np.linspace(0.01, 0.8, 200)
    call_vs_vol = [black_scholes_price(S0, K0, T0, r0, v, "call") for v in vols]
    put_vs_vol = [black_scholes_price(S0, K0, T0, r0, v, "put") for v in vols]
    axs[0, 1].plot(vols * 100, call_vs_vol, color="steelblue", lw=2.5, label="Call")
    axs[0, 1].plot(vols * 100, put_vs_vol, color="salmon", lw=2.5, label="Put")
    axs[0, 1].set_title("Option Price vs. Volatility")
    axs[0, 1].set_xlabel("Volatility, sigma (%)")
    axs[0, 1].set_ylabel("Option Price ($)")
    axs[0, 1].legend()
    axs[0, 1].grid(alpha=0.3)

    # Bottom left: price vs time to maturity
    times = np.linspace(0.01, 2.0, 200)
    call_vs_time = [black_scholes_price(S0, K0, t, r0, sigma0, "call") for t in times]
    put_vs_time = [black_scholes_price(S0, K0, t, r0, sigma0, "put") for t in times]
    axs[1, 0].plot(times, call_vs_time, color="steelblue", lw=2.5, label="Call")
    axs[1, 0].plot(times, put_vs_time, color="salmon", lw=2.5, label="Put")
    axs[1, 0].set_title("Option Price vs. Time to Maturity")
    axs[1, 0].set_xlabel("Time to Maturity (years)")
    axs[1, 0].set_ylabel("Option Price ($)")
    axs[1, 0].legend()
    axs[1, 0].grid(alpha=0.3)

    # Bottom right: put-call parity check, visualized
    x = np.arange(len(strikes))
    width = 0.35
    lhs_vals = [row["C - P"] for row in parity_rows]
    rhs_vals = [row["S - K*e^(-rT)"] for row in parity_rows]
    axs[1, 1].bar(x - width / 2, lhs_vals, width, color="steelblue", label="C - P")
    axs[1, 1].bar(x + width / 2, rhs_vals, width, color="darkorange",
                  alpha=0.7, label="S - K*e^(-rT)")
    axs[1, 1].set_xticks(x)
    axs[1, 1].set_xticklabels([f"K={k}" for k in strikes])
    axs[1, 1].set_title("Put-Call Parity Check (bars should match exactly)")
    axs[1, 1].set_ylabel("$")
    axs[1, 1].legend()
    axs[1, 1].grid(alpha=0.3, axis="y")

    plt.tight_layout()
    save_path = os.path.join(OUTPUT_DIR, "dashboard.png")
    plt.savefig(save_path, dpi=150)
    print(f"\nSaved dashboard: {save_path}")
    plt.show()


if __name__ == "__main__":
    main()
