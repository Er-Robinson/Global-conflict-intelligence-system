class RiskEngine:

    def __init__(self, capital=100000, risk_per_trade=0.01):

        self.capital = capital
        self.risk_per_trade = risk_per_trade
        self.daily_loss = 0
        self.max_daily_loss = capital * 0.05


    # position sizing

    def position_size(self, entry, stoploss):

        risk_amount = self.capital * self.risk_per_trade

        stop_distance = abs(entry - stoploss)

        if stop_distance == 0:
            return 0

        quantity = risk_amount / stop_distance

        return int(quantity)


    # check if trading allowed

    def can_trade(self):

        if self.daily_loss >= self.max_daily_loss:
            return False

        return True


    # update loss tracking

    def update_pnl(self, pnl):

        self.capital += pnl

        if pnl < 0:
            self.daily_loss += abs(pnl)