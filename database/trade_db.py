import sqlite3


class TradeDB:

    def __init__(self, db_name="trades.db"):

        self.conn = sqlite3.connect(db_name)

        self.create_table()


    def create_table(self):

        query = """
        CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT,
            side TEXT,
            entry REAL,
            exit REAL,
            quantity INTEGER,
            pnl REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """

        self.conn.execute(query)
        self.conn.commit()


    def log_trade(self, symbol, side, entry, exit_price, quantity):

        pnl = (exit_price - entry) * quantity

        if "SELL" in side:
            pnl = (entry - exit_price) * quantity

        query = """
        INSERT INTO trades (symbol, side, entry, exit, quantity, pnl)
        VALUES (?, ?, ?, ?, ?, ?)
        """

        self.conn.execute(query, (symbol, side, entry, exit_price, quantity, pnl))
        self.conn.commit()


    def get_trades(self):

        query = "SELECT * FROM trades"

        return self.conn.execute(query).fetchall()