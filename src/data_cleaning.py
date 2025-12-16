# src/data_cleaning.py

import pandas as pd


def clean_bitcoin_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans Bitcoin OHLCV data by enforcing data integrity rules.
    """

    # Drop non-analytical column
    if "ignore" in df.columns:
        df = df.drop(columns=["ignore"])

    # Drop rows with missing critical values
    critical_cols = ["open", "high", "low", "close", "volume"]
    df = df.dropna(subset=critical_cols)

    # Remove zero or negative volume rows
    df = df[df["volume"] > 0]

    # Enforce OHLC integrity: low <= open/close <= high
    df = df[
        (df["low"] <= df["open"]) &
        (df["low"] <= df["close"]) &
        (df["high"] >= df["open"]) &
        (df["high"] >= df["close"])
    ]

    # Reset index after filtering
    df = df.reset_index(drop=True)

    return df


if __name__ == "__main__":
    from data_loader import load_bitcoin_data
    import os

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_path = os.path.join(BASE_DIR, "data", "bitcoin_raw.csv")
    output_path = os.path.join(BASE_DIR, "data", "bitcoin_cleaned.csv")

    df_raw = load_bitcoin_data(raw_path)
    df_clean = clean_bitcoin_data(df_raw)

    df_clean.to_csv(output_path, index=False)

    print("Data cleaning completed")
    print(f"Rows before: {len(df_raw)}")
    print(f"Rows after : {len(df_clean)}")