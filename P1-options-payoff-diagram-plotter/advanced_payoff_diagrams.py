"""
advanced_payoff_diagrams.py

Plots six combination/hedging option strategies (covered call, protective
put, bull call spread, bear put spread, long straddle, long strangle) on
a 3x2 dashboard, and saves the figure to outputs/advanced_strategies.png.

Note on break-evens: a straddle, like a strangle, has TWO break-even
points (one below and one above the strike). This script marks both,
even though a single break-even line is enough for the capped-both-ways
spreads.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

from payoff_functions import (
    covered_call, protective_put, bull_call_spread,
    bear_put_spread, long_straddle, long_strangle,
)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

S = np.linspace(50, 150, 500)  # stock price at expiry, $50 to $150


def _draw(ax, S, profit, color, label, breakevens, title):
    ax.plot(S, profit, color=color, lw=2.5, label=label)
    ax.axhline(0, color="gray", lw=1, ls="--")
    for i, be in enumerate(breakevens):
        tag = "Break-even" if len(breakevens) == 1 else f"Break-even {i + 1}"
        ax.axvline(be, color="lime", lw=1.5, ls=":", label=f"{tag} = {be}")
    ax.fill_between(S, profit, 0, where=(profit > 0), alpha=0.2, color="green")
    ax.fill_between(S, profit, 0, where=(profit < 0), alpha=0.2, color="red")
    ax.set_xlabel("Stock Price at Expiry")
    ax.set_ylabel("Profit / Loss ($)")
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    ax.legend()


fig, axs = plt.subplots(3, 2, figsize=(14, 15))

# 1. Top left: covered call (S0=100, K=110, P=5) -> break-even = S0 - P
S0, K, P = 100, 110, 5
profit_cc = covered_call(S, S0, K, P)
_draw(axs[0, 0], S, profit_cc, "steelblue", "Covered Call",
      [S0 - P], f"Covered Call (S0={S0}, K={K}, P={P})")

# 2. Top right: protective put (S0=100, K=95, P=3) -> break-even = S0 + P
S0, K, P = 100, 95, 3
profit_pp = protective_put(S, S0, K, P)
_draw(axs[0, 1], S, profit_pp, "salmon", "Protective Put",
      [S0 + P], f"Protective Put (S0={S0}, K={K}, P={P})")

# 3. Middle left: bull call spread (K1=95, K2=110, P1=8, P2=3)
K1, K2, P1, P2 = 95, 110, 8, 3
profit_bcs = bull_call_spread(S, K1, K2, P1, P2)
net_p = P1 - P2
_draw(axs[1, 0], S, profit_bcs, "mediumpurple", "Bull Call Spread",
      [K1 + net_p], f"Bull Call Spread (K1={K1}, K2={K2}, Net P={net_p})")

# 4. Middle right: bear put spread (K1=105, K2=95, P1=8, P2=3)
K1, K2, P1, P2 = 105, 95, 8, 3
profit_bps = bear_put_spread(S, K1, K2, P1, P2)
net_p = P1 - P2
_draw(axs[1, 1], S, profit_bps, "goldenrod", "Bear Put Spread",
      [K1 - net_p], f"Bear Put Spread (K1={K1}, K2={K2}, Net P={net_p})")

# 5. Bottom left: long straddle (K=100, Pc=5, Pp=5)
K, Pc, Pp = 100, 5, 5
profit_strd = long_straddle(S, K, Pc, Pp)
total_p = Pc + Pp
_draw(axs[2, 0], S, profit_strd, "teal", "Long Straddle",
      [K - total_p, K + total_p], f"Long Straddle (K={K}, Total P={total_p})")

# 6. Bottom right: long strangle (Kc=105, Kp=95, Pc=4, Pp=3)
Kc, Kp, Pc, Pp = 105, 95, 4, 3
profit_strg = long_strangle(S, Kc, Kp, Pc, Pp)
total_p = Pc + Pp
_draw(axs[2, 1], S, profit_strg, "darkorange", "Long Strangle",
      [Kp - total_p, Kc + total_p], f"Long Strangle (Kc={Kc}, Kp={Kp}, Total P={total_p})")

plt.tight_layout()
save_path = os.path.join(OUTPUT_DIR, "advanced_strategies.png")
plt.savefig(save_path, dpi=150)
print(f"Saved: {save_path}")
plt.show()
