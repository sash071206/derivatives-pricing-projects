"""
black_scholes.py
P3: Black-Scholes Option Pricer

Closed-form pricing for European options, built from scratch: the normal
CDF is implemented directly from the error function (math.erf) rather
than imported from scipy, since the point of this project is
understanding what's inside the formula, not calling a library that
already knows.

    d1 = (ln(S/K) + (r + sigma^2/2)*T) / (sigma*sqrt(T))
    d2 = d1 - sigma*sqrt(T)
    Call = S*N(d1) - K*e^(-rT)*N(d2)
    Put  = K*e^(-rT)*N(-d2) - S*N(-d1)

Put-call parity is the model's own internal consistency check:
    C - P = S - K*e^(-rT)
If two prices computed from the same formula don't satisfy this, either
the formula or the inputs are wrong -- it's a self-test built into the
theory itself, which is why "verify it" is worth doing, not just pricing
an option and moving on.
"""

import math


def norm_cdf(x):
    """Standard normal CDF, N(x), from the error function -- no scipy needed."""
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def black_scholes_price(S, K, T, r, sigma, option_type="call"):
    """Price a European call or put under Black-Scholes.

    S: spot price, K: strike, T: time to maturity (years),
    r: risk-free rate (annualized, decimal), sigma: annualized volatility.
    """
    if S <= 0 or K <= 0:
        raise ValueError("spot and strike must be positive")
    if T < 0:
        raise ValueError("time to maturity cannot be negative")
    if sigma < 0:
        raise ValueError("volatility cannot be negative")

    option_type = option_type.lower()
    if option_type not in ("call", "put"):
        raise ValueError("option_type must be 'call' or 'put'")

    # At expiry, or with zero volatility, the option is worth exactly its
    # intrinsic value -- guard against dividing by sigma*sqrt(T) = 0 below.
    if T == 0 or sigma == 0:
        if option_type == "call":
            return round(max(S - K, 0.0), 4)
        return round(max(K - S, 0.0), 4)

    d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    if option_type == "call":
        price = S * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)
    else:
        price = K * math.exp(-r * T) * norm_cdf(-d2) - S * norm_cdf(-d1)

    return round(price, 4)


def verify_put_call_parity(S, K, T, r, sigma, tolerance=1e-3):
    # Note: both call and put prices are individually rounded to 4 decimal
    # places before this check, so a real mismatch would be off by dollars,
    # not by a fraction of a cent -- 1e-3 comfortably absorbs that rounding
    # without hiding an actual formula error.
    """Check C - P == S - K*e^(-rT) for the same S, K, T, r, sigma."""
    call = black_scholes_price(S, K, T, r, sigma, "call")
    put = black_scholes_price(S, K, T, r, sigma, "put")
    lhs = call - put
    rhs = S - K * math.exp(-r * T)
    holds = math.isclose(lhs, rhs, abs_tol=tolerance)
    return {
        "call": call,
        "put": put,
        "C - P": round(lhs, 6),
        "S - K*e^(-rT)": round(rhs, 6),
        "parity_holds": holds,
    }


if __name__ == "__main__":
    S, K, T, r, sigma = 100, 100, 1.0, 0.05, 0.2
    call = black_scholes_price(S, K, T, r, sigma, "call")
    put = black_scholes_price(S, K, T, r, sigma, "put")
    print(f"S={S}, K={K}, T={T}, r={r}, sigma={sigma}")
    print(f"  Call price: {call}")
    print(f"  Put price:  {put}")

    print("\nPut-call parity check:")
    result = verify_put_call_parity(S, K, T, r, sigma)
    for k, v in result.items():
        print(f"  {k}: {v}")

    # "From scratch" should still be verifiably correct: cross-check the
    # hand-rolled norm_cdf against scipy's trusted implementation.
    try:
        from scipy.stats import norm
        diff = abs(norm_cdf(0.5) - norm.cdf(0.5))
        print(f"\nnorm_cdf(0.5) vs scipy.stats.norm.cdf(0.5): "
              f"diff = {diff:.2e} (should be ~0)")
    except ImportError:
        print("\n(scipy not installed -- skipping cross-check)")
