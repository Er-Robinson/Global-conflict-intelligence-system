import pandas as pd


class PaperTrader:

    def __init__(self, capital=100000):

        self.capital = capital
        self.position = None
        self.entry_price = None
        self.stoploss = None
        self.target = None
        self.trades = []


    # ---------- Open Trade ----------

    def open_trade(self, symbol, signal):

        if signal["signal"] == "HOLD":
            return

        self.position = signal["signal"]
        self.entry_price = signal["entry"]
        self.stoploss = signal["stoploss"]
        self.target = signal["target"]

        print(f"\nOpened Trade {symbol}")
        print(signal)


    # ---------- Monitor Trade ----------

    def check_exit(self, symbol, price):

        if self.position is None:
            return


        # BUY positions

        if "BUY" in self.position:

            if price <= self.stoploss:

                self.close_trade(symbol, price, "STOPLOSS")

            elif price >= self.target:

                self.close_trade(symbol, price, "TARGET")


        # SELL positions

        if "SELL" in self.position:

            if price >= self.stoploss:

                self.close_trade(symbol, price, "STOPLOSS")

            elif price <= self.target:

                self.close_trade(symbol, price, "TARGET")


    # ---------- Close Trade ----------

    def close_trade(self, symbol, price, reason):

        pnl = 0

        if "BUY" in self.position:
            pnl = price - self.entry_price

        if "SELL" in self.position:
            pnl = self.entry_price - price


        self.capital += pnl

        trade = {
            "symbol": symbol,
            "entry": self.entry_price,
            "exit": price,
            "pnl": pnl,
            "reason": reason
        }

        self.trades.append(trade)

        print("\nTrade Closed")
        print(trade)

        self.position = None