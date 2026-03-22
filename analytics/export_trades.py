import pandas as pd

def export_trades(trades):

    df = pd.DataFrame(trades, columns=[
        "id","symbol","side","entry","exit","quantity","pnl","timestamp"
    ])

    df.to_csv("trade_history.csv", index=False)

    print("Trades exported to trade_history.csv")