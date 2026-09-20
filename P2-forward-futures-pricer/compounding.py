"""
compounding.py
Milestone 2: Compounding Engine

Builds the single mathematical engine -- continuous compounding -- used
everywhere else in this project, and compares it against simple and
annual compounding to show why quants prefer it.
"""

import math


def simple_interest(principal, rate, time):
    """FV = PV(1 + rT)"""
    return principal * (1 + rate * time)


def annual_compounding(principal, rate, time):
    """FV = PV(1 + r)^T"""
    return principal * (1 + rate) ** time


def continuous_compounding(principal, rate, time):
    """FV = PV * e^(rT) -- the limit of (1 + r/n)^(nT) as n -> infinity."""
    return principal * math.exp(rate * time)


if __name__ == "__main__":
    print("Continuous compounding: $100 at r=5%")
    for years in [0.25, 0.5, 1.0, 2.0, 5.0, 10.0]:
        fv = continuous_compounding(100, 0.05, years)
        print(f"T={years:5.2f} yrs -> FV=${fv:8.4f}")

    print()
    pv, r = 100, 0.05
    print(f"Simple:     ${simple_interest(pv, r, 1):.4f}")
    print(f"Annual:     ${annual_compounding(pv, r, 1):.4f}")
    print(f"Continuous: ${continuous_compounding(pv, r, 1):.4f}")
