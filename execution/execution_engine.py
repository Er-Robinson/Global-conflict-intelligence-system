class ExecutionEngine:

    def __init__(self, paper=True):

        self.paper = paper


    def place_order(self, symbol, side, quantity, price):

        order = {
            "symbol": symbol,
            "side": side,
            "quantity": quantity,
            "price": price
        }

        if self.paper:
            print("\n[PAPER ORDER]")
            print(order)
            return order

        else:
            return self.live_order(order)


    def live_order(self, order):

        # broker API integration will go here
        print("\n[LIVE ORDER SENT]")
        print(order)

        return order