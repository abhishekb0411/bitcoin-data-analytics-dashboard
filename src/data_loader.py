# src/data_loader.py

import pandas as pd


def load_bitcoin_data(file_path: str) -> pd.DataFrame:
    """
    Loads raw Bitcoin OHLCV data from CSV or Excel,
    standardises column names, converts timestamps,
    and performs basic validation.
    """

    # Load file based on extension
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format. Use .csv or .xlsx")

    # Standardise column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Required columns check
    required_columns = [
        "open_time", "open", "high", "low", "close", "volume",
        "close_time"
    ]

    missing_cols = [col for col in required_columns if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    # Convert timestamps from milliseconds to datetime
    df["open_time"] = pd.to_datetime(df["open_time"], utc=True, errors="coerce")
    df["close_time"] = pd.to_datetime(df["close_time"], utc=True, errors="coerce")


    # Convert numeric columns
    numeric_cols = ["open", "high", "low", "close", "volume"]
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

    # Sort by time
    df = df.sort_values("open_time").reset_index(drop=True)

    return df


if __name__ == "__main__":
    import os

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, "data", "bitcoin_raw.csv")

    df = load_bitcoin_data(file_path)

    print("Data loaded successfully")
    print(df.head())
    print(df.info())