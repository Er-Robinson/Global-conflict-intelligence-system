import pandas as pd


# ---------- Opening Range Breakout ----------

def opening_range_breakout(df):

    first_5 = df.iloc[:5]

    high = first_5["High"].max()
    low = first_5["Low"].min()

    price = df["Close"].iloc[-1]

    if price > high:
        return "ORB_BUY"

    if price < low:
        return "ORB_SELL"

    return None


# ---------- VWAP Reclaim ----------

def vwap_reclaim(df):

    price = df["Close"].iloc[-1]
    vwap = df["vwap"].iloc[-1]

    prev_price = df["Close"].iloc[-2]

    if prev_price < vwap and price > vwap:
        return "VWAP_RECLAIM_BUY"

    if prev_price > vwap and price < vwap:
        return "VWAP_RECLAIM_SELL"

    return None


# ---------- EMA Pullback ----------

def ema_pullback(df):

    price = df["Close"].iloc[-1]

    ema9 = df["ema9"].iloc[-1]
    ema20 = df["ema20"].iloc[-1]

    if price > ema9 and ema9 > ema20:
        return "EMA_PULLBACK_BUY"

    if price < ema9 and ema9 < ema20:
        return "EMA_PULLBACK_SELL"

    return None


# ---------- Volume Breakout ----------

def volume_breakout(df):

    volume = df["Volume"].iloc[-1]
    avg_volume = df["Volume"].rolling(10).mean().iloc[-1]

    if volume > avg_volume * 2:
        return "VOLUME_SPIKE"

    return None


# ---------- Liquidity Sweep ----------

def liquidity_sweep(df):

    prev_high = df["High"].iloc[-2]
    prev_low = df["Low"].iloc[-2]

    high = df["High"].iloc[-1]
    low = df["Low"].iloc[-1]

    close = df["Close"].iloc[-1]

    if high > prev_high and close < prev_high:
        return "LIQUIDITY_SWEEP_SELL"

    if low < prev_low and close > prev_low:
        return "LIQUIDITY_SWEEP_BUY"

    return None


# ---------- Pattern Engine ----------

def detect_patterns(df):

    patterns = []

    checks = [
        opening_range_breakout,
        vwap_reclaim,
        ema_pullback,
        volume_breakout,
        liquidity_sweep
    ]

    for check in checks:

        result = check(df)

        if result:
            patterns.append(result)

    return patterns