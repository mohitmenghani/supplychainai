import os
import joblib
import pandas as pd

from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error


class DemandForecaster:

    def __init__(
        self,
        data_path="data/synthetic_supply_chain.csv",
        model_path="models/xgb_forecaster.pkl",
    ):

        self.data_path = data_path
        self.model_path = model_path
        self.model = None

    def load_data(self):

        return pd.read_csv(
            self.data_path,
            parse_dates=["date"],
        )

    def create_features(self, df):

        df = df.sort_values(
            ["sku_id", "date"]
        ).copy()

        grouped = df.groupby("sku_id")

        df["lag_7"] = grouped[
            "daily_demand"
        ].shift(7)

        df["lag_14"] = grouped[
            "daily_demand"
        ].shift(14)

        df["lag_28"] = grouped[
            "daily_demand"
        ].shift(28)

        df["rolling_mean_7"] = grouped[
            "daily_demand"
        ].transform(
            lambda x:
            x.shift(1)
             .rolling(7)
             .mean()
        )

        df["rolling_mean_28"] = grouped[
            "daily_demand"
        ].transform(
            lambda x:
            x.shift(1)
             .rolling(28)
             .mean()
        )

        df["day_of_week"] = (
            df["date"]
            .dt.dayofweek
        )

        df["month"] = (
            df["date"]
            .dt.month
        )

        df = df.dropna()

        return df

    def train(self):

        print(
            "Loading synthetic dataset..."
        )

        df = self.load_data()

        print(
            "Generating features..."
        )

        df = self.create_features(
            df
        )

        features = [
            "lag_7",
            "lag_14",
            "lag_28",
            "rolling_mean_7",
            "rolling_mean_28",
            "promotion_flag",
            "inventory_level",
            "lead_time_days",
            "day_of_week",
            "month",
        ]

        X = df[features]

        y = df["daily_demand"]

        split_index = int(
            len(df) * 0.8
        )

        X_train = X.iloc[:split_index]
        X_test = X.iloc[split_index:]

        y_train = y.iloc[:split_index]
        y_test = y.iloc[split_index:]

        print(
            "Training XGBoost..."
        )

        self.model = XGBRegressor(
            n_estimators=200,
            max_depth=6,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            n_jobs=-1,
        )

        self.model.fit(
            X_train,
            y_train,
        )

        predictions = (
            self.model.predict(
                X_test
            )
        )

        mae = mean_absolute_error(
            y_test,
            predictions,
        )

        print(
            f"Validation MAE: {mae:.2f}"
        )

        os.makedirs(
            "models",
            exist_ok=True,
        )

        joblib.dump(
            self.model,
            self.model_path,
        )

        print(
            f"Model saved to {self.model_path}"
        )

        return mae

    def load_model(self):

        self.model = joblib.load(
            self.model_path
        )

        return self.model

    def predict(self, feature_df):

        if self.model is None:

            self.load_model()

        return self.model.predict(
            feature_df
        )