import schedule
import time

from data_pipeline.market_data import fetch_multiple
from data_pipeline.nse_universe import get_nse_universe

from features.feature_engine import compute_features
from strategies.robin_strategy import robin_strategy

from risk.risk_engine import RiskEngine
from execution.execution_engine import ExecutionEngine
from database.trade_db import TradeDB


symbols = get_nse_universe()

risk = RiskEngine()
execution = ExecutionEngine(paper=True)
db = TradeDB()


def run_scan():

    print("\nScanning Market...\n")

    data = fetch_multiple(symbols)

    for symbol, df in data.items():

        df = compute_features(df)

        signal = robin_strategy(df)

        if signal["signal"] == "HOLD":
            continue

        entry = signal["entry"]
        stoploss = signal["stoploss"]

        qty = risk.position_size(entry, stoploss)

        order = execution.place_order(
            symbol=symbol,
            side=signal["signal"],
            quantity=qty,
            price=entry
        )

        # simulate exit for now
        exit_price = df["Close"].iloc[-1]

        db.log_trade(
            symbol,
            signal["signal"],
            entry,
            exit_price,
            qty
        )

    print("Scan Complete")


schedule.every(1).minutes.do(run_scan)


while True:

    schedule.run_pending()

    time.sleep(1)