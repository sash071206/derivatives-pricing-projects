"""
test_black_scholes.py
Unit tests for known edge cases (consistent with the Improvement #7
practice adopted in P2 -- plain asserts, no pytest dependency).

Run directly:  python test_black_scholes.py
"""

import math

from black_scholes import black_scholes_price, verify_put_call_parity, norm_cdf


def test_zero_time_is_intrinsic_value():
    """At T=0 there's no time value left -- price = intrinsic value."""
    assert black_scholes_price(110, 100, 0, 0.05, 0.2, "call") == 10.0
    assert black_scholes_price(90, 100, 0, 0.05, 0.2, "call") == 0.0
    assert black_scholes_price(90, 100, 0, 0.05, 0.2, "put") == 10.0


def test_zero_volatility_is_intrinsic_value():
    """With no volatility, the outcome is certain -- price = intrinsic value."""
    assert black_scholes_price(110, 100, 1.0, 0.05, 0, "call") == 10.0
    assert black_scholes_price(90, 100, 1.0, 0.05, 0, "put") == 10.0


def test_put_call_parity_holds_across_moneyness():
    """Parity must hold whether the option is ITM, ATM, or OTM."""
    for K in [80, 100, 120]:
        result = verify_put_call_parity(S=100, K=K, T=1.0, r=0.05, sigma=0.2)
        assert result["parity_holds"], f"parity failed at K={K}: {result}"


def test_call_price_increases_with_spot():
    """A call is monotonically more valuable as the underlying rises."""
    prices = [black_scholes_price(S, 100, 1.0, 0.05, 0.2, "call")
              for S in [80, 90, 100, 110, 120]]
    assert prices == sorted(prices)


def test_put_price_decreases_with_spot():
    """A put is monotonically less valuable as the underlying rises."""
    prices = [black_scholes_price(S, 100, 1.0, 0.05, 0.2, "put")
              for S in [80, 90, 100, 110, 120]]
    assert prices == sorted(prices, reverse=True)


def test_norm_cdf_matches_known_values():
    """N(0) = 0.5 and N(x) is symmetric: N(-x) = 1 - N(x)."""
    assert math.isclose(norm_cdf(0), 0.5, abs_tol=1e-9)
    assert math.isclose(norm_cdf(-1.0), 1 - norm_cdf(1.0), abs_tol=1e-9)


def test_bad_input_raises():
    """Non-positive spot/strike, negative time/vol, and a bad option_type
    should all raise ValueError instead of returning a bogus price."""
    for kwargs in [
        dict(S=-100, K=100, T=1, r=0.05, sigma=0.2),
        dict(S=100, K=-100, T=1, r=0.05, sigma=0.2),
        dict(S=100, K=100, T=-1, r=0.05, sigma=0.2),
        dict(S=100, K=100, T=1, r=0.05, sigma=-0.2),
    ]:
        try:
            black_scholes_price(**kwargs)
            assert False, f"expected ValueError for {kwargs}"
        except ValueError:
            pass

    try:
        black_scholes_price(100, 100, 1, 0.05, 0.2, option_type="straddle")
        assert False, "expected ValueError for an invalid option_type"
    except ValueError:
        pass


def run_all():
    tests = [v for name, v in globals().items() if name.startswith("test_")]
    for test in tests:
        test()
        print(f"  PASS  {test.__name__}")
    print(f"\n{len(tests)}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_all()
