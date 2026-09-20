"""
safe.py
Improvement #7 (part 2): Exception handling with logging

A pricing function that raises on bad input is the right behavior inside
a test suite -- but a batch job pricing 500 contracts overnight shouldn't
crash on the 3rd bad row and lose the other 497. This decorator wraps any
function so that a failure is logged with context and returns None
instead of taking down the whole run.
"""

import functools
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("derivatives_pricing")


def safe(fn):
    """Decorator: catch exceptions, log them with the failing arguments, and
    return None instead of crashing the caller."""

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except Exception as exc:
            logger.error(
                "%s failed with args=%s kwargs=%s -> %s",
                fn.__name__, args, kwargs, exc,
            )
            return None

    return wrapper


if __name__ == "__main__":
    from forward_pricer import price_forward

    safe_price_forward = safe(price_forward)

    print("Good input:")
    print(" ", safe_price_forward(spot=1900, rate=0.05, time=0.25))

    print("Bad input (negative spot price) -- logs an error, returns None:")
    result = safe_price_forward(spot=-100, rate=0.05, time=0.25)
    print(" ", result)
    assert result is None, "safe() should swallow the error and return None"
