# Time Series Forecasting and Portfolio Optimization

Forecasts Tesla's share price with ARIMA and LSTM models, then uses the result to explore portfolios of Tesla (TSLA), the S&P 500 (SPY) and US bonds (BND). Market data covers January 2015 to January 2026.

This is a learning project, not investment advice.

## Key results

**Forecast accuracy for TSLA on the test period**

| Model | MAE | RMSE | MAPE |
|---|---|---|---|
| ARIMA | 69.52 | 82.98 | 22.57% |
| LSTM | 16.12 | 19.87 | 4.54% |

These scores are not a like-for-like comparison. ARIMA forecasts the whole test period at once, while the LSTM predicts one day ahead using recent actual prices.

**Portfolios**

| Portfolio | Expected annual return | Volatility | Sharpe ratio |
|---|---|---|---|
| Minimum volatility | About 0% | 5.3% | 0.00 |
| Maximum Sharpe | 12.6% | 17.8% | 0.71 |

The maximum Sharpe portfolio is 100% SPY. This follows from the inputs: the model's long-range Tesla forecast implies a very large loss, which should not be treated as a reliable prediction.

## What is included

| Path | Contents |
|---|---|
| `scripts/fetch_data.py` | Downloads price data from Yahoo Finance |
| `notebooks/01` to `06` | Exploration, ARIMA, LSTM, comparison, forecast and optimization |
| `data/metrics/` | Saved model scores |

## Run it

```bash
git clone https://github.com/Yodahe2021/portfolio-optimization.git
cd portfolio-optimization
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/fetch_data.py
```

Then run the notebooks in order.

## Tools

Python, pandas, pmdarima, Keras, PyPortfolioOpt, yfinance
