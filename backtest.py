import sys
import pandas as pd

CAPITAL = 100_000
COST = 0.001      # 0.1% per side (assumed fees + slippage)
RISK = 0.01       # aim to lose at most 1% of capital per trade
STOP = 0.05       # stop loss 5% below entry
TARGET = 0.02     # monthly profit target
MAX_DD = 0.10     # halt after 10% fall from peak
TEST_START = "2026-01-01"   # unseen until the final test
FACTORS = ["trend", "momentum", "volume", "volatility", "buyer_strength"]

def run(data, factors=FACTORS, max_dd=MAX_DD):
    cash, shares, peak = CAPITAL, 0, CAPITAL
    equity, month, halted, order = CAPITAL, None, False, None
    trades, curve = [], {}

    def sell(date, price, why):
        nonlocal cash, shares
        proceeds = shares * price * (1 - COST)
        cash += proceeds
        trades[-1].update(exit_date=date, exit=price, exit_reason=why,
                          profit=proceeds - trades[-1]["paid"])
        shares = 0

    for date, row in data.iterrows():
        if date.strftime("%Y-%m") != month:
            month, month_start, target_hit = date.strftime("%Y-%m"), equity, False

        # Yesterday's decision is filled at today's open
        if order and order[0] == "BUY":
            value = cash * RISK / (STOP + 2 * COST)
            shares = int(value / row["Open"])
            paid = shares * row["Open"] * (1 + COST)
            cash -= paid
            stop = row["Open"] * (1 - STOP)
            trades.append({"entry_date": date, "entry": row["Open"],
                           "shares": shares, "paid": paid,
                           "entry_reason": order[1]})
        elif order:
            sell(date, row["Open"], order[1])
        order = None

        if shares and row["Low"] <= stop:
            sell(date, min(row["Open"], stop), "stop loss")

        equity = cash + shares * row["Close"]
        curve[date] = equity
        peak = max(peak, equity)
        halted = halted or equity <= peak * (1 - max_dd)
        target_hit = target_hit or equity >= month_start * (1 + TARGET)

        score = row[factors].sum()
        why = f"score {score:.0f}: " + ", ".join(f"{f}={row[f]:.0f}" for f in factors)
        if shares:
            if halted:
                order = ("SELL", "max overall loss")
            elif target_hit:
                order = ("SELL", "monthly target reached")
            elif score <= -2:
                order = ("SELL", why)
        elif score >= 2 and not halted and not target_hit:
            order = ("BUY", why)

    if shares:
        sell(date, row["Close"], "end of test")
        curve[date] = cash
    return pd.Series(curve), pd.DataFrame(trades), halted

def report(data):
    curve, trades, halted = run(data)
    for name, fmt in [("Monthly", "%Y-%m"), ("Yearly", "%Y")]:
        end = curve.groupby(curve.index.strftime(fmt)).last()
        returns = end / end.shift(1).fillna(CAPITAL) - 1
        print(f"\n{name} returns (%):\n{(returns * 100).round(2).to_string()}")
        if name == "Monthly":
            hits = f"{(returns >= TARGET).sum()} of {len(returns)}"

    drawdown = (curve / curve.cummax().clip(lower=CAPITAL) - 1).min()
    hold = data["Close"].iloc[-1] / data["Open"].iloc[0] - 1
    print(f"\nTotal return: {curve.iloc[-1] / CAPITAL - 1:.2%}")
    print(f"Buy and hold (100% invested, no costs): {hold:.2%}")
    print(f"Largest drawdown: {drawdown:.2%}")
    print(f"Months meeting target: {hits}")
    print(f"Trading halted: {halted}")
    if len(trades):
        print(f"Trades: {len(trades)}")
        print(f"Win rate: {(trades['profit'] > 0).mean():.2%}")
        print(f"Worst trade: {trades['profit'].min():.0f}")
        trades.to_csv("trades.csv", index=False)

if __name__ == "__main__":
    df = pd.read_csv("signals.csv", index_col="Date", parse_dates=True)
    final = "final" in sys.argv
    report(df[df.index >= TEST_START] if final else df[df.index < TEST_START])