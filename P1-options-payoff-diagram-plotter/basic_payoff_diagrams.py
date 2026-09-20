"""
basic_payoff_diagrams.py

Plots the four basic single-leg option payoff diagrams (long call, long
put, short call, short put) on a 2x2 dashboard, and saves the figure
to outputs/basic_strategies.png.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

from payoff_functions import long_call, long_put, short_call, short_put

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------
# Stock price range and shared parameters
# ---------------------------------------------------------------------
S = np.linspace(50, 150, 500)   # stock price at expiry, $50 to $150
K = 100                         # strike price
P = 5                           # premium

profit_lc = long_call(S, K, P)
profit_lp = long_put(S, K, P)
profit_sc = short_call(S, K, P)
profit_sp = short_put(S, K, P)

fig, axs = plt.subplots(2, 2, figsize=(14, 10))


def _draw(ax, S, profit, color, label, breakeven, title):
    ax.plot(S, profit, color=color, lw=2.5, label=label)
    ax.axhline(0, color="gray", lw=1, ls="--")
    ax.axvline(breakeven, color="lime", lw=1.5, ls=":",
               label=f"Break-even = {breakeven}")
    ax.fill_between(S, profit, 0, where=(profit > 0), alpha=0.2, color="green")
    ax.fill_between(S, profit, 0, where=(profit < 0), alpha=0.2, color="red")
    ax.set_xlabel("Stock Price at Expiry")
    ax.set_ylabel("Profit / Loss ($)")
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    ax.legend()


# 1. Top left: long call
_draw(axs[0, 0], S, profit_lc, "steelblue", "Long Call",
      K + P, f"Long Call Payoff (K={K}, P={P})")

# 2. Top right: long put
_draw(axs[0, 1], S, profit_lp, "salmon", "Long Put",
      K - P, f"Long Put Payoff (K={K}, P={P})")

# 3. Bottom left: short call
_draw(axs[1, 0], S, profit_sc, "mediumpurple", "Short Call",
      K + P, f"Short Call Payoff (K={K}, P={P})")

# 4. Bottom right: short put
_draw(axs[1, 1], S, profit_sp, "goldenrod", "Short Put",
      K - P, f"Short Put Payoff (K={K}, P={P})")

plt.tight_layout()
save_path = os.path.join(OUTPUT_DIR, "basic_strategies.png")
plt.savefig(save_path, dpi=150)
print(f"Saved: {save_path}")
plt.show()
