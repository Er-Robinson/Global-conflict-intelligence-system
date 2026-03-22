import pandas as pd


# ---------- Fix dataframe ----------

def prepare_dataframe(df):

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df


# ---------- Momentum ----------

def calculate_momentum(df):

    df = prepare_dataframe(df)

    returns = df["Close"].pct_change()

    momentum = returns.mean()

    return float(momentum)


# ---------- Volume spike ----------

def volume_spike(df):

    df = prepare_dataframe(df)

    avg_volume = df["Volume"].rolling(10).mean()

    spike = df["Volume"].iloc[-1] / avg_volume.iloc[-1]

    return float(spike)


# ---------- Volatility filter ----------

def volatility_filter(df):

    df = prepare_dataframe(df)

    high = df["High"].max()
    low = df["Low"].min()
    close = df["Close"].iloc[-1]

    volatility = (high - low) / close

    return float(volatility)


# ---------- Market Scan ----------

def scan_market(data_dict):

    results = []

    for symbol, df in data_dict.items():

        df = prepare_dataframe(df)

        momentum = calculate_momentum(df)
        volume = volume_spike(df)
        volatility = volatility_filter(df)

        # Skip highly volatile stocks
        if volatility > 0.05:
            continue

        score = momentum * volume

        results.append({
            "symbol": symbol,
            "momentum": momentum,
            "volume_spike": volume,
            "volatility": volatility,
            "score": score
        })

    ranked = sorted(results, key=lambda x: x["score"], reverse=True)

    return ranked