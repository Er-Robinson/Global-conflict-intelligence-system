from data_pipeline.market_data import fetch_multiple
from features.feature_engine import compute_features
from strategies.robin_strategy import robin_strategy
from scanner.ai_ranker import rank_stocks

symbols = [
"RELIANCE.NS",
"TCS.NS",
"INFY.NS"
]

data = fetch_multiple(symbols)

rankings = rank_stocks(data, compute_features, robin_strategy)

print("\nBest Trades\n")

for r in rankings:

    print(r)