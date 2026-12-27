import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from backtest import run, FACTORS, TEST_START

st.title("5-Factor Trading Decision System")
st.caption("NIFTYBEES, daily data. Historical simulation only.")

df = pd.read_csv("signals.csv", index_col="Date", parse_dates=True)

st.header("Decision for a chosen day")
day = st.selectbox("Date", df.index[::-1], format_func=lambda d: f"{d:%d %b %Y}")
row = df.loc[day]
st.metric("Signal", row["decision"], f"score {row['score']:.0f}",
          delta_color="off")
st.table(pd.DataFrame({"vote": row[FACTORS].astype(int)}))
st.caption("Buy at +2 or more, sell a holding at -2 or less. "
           "Risk rules can override. Orders fill at the next open.")

st.header("Backtest")
period = st.radio("Period", ["Earlier data (before 2026)", "Unseen test (2026)"])
test = period.startswith("Unseen")
data = df[df.index >= TEST_START] if test else df[df.index < TEST_START]
curve, trades, halted = run(data)
fig, ax = plt.subplots()
ax.plot(curve.index, curve.values)
ax.set_ylabel("Account value")
fig.autofmt_xdate()
st.pyplot(fig)
if halted:
    st.warning("Trading halted: the maximum overall loss limit was reached.")
st.dataframe(trades)

st.header("Factor removal test (before 2026, no overall halt)")
st.dataframe(pd.read_csv("ablation.csv"), hide_index=True)