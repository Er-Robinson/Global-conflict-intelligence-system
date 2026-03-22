from concurrent.futures import ThreadPoolExecutor
from features.feature_engine import compute_features
from strategies.robin_strategy import robin_strategy


def process_stock(symbol, data):

    df = compute_features(data[symbol])

    signal = robin_strategy(df)

    return {
        "symbol": symbol,
        "signal": signal
    }


def scan_parallel(data):

    results = []

    symbols = list(data.keys())

    with ThreadPoolExecutor(max_workers=8) as executor:

        futures = []

        for symbol in symbols:

            futures.append(executor.submit(process_stock, symbol, data))

        for f in futures:

            results.append(f.result())

    return results