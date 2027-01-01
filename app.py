import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

st.title("Suivi des actions")

@st.cache_data(ttl=3600)
def charger():
    engine = create_engine(st.secrets["DATABASE_URL"])
    return pd.read_sql("SELECT * FROM stock_prices ORDER BY date", engine)

df = charger()
ticker = st.selectbox("Action", sorted(df["ticker"].unique()))
d = df[df["ticker"] == ticker].set_index("date")

st.metric("Dernier cours (USD)", f"{d['close'].iloc[-1]:.2f}",
          f"{d['daily_return'].iloc[-1]:.2%}")
st.subheader("Cours et moyennes mobiles")
st.line_chart(d[["close", "sma_50", "sma_200"]])
st.subheader("Volatilité sur 30 jours")
st.line_chart(d["volatility_30d"])
