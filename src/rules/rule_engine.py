import pandas as pd
import numpy as np
from datetime import datetime

ORDERS_PATH = "data/raw/orders.csv"
ALERTS_OUT = "data/processed/alerts_baseline.csv"


def load_orders(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    # Parse datetimes
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["promised_eta"] = pd.to_datetime(df["promised_eta"])

    # delivered_at can be NaN for cancelled orders
    df["delivered_at"] = pd.to_datetime(df["delivered_at"], errors="coerce")
    return df


def compute_delivery_delay_minutes(df: pd.DataFrame) -> pd.Series:
    delay = (df["delivered_at"] - df["promised_eta"]).dt.total_seconds() / 60.0
    return delay


def rule_discount_exceeds_limit(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rule: discount_amount should not exceed 40% of order_value (simple business limit).
    """
    limit = 0.40 * df["order_value"]
    flagged = df[df["discount_amount"] > limit].copy()
    flagged["rule_name"] = "DISCOUNT_EXCEEDS_40PCT"
    flagged["severity"] = np.where(flagged["discount_amount"] > 0.80 * flagged["order_value"], "high", "medium")
    flagged["estimated_loss"] = flagged["discount_amount"]
    return flagged


def rule_late_delivery(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rule: delivered orders delayed by >= 15 minutes are considered late-risk.
    """
    delivered = df[df["status"] == "delivered"].copy()
    delivered["delay_min"] = compute_delivery_delay_minutes(delivered)

    flagged = delivered[delivered["delay_min"] >= 15].copy()
    flagged["rule_name"] = "LATE_DELIVERY_15MIN"
    flagged["severity"] = np.where(flagged["delay_min"] >= 30, "high", "medium")

    # Simple cost proxy: if late, expected compensation = min(20% of basket, 5 JD)
    flagged["estimated_loss"] = np.minimum(0.20 * flagged["order_value"], 5.0)
    return flagged


def rule_merchant_high_cancellation(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rule: merchants with cancellation rate > mean + 3*std are suspicious.
    """
    grp = df.groupby("merchant_id")["status"].apply(lambda s: (s == "cancelled").mean())
    mean = grp.mean()
    std = grp.std(ddof=0)

    threshold = mean + 3 * std
    bad_merchants = grp[grp > threshold].index.tolist()

    flagged = df[df["merchant_id"].isin(bad_merchants) & (df["status"] == "cancelled")].copy()
    flagged["rule_name"] = "MERCHANT_HIGH_CANCELLATION"
    flagged["severity"] = "high"

    # Simple loss proxy: cancelled order wastes some portion of basket (e.g., 30%)
    flagged["estimated_loss"] = 0.30 * flagged["order_value"]
    return flagged


def build_alerts(df: pd.DataFrame) -> pd.DataFrame:
    alerts = []

    a = rule_discount_exceeds_limit(df)
    alerts.append(a)

    b = rule_late_delivery(df)
    alerts.append(b)

    c = rule_merchant_high_cancellation(df)
    alerts.append(c)

    alerts_df = pd.concat(alerts, ignore_index=True)

    # Keep only useful columns for alerts
    keep = [
        "order_id", "merchant_id", "courier_id", "zone",
        "created_at", "status",
        "order_value", "discount_amount", "promo_code",
        "rule_name", "severity", "estimated_loss"
    ]

    # delay_min exists only for late rule; include if present
    if "delay_min" in alerts_df.columns:
        keep.insert(keep.index("rule_name"), "delay_min")

    alerts_df = alerts_df[keep].copy()

    # Add alert_id
    alerts_df.insert(0, "alert_id", ["A_" + str(i) for i in range(len(alerts_df))])

    return alerts_df


def main():
    df = load_orders(ORDERS_PATH)
    alerts_df = build_alerts(df)

    # Save
    alerts_df.to_csv(ALERTS_OUT, index=False)

    print("✅ Rule Engine finished")
    print(f"Orders loaded: {len(df)}")
    print(f"Alerts generated: {len(alerts_df)}")
    print(f"Saved alerts to: {ALERTS_OUT}")
    print("\nTop alert rules:")
    print(alerts_df["rule_name"].value_counts().head(10))


if __name__ == "__main__":
    main()
