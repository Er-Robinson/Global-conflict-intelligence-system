import pandas as pd


class WalkForward:

    def __init__(self, strategy, train_size=200, test_size=50):

        self.strategy = strategy
        self.train_size = train_size
        self.test_size = test_size

        self.results = []


    def run(self, df):

        start = 0

        while start + self.train_size + self.test_size < len(df):

            train = df.iloc[start : start + self.train_size]

            test = df.iloc[start + self.train_size : start + self.train_size + self.test_size]

            pnl = self.evaluate(test)

            self.results.append(pnl)

            start += self.test_size


        return self.results


    def evaluate(self, df):

        position = None
        entry = None
        stoploss = None
        target = None

        pnl = 0

        for i in range(50, len(df)):

            data = df.iloc[:i]

            signal = self.strategy(data)

            price = data["Close"].iloc[-1]

            if position is None and signal["signal"] != "HOLD":

                position = signal["signal"]

                entry = signal["entry"]

                stoploss = signal["stoploss"]

                target = signal["target"]

                continue


            if position:

                if "BUY" in position:

                    if price <= stoploss or price >= target:

                        pnl += price - entry

                        position = None


                if "SELL" in position:

                    if price >= stoploss or price <= target:

                        pnl += entry - price

                        position = None


        return pnl