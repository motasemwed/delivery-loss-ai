import pandas as pd
import numpy as np

ALERTS_PATH = "data/processed/alerts_baseline.csv"
ANOMS_PATH = "data/processed/anomaly_scores.csv"
OUTPUT_PATH = "data/processed/risk_scores.csv"


def load_data():
    alerts = pd.read_csv(ALERTS_PATH)
    anoms = pd.read_csv(ANOMS_PATH)
    return alerts, anoms


def compute_risk_score(row):
    score = 0

    # 1) Severity from rules
    if row["has_rule_alert"]:
        if row.get("severity") == "high":
            score += 40
        else:
            score += 20

    # 2) Anomaly contribution
    if row["is_anomaly"]:
        score += 30

    # 3) Loss magnitude contribution
    loss = row.get("estimated_loss", 0)
    score += min(loss * 2, 30)  # cap impact

    return min(score, 100)


def main():
    alerts, anoms = load_data()

    # Aggregate rule info per order
    rule_info = alerts.groupby("order_id").agg(
        rule_count=("rule_name", "count"),
        max_severity=("severity", lambda x: "high" if "high" in set(x) else "medium"),
        estimated_loss=("estimated_loss", "sum")
    ).reset_index()

    # Merge with anomaly results
    df = anoms.merge(rule_info, on="order_id", how="left")

    df["has_rule_alert"] = df["rule_count"].notna()
    df["estimated_loss"] = df["estimated_loss"].fillna(0)
    df["severity"] = df["max_severity"].fillna("none")

    # Compute risk score
    df["risk_score"] = df.apply(compute_risk_score, axis=1)

    # Save
    df_sorted = df.sort_values("risk_score", ascending=False)
    df_sorted.to_csv(OUTPUT_PATH, index=False)

    print("✅ Risk scoring finished")
    print(f"Saved to: {OUTPUT_PATH}")
    print("Top 10 highest risk orders:")
    print(df_sorted[["order_id", "risk_score"]].head(10))


if __name__ == "__main__":
    main()
