"""
test_pricing.py
Improvement #7 (part 1): Unit tests for known edge cases

Plain assert-based tests -- no pytest dependency needed. Run directly:
    python test_pricing.py
"""

import math

from compounding import continuous_compounding, simple_interest, annual_compounding
from forward_pricer import price_forward, forward_value
from pnl import futures_pnl
from safe import safe


def test_zero_rate_compounding():
    """At r=0, money doesn't grow under any compounding method."""
    assert continuous_compounding(100, 0, 5) == 100
    assert simple_interest(100, 0, 5) == 100
    assert annual_compounding(100, 0, 5) == 100


def test_zero_time_forward():
    """At T=0, the forward price collapses to the spot price (e^0 = 1)."""
    result = price_forward(spot=1900, rate=0.05, time=0)
    assert result["forward price"] == 1900
    assert result["basis"] == 0


def test_zero_time_value_is_undiscounted_gap():
    """At T=0, forward value is just F_current - K (no discounting left)."""
    v = forward_value(forward_current=1950, strike=1900, rate=0.05, time=0)
    assert v == 50


def test_flat_pnl_on_no_price_move():
    """Exiting at the entry price is always FLAT, long or short."""
    long_result = futures_pnl(1900, 1900, contract_size=100, position="LONG")
    short_result = futures_pnl(1900, 1900, contract_size=100, position="SHORT")
    assert long_result["pnl"] == 0 and long_result["outcome"] == "FLAT"
    assert short_result["pnl"] == 0 and short_result["outcome"] == "FLAT"


def test_long_short_pnl_are_mirror_images():
    """Long and short P&L on the same trade must be exact negatives."""
    long_pnl = futures_pnl(1900, 1950, 100, "LONG")["pnl"]
    short_pnl = futures_pnl(1900, 1950, 100, "SHORT")["pnl"]
    assert long_pnl == -short_pnl


def test_bad_input_raises():
    """Non-positive spot and negative maturity should raise, not silently price."""
    try:
        price_forward(spot=-100, rate=0.05, time=0.25)
        assert False, "expected a ValueError for a negative spot price"
    except ValueError:
        pass

    try:
        price_forward(spot=1900, rate=0.05, time=-0.1)
        assert False, "expected a ValueError for negative time to maturity"
    except ValueError:
        pass


def test_safe_wrapper_swallows_bad_input():
    """The safe() decorator should return None instead of raising."""
    safe_price_forward = safe(price_forward)
    assert safe_price_forward(spot=-100, rate=0.05, time=0.25) is None
    # ...but still works normally on good input.
    assert safe_price_forward(spot=1900, rate=0.05, time=0.25) is not None


def test_put_call_style_symmetry_of_carry():
    """Sanity check: carry_rate should just be r - q + u, nothing fancier."""
    result = price_forward(spot=100, rate=0.05, time=1, dividend_yield=0.02,
                            storage_cost=0.01)
    assert math.isclose(result["carry rate"], 0.05 - 0.02 + 0.01)


def run_all():
    tests = [v for name, v in globals().items() if name.startswith("test_")]
    passed = 0
    for test in tests:
        test()
        passed += 1
        print(f"  PASS  {test.__name__}")
    print(f"\n{passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    run_all()
