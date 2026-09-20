# Black-Scholes Option Pricer

A from-scratch implementation of the Black-Scholes model for European
options -- including the normal CDF itself, not just the formula around
it -- with put-call parity used as a built-in correctness check rather
than an afterthought.

## What it does

- Prices European calls and puts from five inputs: spot, strike, time to
  maturity, risk-free rate, and volatility.
- Implements the standard normal CDF directly from `math.erf`, cross-checked
  against `scipy.stats.norm` to confirm it's actually correct, not just
  plausible-looking.
- Verifies put-call parity (`C - P = S - K·e^(-rT)`) across a range of
  strikes -- if a pricing bug ever creeps in, this is what catches it.
- Visualizes how price responds to spot, volatility, and time to maturity.

![Dashboard](outputs/dashboard.png)

## Why put-call parity matters here

Put-call parity isn't a nice-to-have sanity check bolted on after the
fact -- it's a no-arbitrage relationship that any correct pricing model
*must* satisfy, because a call and a put on the same strike/maturity are
just two different ways of holding the same combination of stock and
cash. If the two formulas ever disagree with that identity, something in
the implementation is wrong. The dashboard's bottom-right panel plots
both sides of the identity side by side across five strikes — the bars
should be (and are) identical.

## Project structure

```
P3-black-scholes-pricer/
├── black_scholes.py        # norm_cdf, black_scholes_price, verify_put_call_parity
├── test_black_scholes.py   # edge-case unit tests
├── main.py                 # integration + dashboard
├── outputs/                # saved dashboard PNG
└── README.md
```

## How to run

From the repo root:

```bash
pip install -r requirements.txt
cd P3-black-scholes-pricer
python main.py            # prices, parity check, dashboard
python test_black_scholes.py   # unit tests
```

## Key formulas

```
d1 = (ln(S/K) + (r + sigma^2/2)T) / (sigma*sqrt(T))
d2 = d1 - sigma*sqrt(T)
Call = S*N(d1) - K*e^(-rT)*N(d2)
Put  = K*e^(-rT)*N(-d2) - S*N(-d1)

Put-call parity: C - P = S - K*e^(-rT)
```

## Tech stack

Python, math (from-scratch normal CDF), NumPy (parameter sweeps),
Matplotlib (dashboard), SciPy (used only to verify `norm_cdf` is correct).

---
*Project 3 of an 8-project derivatives-pricing series ([full roadmap](../README.md))
— builds on the [forward & futures pricer](../P2-forward-futures-pricer)
and sets up the machinery (the normal CDF via `erf`) that P4's Greeks and
P5's implied-vol solver will both reuse.*
