import numpy as np
import pandas as pd

df = pd.read_csv("prices.csv", index_col="Date", parse_dates=True)
close = df["Close"]

# 1. Trend: 50-day average above or below 200-day average
sma200 = close.rolling(200).mean()
df["trend"] = np.where(close.rolling(50).mean() > sma200, 1, -1)

# 2. Momentum: direction of the 20-day return
df["momentum"] = np.sign(close.pct_change(20))

# 3. Volume: a busy day confirms that day's direction
busy = df["Volume"] > df["Volume"].rolling(20).mean()
df["volume"] = np.where(busy, np.sign(close.diff()), 0)

# 4. Volatility: calmer than usual is positive
vol = close.pct_change().rolling(20).std()
df["volatility"] = np.where(vol <= vol.rolling(100).median(), 1, -1)

# 5. Own factor: market-hours strength vs overnight strength
intraday = df["Close"] / df["Open"] - 1
overnight = df["Open"] / close.shift(1) - 1
df["buyer_strength"] = np.sign((intraday - overnight).rolling(10).sum())

# Drop early days that lack 200 days of history
df = df[sma200.notna()].copy()

factors = ["trend", "momentum", "volume", "volatility", "buyer_strength"]
df["score"] = df[factors].sum(axis=1)
df["decision"] = np.select([df["score"] >= 2, df["score"] <= -2],
                           ["BUY", "SELL"], default="STAY OUT")

df.to_csv("signals.csv")
print(df[factors + ["score", "decision"]].tail(10))
print(df["decision"].value_counts())