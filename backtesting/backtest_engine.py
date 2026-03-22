import pandas as pd


class Backtester:

    def __init__(self, strategy):

        self.strategy = strategy
        self.trades = []


    def run(self, df):

        position = None
        entry = None
        stoploss = None
        target = None

        for i in range(50, len(df)):

            data = df.iloc[:i]

            signal = self.strategy(data)

            price = data["Close"].iloc[-1]


            # open trade

            if position is None and signal["signal"] != "HOLD":

                position = signal["signal"]
                entry = signal["entry"]
                stoploss = signal["stoploss"]
                target = signal["target"]

                continue


            # manage trade

            if position:

                if "BUY" in position:

                    if price <= stoploss or price >= target:

                        pnl = price - entry

                        self.trades.append(pnl)

                        position = None


                if "SELL" in position:

                    if price >= stoploss or price <= target:

                        pnl = entry - price

                        self.trades.append(pnl)

                        position = None


        return self.trades


    def performance(self):

        if len(self.trades) == 0:

            return {"trades": 0}


        wins = [t for t in self.trades if t > 0]

        losses = [t for t in self.trades if t <= 0]

        win_rate = len(wins) / len(self.trades)

        profit = sum(self.trades)

        return {

            "total_trades": len(self.trades),

            "win_rate": win_rate,

            "profit": profit

        }