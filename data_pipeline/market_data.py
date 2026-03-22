import yfinance as yf
import pandas as pd


# ---------- Fix dataframe ----------

def prepare_dataframe(df):

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    return df


# ---------- Download data ----------

def fetch_intraday_data(symbol, interval="1m", period="1d"):

    df = yf.download(
        symbol,
        interval=interval,
        period=period,
        progress=False
    )

    df = prepare_dataframe(df)

    return df


# ---------- Fetch multiple stocks ----------

def fetch_multiple(symbols):

    data_dict = {}

    for symbol in symbols:

        df = fetch_intraday_data(symbol)

        if not df.empty:

            save_data(symbol, df)

            data_dict[symbol] = df

    return data_dict


# ---------- Save raw data ----------

def save_data(symbol, df):

    path = f"data/raw/{symbol}.csv"

    df.to_csv(path, index=False)