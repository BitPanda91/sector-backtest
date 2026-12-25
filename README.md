# Sector Backtest: Momentum and Correlation in Indian Equity Sectors

A study of whether sector momentum works in Indian equities, and how and why correlation between sectors changes over time. It was done as input for risk-management ideas for the BITS Pilani Wall Street Club Student Investment Fund.

## Key findings

1. **Sector momentum does not beat equal-weight.** Across 9 variants (different lookbacks and numbers of sectors held), none beat an equal-weight sector portfolio on Sharpe (best 0.79 vs 0.81), and all had deeper drawdowns (−36% to −50% vs −33%).
2. **Correlation rises in selloffs.** Average pairwise correlation is about 0.68 after the Nifty falls more than 10% over 60 days, against about 0.41 after rallies. It peaked at 0.86 in 2020 and moves with volatility (+0.70). Diversification weakens exactly when it is needed.
3. **High-correlation spells are short regimes, not cycles.** The half-life is under a month and the median episode lasts about 56 days, with no repeating cycle above noise.
4. **Sector structure:** Bank, FinServ, Auto, Metal, Energy and Realty move as one cyclical bloc (Bank–FinServ is 0.96). IT, Pharma and FMCG are the diversifiers (about 0.3–0.5 with the rest). After removing market exposure, IT moves opposite to the financials (about −0.45).
5. **Not driven by oil or scheduled events.** Oil moves, RBI rate hikes and cuts, and general election results do not shift pairwise correlation beyond what random dates produce (placebo test, 300 simulations, minimum p = 0.12). Unscheduled RBI decisions alone showed nothing either.

## Implications for portfolio risk

- Stress-test portfolios assuming sector correlations rise to about 0.7, not at normal-period levels.
- Treat Bank and FinServ as a single exposure when setting sector caps.
- Keep a minimum allocation to defensives (IT, Pharma, FMCG).
- Track rolling 60-day average correlation as an early-warning indicator.

## Data

- Daily closes from Yahoo Finance (`yfinance`), August 2011 to December 2026.
- Nifty 50 plus sector indices: Bank, IT, FMCG, Pharma, Auto, Metal, Energy, Realty, Financial Services. Media was dropped for insufficient history.
- `events.csv`: RBI repo rate change dates (with size in bps) and general election result dates (2014, 2019, 2024). A few dates differ by a day between sources and are flagged in the `note` column.

## Methods

- **Momentum:** monthly rebalancing on past returns, with signals lagged one month to avoid lookahead bias.
- **Correlation regimes:** rolling 60-day average pairwise correlation, related to volatility and past returns; autocorrelation and episode analysis.
- **Pair analysis:** market-adjusted returns (residuals from a rolling 250-day beta to the Nifty), with a scan of every pair for cycles and shifts.
- **Event study:** correlation change from 30 days before to 30 days after each event, t-statistics, a Bonferroni correction for 108 tests, and a placebo test against random dates.

## Limitations

- Index-level data only, using daily closes.
- Few events, especially elections (3), so event results show direction at best.
- Rolling correlation lags the regimes it measures.

## How to run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python get_data.py        # downloads price data into data/
```

Then open `backtest.ipynb` and run all cells.

## Next steps

- Stress-correlation VaR: how much a normal VaR estimate understates losses in high-correlation periods.
- Volatility targeting on the equal-weight portfolio.
- Absorption ratio (rolling PCA) as an early-warning signal.