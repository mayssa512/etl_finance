import os
import pandas as pd
import yfinance as yf
from sqlalchemy import create_engine, text

TICKERS = ["AAPL", "MSFT", "NVDA"]

def extract():
    frames = []
    for t in TICKERS:
        df = yf.Ticker(t).history(period="2y").reset_index()
        if df.empty:
            raise ValueError(f"Aucune donnée pour {t}")
        df["ticker"] = t
        frames.append(df)
    return pd.concat(frames, ignore_index=True)

def transform(df):
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]
    df["date"] = df["date"].dt.date
    df = df.dropna(subset=["date", "close"]).sort_values(["ticker", "date"])
    close = df.groupby("ticker")["close"]
    df["daily_return"] = close.pct_change()
    df["sma_50"] = close.transform(lambda x: x.rolling(50).mean())
    df["sma_200"] = close.transform(lambda x: x.rolling(200).mean())
    df["volatility_30d"] = df.groupby("ticker")["daily_return"].transform(
        lambda x: x.rolling(30).std() * 252 ** 0.5)
    cols = ["ticker", "date", "open", "high", "low", "close", "volume",
            "daily_return", "sma_50", "sma_200", "volatility_30d"]
    return df[cols]

def validate(df):
    assert not df.duplicated(["ticker", "date"]).any(), "Doublons"
    assert (df["close"] > 0).all(), "Prix invalide"

def load(df):
    engine = create_engine(os.environ["DATABASE_URL"])
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE stock_prices RESTART IDENTITY"))
        df.to_sql("stock_prices", conn, if_exists="append", index=False)
    print(f"{len(df)} lignes chargées")

if __name__ == "__main__":
    data = transform(extract())
    validate(data)
    load(data)
