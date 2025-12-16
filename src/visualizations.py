# src/visualizations.py

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def price_with_moving_averages(df: pd.DataFrame):
    """
    Price chart with moving averages.
    """
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["open_time"],
        y=df["close"],
        mode="lines",
        name="Close Price"
    ))

    fig.add_trace(go.Scatter(
        x=df["open_time"],
        y=df["ma_7"],
        mode="lines",
        name="MA 7"
    ))

    fig.add_trace(go.Scatter(
        x=df["open_time"],
        y=df["ma_30"],
        mode="lines",
        name="MA 30"
    ))

    fig.add_trace(go.Scatter(
        x=df["open_time"],
        y=df["ma_90"],
        mode="lines",
        name="MA 90"
    ))

    fig.update_layout(
        title="Bitcoin Price with Moving Averages",
        xaxis_title="Date",
        yaxis_title="Price",
        template="plotly_dark"
    )

    return fig


def daily_returns_distribution(df: pd.DataFrame):
    """
    Histogram of daily returns.
    """
    fig = px.histogram(
        df,
        x="daily_return",
        nbins=100,
        title="Distribution of Daily Returns",
        template="plotly_dark"
    )

    fig.update_layout(
        xaxis_title="Daily Return",
        yaxis_title="Frequency"
    )

    return fig


def rolling_volatility(df: pd.DataFrame):
    """
    Rolling volatility over time.
    """
    fig = px.line(
        df,
        x="open_time",
        y="volatility_30",
        title="30-Day Rolling Volatility",
        template="plotly_dark"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Volatility"
    )

    return fig


def drawdown_chart(df: pd.DataFrame):
    """
    Drawdown curve.
    """
    fig = px.area(
        df,
        x="open_time",
        y="drawdown",
        title="Bitcoin Drawdown",
        template="plotly_dark"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Drawdown"
    )

    return fig


if __name__ == "__main__":
    from data_loader import load_bitcoin_data
    from data_cleaning import clean_bitcoin_data
    from feature_engineering import add_features
    import os

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(BASE_DIR, "data", "bitcoin_raw.csv")

    df = load_bitcoin_data(data_path)
    df = clean_bitcoin_data(df)
    df = add_features(df)

    # Generate figures (for testing only)
    price_fig = price_with_moving_averages(df)
    returns_fig = daily_returns_distribution(df)
    vol_fig = rolling_volatility(df)
    dd_fig = drawdown_chart(df)

    price_fig.show()
    returns_fig.show()
    vol_fig.show()
    dd_fig.show()