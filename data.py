import yfinance as yf

df = yf.download("NIFTYBEES.NS", start="2020-01-01", end="2026-12-26",
                 auto_adjust=True, multi_level_index=False)

if df.empty:
    raise SystemExit("No data downloaded. Check your internet and retry.")

df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
df.to_csv("prices.csv")

print(df.head())
print(df.tail())
print("Rows:", len(df))

# Large one-day moves can mean bad data
change = df["Close"].pct_change()
print("Suspicious days:")
print(change[change.abs() > 0.10])