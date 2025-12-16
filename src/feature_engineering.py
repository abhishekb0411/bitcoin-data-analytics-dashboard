# src/feature_engineering.py

import pandas as pd
import numpy as np


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds financial analytics features to Bitcoin OHLCV data.
    """

    df = df.copy()

    # Simple daily returns
    df["daily_return"] = df["close"].pct_change()

    # Log returns (preferred for analytics)
    df["log_return"] = np.log(df["close"] / df["close"].shift(1))

    # Rolling moving averages
    df["ma_7"] = df["close"].rolling(window=7).mean()
    df["ma_30"] = df["close"].rolling(window=30).mean()
    df["ma_90"] = df["close"].rolling(window=90).mean()

    # Rolling volatility (30-day)
    df["volatility_30"] = df["log_return"].rolling(window=30).std()

    # Cumulative returns
    df["cumulative_return"] = (1 + df["daily_return"]).cumprod()

    # Drawdown
    rolling_max = df["cumulative_return"].cummax()
    df["drawdown"] = (df["cumulative_return"] / rolling_max) - 1

    return df


if __name__ == "__main__":
    from data_loader import load_bitcoin_data
    from data_cleaning import clean_bitcoin_data
    import os

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_path = os.path.join(BASE_DIR, "data", "bitcoin_raw.csv")
    output_path = os.path.join(BASE_DIR, "data", "bitcoin_features.csv")

    df_raw = load_bitcoin_data(raw_path)
    df_clean = clean_bitcoin_data(df_raw)
    df_features = add_features(df_clean)

    df_features.to_csv(output_path, index=False)

    print("Feature engineering completed")
    print(df_features[[
        "close", "daily_return", "log_return",
        "ma_7", "ma_30", "volatility_30", "drawdown"
    ]].tail())