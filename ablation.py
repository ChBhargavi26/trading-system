import pandas as pd
from backtest import run, FACTORS, CAPITAL, TEST_START

df = pd.read_csv("signals.csv", index_col="Date", parse_dates=True)
df = df[df.index < TEST_START]

rows = []
for removed in [None] + FACTORS:
    used = [f for f in FACTORS if f != removed]
    curve, trades, _ = run(df, used, max_dd=1)  # research only: no halt
    rows.append({
        "removed": removed or "nothing",
        "return %": (curve.iloc[-1] / CAPITAL - 1) * 100,
        "drawdown %": (curve / curve.cummax().clip(lower=CAPITAL) - 1).min() * 100,
        "trades": len(trades),
    })

result = pd.DataFrame(rows).round(2)
print(result.to_string(index=False))
result.to_csv("ablation.csv", index=False)