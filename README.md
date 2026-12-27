# 5-Factor Trading Decision System

Decides BUY, SELL (exit) or STAY OUT for NIFTYBEES (NSE ETF) from daily data, and backtests those decisions. Historical simulation only, no real money.

## Setup (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Mac or Linux, activate with `source venv/bin/activate`.

## Run

`prices.csv` is included, so start here:

```powershell
python factors.py          # factors and decisions -> signals.csv
python backtest.py         # data before 2026
python backtest.py final   # 2026 test period
python ablation.py         # remove one factor at a time
streamlit run app.py       # demo
```

`python data.py` downloads the prices again from Yahoo Finance. Revised data may change the results.

## Files

| File | Purpose |
|---|---|
| `data.py` | Download prices |
| `factors.py` | Five factors and decision engine |
| `backtest.py` | Strategy, risk rules and report |
| `ablation.py` | Factor removal test |
| `app.py` | Demo screen |
| `report_train.txt`, `report_final.txt` | Backtest reports with profit by period |
| `REPORT.md` | Design, limits and AI log |