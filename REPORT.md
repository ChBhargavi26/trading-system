# 5-Factor Trading System: Design and Results

**Product:** NIFTYBEES (NSE), daily data from 2020. Long only.

## Factors (each votes +1, 0 or -1)

| Factor | Rule | Reason |
|---|---|---|
| Trend | 50-day vs 200-day average | Avoid buying against the long trend |
| Momentum | 20-day return | Recent moves may continue |
| Volume | Above-average volume confirms the day's direction | Busy moves may carry more weight |
| Volatility | Calmer than its 100-day median is positive | Turbulent periods are riskier |
| Buyer strength (custom) | Market-hours minus overnight returns, 10 days | Separates trading-session demand from opening gaps |

**Decision:** buy at +2 or more, sell at -2 or less. Orders fill at the next open.

**Risk:** size aims at 1% of capital loss per trade (about 19% invested), 5% stop, 2% monthly target, permanent halt after a 10% fall from peak. Cost: 0.1% per side.

## Results

| | Before 2026 | 2026 test |
|---|---|---|
| Total return | -4.31% | -1.09% |
| Buy and hold (100% invested, no costs) | 127.16% | -2.59% |
| Largest drawdown | -10.41% | -1.24% |
| Trades | 13 | 3 |
| Win rate | 7.69% | 0.00% |
| Months meeting 2% target | 1 of 63 | 0 of 12 |
| Halted | Yes, in 2021 | No |

**The system shows no proven edge.** It lost money in both periods. Losing less than buy and hold in 2026 is not evidence of skill: it made only 3 trades with about 19% of capital.

**Factor test** (before 2026, halt off): all factors returned -18.25%. Removing trend improved this to -14.22%. Removing any other factor made it worse (-21.16% to -22.13%). All versions lost money, so these are only hints.

## Limits
- One ETF, one set of thresholds, few trades.
- Gaps can push losses past the stop and the overall limit.
- Yahoo Finance data was not checked against exchange data.
- Comparison with buy and hold is not like for like.

## Left out, and why
Short selling, more assets, live data and parameter tuning: there were only 24 hours, and tuning on weak results risks overfitting.

## AI log
- **Used AI for:** choosing the problem, suggesting the factors (including the custom one) and rules, writing the code and drafting this page.
- **What went wrong:** the first backtest halted for good in 2021, leaving later years flat. `st.line_chart` was blocked by Windows Application Control.
- **What changed:** kept the halt and added a separate research run without it. Switched the chart to Matplotlib.