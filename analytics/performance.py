import pandas as pd


def analyze_trades(trades):

    df = pd.DataFrame(trades, columns=[
        "id","symbol","side","entry","exit","quantity","pnl","timestamp"
    ])

    total_trades = len(df)

    wins = df[df["pnl"] > 0]

    losses = df[df["pnl"] <= 0]

    win_rate = len(wins) / total_trades if total_trades else 0

    total_profit = df["pnl"].sum()

    avg_profit = df["pnl"].mean()

    return {
        "total_trades": total_trades,
        "win_rate": win_rate,
        "profit": total_profit,
        "avg_trade": avg_profit
    }