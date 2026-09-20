"""
sensitivity.py
Milestone 9: Sensitivity Matrix

Shows how the forward price reacts to each input variable changed one
at a time, holding the other two fixed -- three "ceteris paribus" sweeps
(Delta, Rho, Theta in spirit) using continuous compounding.

    F = S0 * e^(rT)
    Loop 1 (Spot):      dF/dS   -- Delta exposure
    Loop 2 (Rate):      dF/dr   -- Rho
    Loop 3 (Maturity):  dF/dT   -- Theta
"""

import math

import pandas as pd


def sensitivity_analysis(base_spot=1900.0, base_rate=0.05, base_time=0.25,
                          test_spots=None, test_rates=None, test_times=None):
    """Sweep spot, rate, and maturity independently and return three tables."""
    spots = test_spots or [1700.0, 1800.0, 1900.0, 2000.0, 2100.0]
    rates = test_rates or [0.02, 0.04, 0.06, 0.08, 0.10]
    times = test_times or [1 / 12, 3 / 12, 6 / 12, 1.0, 2.0]

    # --- Section 1: sensitivity to spot (rate and time held constant) ---
    spot_records = []
    for s in spots:
        f = s * math.exp(base_rate * base_time)
        basis = f - s
        spot_records.append({
            "Spot ($)": round(s, 2),
            "Forward Price ($)": round(f, 2),
            "Basis ($)": round(basis, 2),
        })
    df_spot = pd.DataFrame(spot_records)

    # --- Section 2: sensitivity to rate (spot and time held constant) ---
    rate_records = []
    for r in rates:
        f = base_spot * math.exp(r * base_time)
        basis = f - base_spot
        rate_records.append({
            "Rate (%)": f"{r * 100:.1f}%",
            "Forward Price ($)": round(f, 2),
            "Basis ($)": round(basis, 2),
        })
    df_rate = pd.DataFrame(rate_records)

    # --- Section 3: sensitivity to maturity (spot and rate held constant) ---
    time_records = []
    for t in times:
        f = base_spot * math.exp(base_rate * t)
        basis = f - base_spot
        time_records.append({
            "Maturity": f"{t * 12:.1f} mths",
            "Years (T)": round(t, 4),
            "Forward Price ($)": round(f, 2),
            "Basis ($)": round(basis, 2),
        })
    df_time = pd.DataFrame(time_records)

    return {
        "spot_sensitivity": df_spot,
        "rate_sensitivity": df_rate,
        "time_sensitivity": df_time,
    }


if __name__ == "__main__":
    BASE_S, BASE_R, BASE_T = 1900.0, 0.05, 0.25
    results = sensitivity_analysis(base_spot=BASE_S, base_rate=BASE_R, base_time=BASE_T)

    print(f"1. SENSITIVITY TO SPOT PRICE (r={BASE_R * 100:.0f}%, T={BASE_T}y)")
    print(results["spot_sensitivity"].to_string(index=False))

    print(f"\n2. SENSITIVITY TO INTEREST RATE (S0=${BASE_S}, T={BASE_T}y)")
    print(results["rate_sensitivity"].to_string(index=False))

    print(f"\n3. SENSITIVITY TO MATURITY (S0=${BASE_S}, r={BASE_R * 100:.0f}%)")
    print(results["time_sensitivity"].to_string(index=False))
