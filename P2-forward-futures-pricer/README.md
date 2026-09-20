# Forward & Futures Pricer + P&L Simulator

A from-scratch derivatives pricing engine covering forward/futures valuation,
realized and mark-to-market P&L, Monte Carlo simulation, and risk analysis --
built as ten small, composable engines rather than one monolithic script.

## What it does

Starting from the no-arbitrage cost-of-carry model, this project prices
forwards and futures for any asset type, then answers the questions a
trading desk actually asks about a position:

- What's the fair forward/futures price, and the notional at risk?
- What's my realized P&L if I exit at price X?
- Day to day, does my margin account survive, or does it get a margin call?
- Across hundreds of random future paths, how often does this position win?
- How does it hold up under a named crash / rally scenario?
- How sensitive is the price to spot, rates, and time to maturity?

![Dashboard](outputs/dashboard.png)

## The ten milestones

| # | Module | What it does |
|---|---|---|
| 1 | `contract.py` | Stores every trade parameter (asset, spot, rate, maturity, margins) as one structured object |
| 2 | `compounding.py` | Simple, annual, and continuous compounding -- the math engine used everywhere else |
| 3 | `forward_pricer.py` | No-arbitrage forward price via cost-of-carry, generalized for a pure asset, a dividend-paying index, or a storage commodity |
| 4 | `futures_pricer.py` | Adds contract size and notional value on top of the forward price |
| 5 | `pnl.py` | Realized P&L for a long or short futures position |
| 6 | `mtm_simulator.py` | Daily mark-to-market: margin balance, cumulative P&L, and margin calls over a price path |
| 7 | `monte_carlo.py` | Simulates hundreds of random future price paths with Geometric Brownian Motion and reports the P&L outcome of each |
| 8 | `scenario_analysis.py` | Stress-tests the position against named market moves (crash, bear, flat, bull, rally) |
| 9 | `sensitivity.py` | Sweeps spot, rate, and maturity independently to show what drives the forward price |
| 10 | `main.py` | Wires all nine engines into one workflow and renders the dashboard above |

Milestones 1-9 follow a single afternoon of notes; milestone 10 (the
integration layer) wasn't in the original plan, so I built it separately to
turn nine standalone scripts into one thing a recruiter can actually run.

## Improvements on top of the original milestones

| Improvement | Where | What it fixes |
|---|---|---|
| Forward value vs. forward price | `forward_pricer.forward_value()` | `price_forward()` answers "what would a new contract cost?" -- a different question from "what is my *existing* position, struck at K, worth today?" The latter is `V = (F_current - K)·e^(-rT)`, and it's the number that actually moves on a trader's book before expiry. |
| pandas DataFrames for MTM | `mtm_simulator.py` | Milestone 6 originally returned a list of dicts. It now returns a DataFrame, plus `summarize_mtm()` (win/loss days, best/worst day, total margin calls) and `export_mtm_csv()` -- one line each instead of manual loops. |
| Unit tests + safe exception handling | `test_pricing.py`, `safe.py` | Assert-based tests for edge cases (zero rate, zero time, bad input), plus a `@safe` decorator that logs a failure and returns `None` instead of crashing a batch job on one bad row. |

## Project structure

```
P2-forward-futures-pricer/
├── contract.py             # Milestone 1
├── compounding.py          # Milestone 2
├── forward_pricer.py       # Milestone 3 (+ forward_value improvement)
├── futures_pricer.py       # Milestone 4
├── pnl.py                  # Milestone 5
├── mtm_simulator.py        # Milestone 6 (+ pandas improvement)
├── monte_carlo.py          # Milestone 7
├── scenario_analysis.py    # Milestone 8
├── sensitivity.py          # Milestone 9
├── main.py                 # Milestone 10 -- integration + dashboard
├── safe.py                 # exception-handling improvement
├── test_pricing.py         # unit tests improvement
├── outputs/                # saved dashboard PNG + MTM history CSV
└── README.md
```

## How to run

From the repo root (installs dependencies shared by every project here):

```bash
pip install -r requirements.txt
cd P2-forward-futures-pricer
python main.py             # full integrated dashboard
python test_pricing.py     # unit tests
python safe.py             # exception-handling demo
```

Each module also runs standalone (`python pnl.py`, `python sensitivity.py`,
etc.) and prints its own worked example -- useful for checking one piece of
the pricing logic in isolation.

## Key formulas

```
Cost-of-carry forward:   F = S0 * e^((r - q + u) * T)
Basis:                   basis = F - S0
Futures notional:        notional = F * contract_size
Realized P&L (long):     (Exit - Entry) * contract_size * num_contracts
Daily MTM P&L:           (Price_today - Price_yesterday) * contract_size
GBM price step:          dS = S * sigma * sqrt(dt) * Z,   Z ~ N(0, 1)
```

## Tech stack

Python, NumPy (Monte Carlo simulation), pandas (MTM/scenario/sensitivity
tables), Matplotlib (dashboard), `logging` (exception handling).

---
*Project 2 of an 8-project derivatives-pricing series ([full roadmap](../README.md))
— picks up from the [options payoff diagram plotter](../P1-options-payoff-diagram-plotter)
and continues into the [Black-Scholes pricer](../P3-black-scholes-pricer).*
