# Derivatives Pricing Projects

An 8-project Python curriculum building up from options payoff diagrams to
Black-Scholes, Greeks, implied volatility, binomial trees, and Monte Carlo
pricing — each project is a small, working tool rather than a notebook of
scratch code.

## Projects

| # | Project | What it covers | Status |
|---|---|---|---|
| 1 | [Options Payoff Diagram Plotter](P1-options-payoff-diagram-plotter) | P&L diagrams for 10 option strategies: long/short calls & puts, covered call, protective put, spreads, straddle, strangle | ✅ Done |
| 2 | [Forward & Futures Pricer + P&L Simulator](P2-forward-futures-pricer) | Cost-of-carry forward pricing, futures notional, realized & mark-to-market P&L (pandas-backed), Monte Carlo (GBM) simulation, scenario analysis, sensitivity matrix, unit tests | ✅ Done |
| 3 | [Black-Scholes Pricer](P3-black-scholes-pricer) | European option pricing from scratch (own normal CDF via `erf`), put-call parity as a built-in correctness check | ✅ Done |
| 4 | Greeks Calculator + Visualizer | Delta, Gamma, Vega, Theta, Rho | 🔜 Planned |
| 5 | Implied Volatility Solver | Newton-Raphson / bisection on market prices | 🔜 Planned |
| 6 | Binomial Tree Pricer | American & European options via a binomial lattice | 🔜 Planned |
| 7 | Monte Carlo Option Pricer | Path simulation for exotic payoffs | 🔜 Planned |
| 8 | Volatility Smile Plotter | Implied vol across strikes and maturities | 🔜 Planned |

Each project folder is self-contained with its own README, scripts, and
saved output charts.

## Quick start

```bash
git clone <this-repo-url>
cd derivatives-pricing-projects
pip install -r requirements.txt

cd P1-options-payoff-diagram-plotter && python basic_payoff_diagrams.py
cd ../P2-forward-futures-pricer && python main.py
cd ../P3-black-scholes-pricer && python main.py
```

## Tech stack

Python, NumPy, pandas, Matplotlib, SciPy. Core references: Hull's *Options,
Futures, and Other Derivatives*, Shreve's stochastic calculus notes, and
Natenberg's *Option Pricing and Volatility*.
