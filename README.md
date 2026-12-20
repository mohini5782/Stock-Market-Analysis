# Stock market analysis | Risk and return across four industries

**Mohini Patil** · Python · pandas · Matplotlib · September 30, 2015 to September 30, 2020

## Related Project

This exploratory analysis served as the foundation for a subsequent
deep learning project that investigates stock price prediction using
historical market data and feedforward neural networks.

https://github.com/mohini5782/Stock-Price-Prediction-PyTorch

How many of 24 stocks beat the S&P 500 over five years? **Six** exceeded the benchmark's 75.15% cumulative price gain. Amazon led the sample at 515.12%, followed by Microsoft at 375.21% and Apple at 319.98%.

[Executed notebook](stock_analysis.ipynb) · [Stock metrics](results/stocks.csv) · [Group metrics](results/groups.csv) · [Source data](data/Stock.csv)

## Comparing the same starting investment

![Five years of indexed price performance](charts/performance.png)

Each group starts with 100 units spread equally across six stocks. The weights drift with prices. These custom groups represent the selected companies only.

| Group | Cumulative price change | Annualized volatility | Sharpe ratio |
|---|---:|---:|---:|
| Technology | +254.52% | 24.12% | 1.14 |
| S&P 500 | +75.15% | 19.17% | 0.64 |
| Healthcare | +41.94% | 18.81% | 0.43 |
| Finance | −29.75% | 31.12% | −0.09 |
| Aviation | −41.31% | 38.43% | −0.10 |

The technology group finished at 354.52 units versus 175.15 for the benchmark. Healthcare had slightly lower volatility than the benchmark, but its cumulative gain was 33.21 percentage points smaller.

## Which stocks moved together?

![Daily return correlations](charts/correlation.png)

The [correlation matrix](results/correlations.csv) uses consecutive daily percentage changes. This measures whether prices moved together on the same days, even when their long-term trends differed.

## Reproduce the analysis

From the repository root with Python 3.12, run

```bash
python -m pip install -r requirements.txt
python analysis.py
```

Alternatively, use `python -m jupyter lab stock_analysis.ipynb`. Both versions regenerate the charts and CSV tables.

## Method and scope

- The supplied coursework CSV contains 2,517 dates from 2010 to 2020. Filtering to the original five-year study gives 1,260 unique dates with complete positive prices and 1,259 daily returns.
- Cumulative return compares the last and first prices. Annualized arithmetic mean uses 252 trading days. Volatility uses daily sample standard deviation multiplied by the square root of 252.
- Sharpe ratios use the original project's assumed annual risk-free rate of 0.75%. The analysis uses prices as supplied. Dividend and corporate-action adjustments are undocumented.
- This portfolio edition adds equal-starting-weight group comparisons and changes the original price-level correlation analysis to daily returns. Historical tickers follow the CSV. The study excludes forecasts and client recommendations.

**CHARTS**
<img width="1350" height="1200" alt="correlation" src="https://github.com/user-attachments/assets/2a8458a1-8d46-4f47-aef8-fd069db9d309" />

<img width="1500" height="750" alt="performance" src="https://github.com/user-attachments/assets/31ed288f-7f5b-4737-a418-1f40d73b99e4" />

