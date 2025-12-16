# dashboard/app.py

import streamlit as st
import pandas as pd
import os
import sys
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from src.data_loader import load_bitcoin_data
from src.data_cleaning import clean_bitcoin_data
from src.feature_engineering import add_features
from src.visualizations import (
    price_with_moving_averages,
    daily_returns_distribution,
    rolling_volatility,
    drawdown_chart
)

# Page config
st.set_page_config(
    page_title="Bitcoin Market Analytics Dashboard",
    layout="wide"
)

st.title("📊 Bitcoin Market Analytics Dashboard")
st.markdown("End-to-end data analytics and visualization using Python")

# Resolve project root safely
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data", "bitcoin_raw.csv")

# Load and process data
df = load_bitcoin_data(data_path)
df = clean_bitcoin_data(df)
df = add_features(df)

# Sidebar controls
st.sidebar.header("Controls")

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["open_time"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["open_time"].max().date()
)

# Filter data
mask = (
    (df["open_time"].dt.date >= start_date) &
    (df["open_time"].dt.date <= end_date)
)
df_filtered = df.loc[mask]

# KPI section
st.subheader("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Latest Price",
    f"${df_filtered['close'].iloc[-1]:,.2f}"
)

col2.metric(
    "Total Return",
    f"{(df_filtered['cumulative_return'].iloc[-1] - 1) * 100:.2f}%"
)

col3.metric(
    "30D Volatility",
    f"{df_filtered['volatility_30'].iloc[-1]:.4f}"
)

col4.metric(
    "Max Drawdown",
    f"{df_filtered['drawdown'].min() * 100:.2f}%"
)

# Charts
st.subheader("Price & Trend Analysis")
st.plotly_chart(price_with_moving_averages(df_filtered), use_container_width=True)

st.subheader("Returns Distribution")
st.plotly_chart(daily_returns_distribution(df_filtered), use_container_width=True)

st.subheader("Risk Metrics")
col5, col6 = st.columns(2)

with col5:
    st.plotly_chart(rolling_volatility(df_filtered), use_container_width=True)

with col6:
    st.plotly_chart(drawdown_chart(df_filtered), use_container_width=True)
