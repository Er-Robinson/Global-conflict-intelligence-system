def score_stock(df, strategy_signal):

    score = 0

    # Momentum
    returns = df["Close"].pct_change().mean()
    score += returns * 100

    # Volume spike
    score += df["volume_spike"].iloc[-1]

    # Trend
    if df["ema9"].iloc[-1] > df["ema20"].iloc[-1]:
        score += 2

    # VWAP strength
    if df["Close"].iloc[-1] > df["vwap"].iloc[-1]:
        score += 2

    # Strategy confirmation
    if strategy_signal["signal"] != "HOLD":
        score += 5

    return score


def rank_stocks(data, compute_features, strategy):

    rankings = []

    for symbol, df in data.items():

        df = compute_features(df)

        signal = strategy(df)

        score = score_stock(df, signal)

        rankings.append({
            "symbol": symbol,
            "score": score,
            "signal": signal
        })

    rankings = sorted(rankings, key=lambda x: x["score"], reverse=True)

    return rankings