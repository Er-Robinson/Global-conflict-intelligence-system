import pandas as pd


# ---------- Trend Check ----------

def trend_confirmation(df):

    bullish = (
        df["Close"].iloc[-1] > df["ema9"].iloc[-1] and
        df["ema9"].iloc[-1] > df["ema20"].iloc[-1] and
        df["supertrend"].iloc[-1] == True
    )

    bearish = (
        df["Close"].iloc[-1] < df["ema9"].iloc[-1] and
        df["ema9"].iloc[-1] < df["ema20"].iloc[-1] and
        df["supertrend"].iloc[-1] == False
    )

    return bullish, bearish


# ---------- Volume ----------

def volume_confirmation(df):

    return df["volume_spike"].iloc[-1] > 1.2


# ---------- Fibonacci Levels ----------

def fibonacci_levels(df):

    high = df["High"].max()
    low = df["Low"].min()

    diff = high - low

    fib618 = high - diff * 0.618
    fib702 = high - diff * 0.702
    fib1618 = high + diff * 0.618

    return fib618, fib702, fib1618


# ---------- Breakout ----------

def breakout_signal(df):

    high = df["High"].max()
    low = df["Low"].min()

    price = df["Close"].iloc[-1]

    breakout_up = price > high
    breakout_down = price < low

    return breakout_up, breakout_down


# ---------- Pullback Zone ----------

def pullback_zone(df):

    fib618, fib702, fib1618 = fibonacci_levels(df)

    price = df["Close"].iloc[-1]

    buy_zone = fib702 <= price <= fib618
    sell_zone = fib618 <= price <= fib702

    return buy_zone, sell_zone, fib1618


# ---------- Stoploss ----------

def stoploss(entry, side):

    if side == "BUY":
        return entry * 0.98

    if side == "SELL":
        return entry * 1.02


# ---------- MAIN STRATEGY ----------

def robin_intraday_strategy(df):

    bullish, bearish = trend_confirmation(df)

    volume_ok = volume_confirmation(df)

    breakout_up, breakout_down = breakout_signal(df)

    buy_zone, sell_zone, target = pullback_zone(df)

    price = df["Close"].iloc[-1]


    # BUY BREAKOUT

    if bullish and volume_ok and breakout_up:

        return {
            "signal": "BUY_BREAKOUT",
            "entry": price,
            "stoploss": stoploss(price, "BUY"),
            "target": target
        }


    # BUY PULLBACK

    if bullish and volume_ok and buy_zone:

        return {
            "signal": "BUY_PULLBACK",
            "entry": price,
            "stoploss": stoploss(price, "BUY"),
            "target": target
        }


    # SELL BREAKOUT

    if bearish and volume_ok and breakout_down:

        return {
            "signal": "SELL_BREAKOUT",
            "entry": price,
            "stoploss": stoploss(price, "SELL"),
            "target": target
        }


    # SELL PULLBACK

    if bearish and volume_ok and sell_zone:

        return {
            "signal": "SELL_PULLBACK",
            "entry": price,
            "stoploss": stoploss(price, "SELL"),
            "target": target
        }


    return {"signal": "HOLD"}