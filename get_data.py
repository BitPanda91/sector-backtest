import yfinance as yf
import os
import pandas as pd

# Yahoo Finance codes for Nifty indices
tickers = {
    "NIFTY50":  "^NSEI",
    "BANK":     "^NSEBANK",
    "IT":       "^CNXIT",
    "FMCG":     "^CNXFMCG",
    "PHARMA":   "^CNXPHARMA",
    "AUTO":     "^CNXAUTO",
    "METAL":    "^CNXMETAL",
    "ENERGY":   "^CNXENERGY",
    "REALTY":   "^CNXREALTY",
    "MEDIA":    "^CNXMEDIA",
    "FINSERV":  "NIFTY_FIN_SERVICE.NS",
}

os.makedirs("data", exist_ok=True)

for name, code in tickers.items():
    df = yf.download(code, start="2008-01-01", progress=False, auto_adjust=False)
    if df.empty or len(df) < 100:
        print(f"{name:8s} ({code}): too little data ({len(df)} rows), get it from niftyindices.com")
        continue
    close = df["Close"]
    if isinstance(close, pd.DataFrame):      # yfinance sometimes returns a 1-column table
        close = close.iloc[:, 0]
    close = close.rename("Close")
    close.to_csv(f"data/{name}.csv", index_label="Date")
    print(f"{name:8s} ({code}): {len(close)} days, from {close.index[0].date()} to {close.index[-1].date()}")
    