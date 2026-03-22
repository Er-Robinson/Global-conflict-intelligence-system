import pandas as pd
from sklearn.ensemble import RandomForestClassifier


class MetaModel:

    def __init__(self):

        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=5
        )


    def prepare_features(self, df):

        X = pd.DataFrame()

        X["returns"] = df["Close"].pct_change()
        X["ema_gap"] = df["ema9"] - df["ema20"]
        X["vwap_distance"] = df["Close"] - df["vwap"]
        X["volume_spike"] = df["volume_spike"]

        X = X.fillna(0)

        return X


    def train(self, df, labels):

        X = self.prepare_features(df)

        self.model.fit(X, labels)


    def predict(self, df):

        X = self.prepare_features(df)

        preds = self.model.predict_proba(X)

        return preds[:, 1]