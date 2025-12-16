# Bitcoin Market Analytics Dashboard

## Project Overview
This project delivers an end-to-end Python data analytics and visualization dashboard focused on Bitcoin market behavior. Raw OHLCV price data (2018–2025) is transformed through a structured analytics pipeline and presented via an interactive Streamlit dashboard. The objective is to demonstrate real-world data analytics workflow, not just charting.

---

## Objectives
- Convert raw Bitcoin market data into analytics-ready features
- Analyse price trends, volatility regimes, and drawdowns
- Build an interactive dashboard for exploratory market analysis
- Showcase production-style Python data analytics practices

---

## Dataset
- Asset: Bitcoin (BTC)
- Frequency: Daily
- Period: 2018–2025
- Data Type: OHLCV (Open, High, Low, Close, Volume)
- Source: Binance-style historical market data export

---

## Tech Stack
- Python
- Pandas & NumPy (data processing)
- Plotly (interactive visualizations)
- Streamlit (dashboard framework)

---

## Project Structure
bitcoin-data-analytics-dashboard/
│
├── data/
│   ├── bitcoin_raw.csv
│   ├── bitcoin_cleaned.csv
│   └── bitcoin_features.csv
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   └── visualizations.py
│
├── dashboard/
│   └── app.py
│
├── requirements.txt
└── README.md

---

## Key Features
- Price trend visualization with 7, 30, and 90-day moving averages
- Daily and log return analysis
- Rolling volatility measurement
- Maximum drawdown analysis
- Interactive date filtering and KPI summary

---

## How to Run Locally
1. Clone the repository

2. Install dependencies


3. Run the dashboard


---

## Insights & Observations
- Bitcoin exhibits clear long-term trend regimes punctuated by high-volatility phases
- Volatility clustering is evident during market stress periods
- Drawdown analysis highlights asymmetric downside risk during corrections

---

## Future Enhancements
- Technical indicators (RSI, MACD)
- Forecasting models (ARIMA / LSTM)
- Deployment to Streamlit Cloud
- Multi-asset comparison

---

## Disclaimer
This project is for educational and analytical purposes only and does not constitute financial advice.
