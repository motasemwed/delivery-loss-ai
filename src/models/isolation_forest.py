import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

ORDERS_PATH = "data/raw/orders.csv"
OUTPUT_PATH = "data/processed/anomaly_scores.csv"


def load_orders(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    df["created_at"] = pd.to_datetime(df["created_at"])
    df["promised_eta"] = pd.to_datetime(df["promised_eta"])
    df["delivered_at"] = pd.to_datetime(df["delivered_at"], errors="coerce")

    return df


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Delivery delay (minutes)
    df["delay_min"] = (
        df["delivered_at"] - df["promised_eta"]
    ).dt.total_seconds() / 60.0

    df["delay_min"] = df["delay_min"].fillna(0)

    # Simple numeric features
    features = df[
        [
            "order_value",
            "discount_amount",
            "delay_min"
        ]
    ].copy()

    return features


def main():
    df = load_orders(ORDERS_PATH)
    X = feature_engineering(df)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = IsolationForest(
        n_estimators=200,
        contamination=0.05,
        random_state=42
    )

    model.fit(X_scaled)

    scores = model.decision_function(X_scaled)
    preds = model.predict(X_scaled)  # -1 = anomaly, 1 = normal

    result = df[
        [
            "order_id",
            "merchant_id",
            "courier_id",
            "zone",
            "order_value",
            "discount_amount",
            "status"
        ]
    ].copy()

    result["anomaly_score"] = scores
    result["is_anomaly"] = preds == -1

    result.to_csv(OUTPUT_PATH, index=False)

    print("✅ Isolation Forest finished")
    print(f"Total orders: {len(df)}")
    print(f"Anomalies detected: {result['is_anomaly'].sum()}")
    print(f"Saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
