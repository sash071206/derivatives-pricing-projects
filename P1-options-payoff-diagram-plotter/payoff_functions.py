"""
payoff_functions.py

Profit/loss functions for basic option positions and common multi-leg
strategies. Every function is vectorized (works on a numpy array of
stock prices `S`) and returns PROFIT, not raw payoff -- i.e. the
premium paid/received is already netted in.

Sign convention:
    - Buying an option costs you the premium P (you pay it up front).
    - Writing (selling) an option earns you the premium P.
"""

import numpy as np


# ---------------------------------------------------------------------
# 1. Four basic single-leg positions
# ---------------------------------------------------------------------

def long_call(S, K, P):
    """Bought a call. Unlimited upside, loss capped at the premium paid."""
    return np.maximum(S - K, 0) - P


def long_put(S, K, P):
    """Bought a put. Profits as the stock falls, loss capped at the premium paid."""
    return np.maximum(K - S, 0) - P


def short_call(S, K, P):
    """Wrote a call. Profit capped at the premium received, loss is unlimited."""
    return P - np.maximum(S - K, 0)


def short_put(S, K, P):
    """Wrote a put. Profit capped at the premium received, large downside risk."""
    return P - np.maximum(K - S, 0)


# ---------------------------------------------------------------------
# 2. Six combination / hedging strategies
# ---------------------------------------------------------------------

def covered_call(S, S0, K, P):
    """Long stock (bought at S0) + a written call against it."""
    return (S - S0) + (P - np.maximum(S - K, 0))


def protective_put(S, S0, K, P):
    """Long stock (bought at S0) + a bought put as downside insurance."""
    return (S - S0) + (np.maximum(K - S, 0) - P)


def bull_call_spread(S, K1, K2, P1, P2):
    """Buy a call at K1, sell a call at K2 (K2 > K1). Bullish, capped both ways."""
    return (np.maximum(S - K1, 0) - P1) + (P2 - np.maximum(S - K2, 0))


def bear_put_spread(S, K1, K2, P1, P2):
    """Buy a put at K1, sell a put at K2 (K2 < K1). Bearish, capped both ways."""
    return (np.maximum(K1 - S, 0) - P1) + (P2 - np.maximum(K2 - S, 0))


def long_straddle(S, K, Pc, Pp):
    """Buy a call and a put at the same strike K. Bets on a big move, either direction."""
    return (np.maximum(S - K, 0) - Pc) + (np.maximum(K - S, 0) - Pp)


def long_strangle(S, Kc, Kp, Pc, Pp):
    """Buy a call at Kc and a put at Kp < Kc. Cheaper than a straddle, needs a bigger move."""
    return (np.maximum(S - Kc, 0) - Pc) + (np.maximum(Kp - S, 0) - Pp)
