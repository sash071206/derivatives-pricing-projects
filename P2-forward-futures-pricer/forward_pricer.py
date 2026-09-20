"""
forward_pricer.py
Milestone 3: Forward Pricing Calculator  (+ Improvement #1: Forward Value)

Implements the no-arbitrage cost-of-carry model, generalized to handle
three asset types in one function: a pure asset (gold), a dividend-paying
index (Nifty), and a commodity with storage cost (wheat).

    Net carry rate:  carry = r - q + u
    Forward price:   F = S0 * e^((r - q + u) * T)
    Basis:           basis = F - S0

Improvement #1 -- Forward Value vs. Forward Price
--------------------------------------------------
price_forward() answers "what would a brand-new contract cost today?"
That is NOT the same question as "what is my existing contract, struck
at K, worth today?" -- the second one is forward_value(), and it's the
number that actually shows up as profit/loss on a trader's book before
expiry:

    V = (F_current - K) * e^(-rT)

where F_current is today's forward price for the same maturity and K is
the price the position was originally struck at.
"""

import math


def price_forward(spot, rate, time, dividend_yield=0.0, storage_cost=0.0):
    """Price a forward contract using the cost-of-carry model.

    Works for any of the three asset types by leaving the irrelevant
    keyword at its default of 0.0:
        - pure asset (e.g. gold): no dividend_yield, no storage_cost
        - dividend-paying index (e.g. Nifty): set dividend_yield
        - storage commodity (e.g. wheat): set storage_cost

    Raises ValueError on inputs that don't correspond to a real contract
    (non-positive spot price, negative time to maturity) instead of
    silently returning nonsense.
    """
    if spot <= 0:
        raise ValueError(f"spot price must be positive, got {spot}")
    if time < 0:
        raise ValueError(f"time to maturity cannot be negative, got {time}")

    carry_rate = rate - dividend_yield + storage_cost
    forward = spot * math.exp(carry_rate * time)
    basis = forward - spot
    return {
        "spot price": spot,
        "forward price": round(forward, 4),
        "basis": round(basis, 4),
        "carry rate": round(carry_rate, 6),
        "maturity": time,
    }


def forward_value(forward_current, strike, rate, time):
    """Mark-to-market VALUE of an existing forward position, not its price.

    A forward contract costs nothing to enter (its initial value is 0 by
    definition -- that's what makes K the "fair" price at inception). As
    the market moves, the contract itself isn't re-priced; instead it
    accrues value equal to the discounted gap between today's forward
    price for the same maturity and the strike K it was locked in at.

        V = (F_current - K) * e^(-rT)

    Positive V means the long side is sitting on an unrealized gain.
    """
    if time < 0:
        raise ValueError(f"time to maturity cannot be negative, got {time}")
    return round((forward_current - strike) * math.exp(-rate * time), 4)


if __name__ == "__main__":
    gold = price_forward(spot=1900, rate=0.05, time=0.25)
    nifty = price_forward(spot=19000, rate=0.065, time=0.25, dividend_yield=0.015)
    wheat = price_forward(spot=500, rate=0.04, time=0.5, storage_cost=0.02)

    print("GOLD FORWARD")
    for k, v in gold.items():
        print(f"  {k:15}: {v}")

    print("\nNIFTY 50 FORWARD")
    for k, v in nifty.items():
        print(f"  {k:15}: {v}")

    print("\nWHEAT FORWARD")
    for k, v in wheat.items():
        print(f"  {k:15}: {v}")

    # --- Forward value vs. forward price ---
    # Entered a gold forward 30 days ago at K=1900 (the fair price then).
    # Gold has since rallied; today's fair price for the SAME maturity is
    # higher. The contract's value is not "the new price" -- it's the
    # discounted gap between the two.
    print("\nFORWARD VALUE (existing position struck at K=1900)")
    k = 1900
    for f_today, days_left in [(1900, 90), (1950, 60), (2000, 30), (1850, 30)]:
        v = forward_value(f_today, k, rate=0.05, time=days_left / 365)
        print(f"  F_current=${f_today}, {days_left}d left -> value = ${v}")
