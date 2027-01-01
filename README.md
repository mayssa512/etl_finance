# ETL Finance : suivi quotidien d'actions

[![Ouvrir le dashboard](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://etlfinance-xfj8fvt4pxr6mzgjxgbp8j.streamlit.app/)

[![Aperçu du dashboard](dashboard.png)](https://etlfinance-xfj8fvt4pxr6mzgjxgbp8j.streamlit.app/)

## Objectif
Collecter automatiquement les cours d'AAPL, MSFT et NVDA, calculer des indicateurs et les visualiser.

## Architecture
yfinance → Python (pandas) → PostgreSQL (Neon) → Streamlit

Automatisation : GitHub Actions, du lundi au vendredi.

## Indicateurs
Rendement journalier, moyennes mobiles 50 et 200 jours, volatilité sur 30 jours.
