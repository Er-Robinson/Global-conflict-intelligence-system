import pandas as pd
import numpy as np


# ---------- Fix dataframe ----------

def prepare_dataframe(df):

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df


# ---------- EMA ----------

def add_ema(df):

    df["ema9"] = df["Close"].ewm(span=9).mean()
    df["ema20"] = df["Close"].ewm(span=20).mean()

    return df


# ---------- VWAP ----------

def add_vwap(df):

    df["vwap"] = (df["Close"] * df["Volume"]).cumsum() / df["Volume"].cumsum()

    return df


# ---------- ATR ----------

def add_atr(df, period=10):

    high_low = df["High"] - df["Low"]
    high_close = np.abs(df["High"] - df["Close"].shift())
    low_close = np.abs(df["Low"] - df["Close"].shift())

    ranges = pd.concat([high_low, high_close, low_close], axis=1)

    true_range = ranges.max(axis=1)

    df["atr"] = true_range.rolling(period).mean()

    return df


# ---------- Supertrend ----------

def add_supertrend(df, period=10, multiplier=3):

    df = add_atr(df, period)

    hl2 = (df["High"] + df["Low"]) / 2

    df["upperband"] = hl2 + (multiplier * df["atr"])
    df["lowerband"] = hl2 - (multiplier * df["atr"])

    supertrend = [True]

    for i in range(1, len(df)):

        if df["Close"].iloc[i] > df["upperband"].iloc[i-1]:
            supertrend.append(True)

        elif df["Close"].iloc[i] < df["lowerband"].iloc[i-1]:
            supertrend.append(False)

        else:
            supertrend.append(supertrend[i-1])

    df["supertrend"] = supertrend

    return df


# ---------- Volume Spike ----------

def add_volume_features(df):

    df["avg_volume"] = df["Volume"].rolling(10).mean()

    df["volume_spike"] = df["Volume"] / df["avg_volume"]

    return df


# ---------- Feature Pipeline ----------

def compute_features(df):

    df = prepare_dataframe(df)

    df = add_ema(df)

    df = add_vwap(df)

    df = add_supertrend(df)

    df = add_volume_features(df)

    return df