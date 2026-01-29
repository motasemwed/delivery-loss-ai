import streamlit as st
import pandas as pd
from pathlib import Path

# ----------------------------------
# Path handling (IMPORTANT)
# ----------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

# ----------------------------------
# Page config
# ----------------------------------
st.set_page_config(
    page_title="Delivery Loss Intelligence",
    layout="wide"
)

st.title("📦 Delivery Loss & Risk Intelligence Dashboard")

# ----------------------------------
# Load data
# ----------------------------------
alerts = pd.read_csv(DATA_DIR / "alerts_baseline.csv")
anoms = pd.read_csv(DATA_DIR / "anomaly_scores.csv")
risk = pd.read_csv(DATA_DIR / "risk_scores.csv")

# ----------------------------------
# KPIs
# ----------------------------------
total_alerts = len(alerts)
total_anomalies = int(anoms["is_anomaly"].sum())
total_estimated_loss = alerts["estimated_loss"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("🚨 Alerts", total_alerts)
col2.metric("⚠️ Anomalies", total_anomalies)
col3.metric("💰 Estimated Loss", f"{total_estimated_loss:.1f}")

st.divider()

# ----------------------------------
# Top Risk Orders
# ----------------------------------
st.subheader("🔥 Top High-Risk Orders")

top_risk = (
    risk.sort_values("risk_score", ascending=False)
        .head(20)[["order_id", "merchant_id", "zone", "risk_score"]]
)

st.dataframe(top_risk, use_container_width=True)

st.divider()

# ----------------------------------
# Alerts by Rule
# ----------------------------------
st.subheader("📊 Alerts by Rule")

rule_counts = (
    alerts["rule_name"]
    .value_counts()
    .reset_index()
)

rule_counts.columns = ["rule", "count"]
st.bar_chart(rule_counts.set_index("rule"))

st.divider()

# ----------------------------------
# Loss by Merchant
# ----------------------------------
st.subheader("🏪 Top Merchants by Estimated Loss")

merchant_loss = (
    alerts.groupby("merchant_id")["estimated_loss"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(merchant_loss)

st.caption(
    "Hybrid system combining business rules, anomaly detection, and risk scoring."
)
