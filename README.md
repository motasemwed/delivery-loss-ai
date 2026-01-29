📦 Delivery Loss & Risk Intelligence System
🧠 Overview

This project implements an end-to-end operational intelligence system designed to detect, quantify, and prioritize revenue and operational losses in a food delivery marketplace (e.g., Talabat, Careem, Uber Eats).

Instead of focusing solely on predictive modeling, the system combines:

Business rules

Unsupervised machine learning

Financial impact estimation

to support real operational decision-making.

🎯 Problem Statement

Food delivery platforms suffer from silent losses caused by:

Excessive discounts and promotion leakage

Late deliveries leading to refunds or credits

High merchant cancellation rates

Abnormal operational patterns not captured by rules

These losses are often:

Distributed across thousands of orders

Hard to detect individually

Difficult to prioritize for action

🧩 Solution Architecture

The system is built as a hybrid intelligence pipeline:
Orders Data
    │
    ├── Business Rules Engine
    │       └── Explicit loss detection (alerts)
    │
    ├── Anomaly Detection (Isolation Forest)
    │       └── Hidden operational anomalies
    │
    ├── Risk Scoring Engine
    │       └── Unified risk score (0–100)
    │
    └── Dashboard (Streamlit)
            └── Decision-ready insights
🔍 Key Components
1️⃣ Synthetic Data Generator

Generates realistic food delivery orders

Injects controlled loss scenarios:

Discount leakage

High merchant cancellations

Enables safe testing without real production data

2️⃣ Rule Engine

Detects explicit loss patterns using business logic:

Discounts exceeding acceptable thresholds

Late deliveries beyond SLA

Merchants with abnormal cancellation rates

Output:

Structured alerts

Severity levels

Estimated financial loss per alert

3️⃣ Anomaly Detection (Isolation Forest)

Identifies unusual operational behavior without labels

Detects risks not captured by predefined rules

Suitable for tabular, large-scale operational data

4️⃣ Risk Scoring Engine

Combines:

Rule severity

Anomaly detection

Estimated loss magnitude

Into a single Risk Score (0–100) to prioritize intervention.

5️⃣ Dashboard (Streamlit)

Provides a decision-support interface for operations teams:

Key KPIs (alerts, anomalies, estimated loss)

Top high-risk orders

Loss distribution by rule and merchant

📊 Dashboard Purpose (Important)

This is a decision dashboard, not a real-time monitoring UI.

Designed for daily / periodic operational reviews

Supports questions like:

Where are we losing money?

Which merchants should we intervene with first?

Which orders carry the highest operational risk?

The pipeline can be scheduled (e.g., hourly/daily) and extended to near-real-time if needed.
🚀 How to Run
1️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate
2️⃣ Install dependencies
pip install -r requirements.txt
pip install streamlit
3️⃣ Generate data
python src/data/generate_data.py
4️⃣ Run rule engine
python src/rules/rule_engine.py
5️⃣ Run anomaly detection
python src/models/isolation_forest.py
6️⃣ Compute risk scores
python src/loss/risk_scoring.py
7️⃣ Launch dashboard
streamlit run dashboard/app.py
🧠 Design Philosophy

Business-first: Define loss before modeling

Explainable AI: Combine interpretable rules with ML

Action-oriented: Focus on prioritization, not prediction accuracy

Scalable: Pipeline can be extended to real-time or production systems

🏆 Skills Demonstrated

Business problem formulation

Data engineering & feature design

Rule-based systems

Unsupervised machine learning

Risk modeling

Dashboard development

End-to-end system thinking

📌 Future Extensions

Real-time ingestion (Kafka / streaming)

Merchant-level risk profiling

Time-series anomaly detection

Explainability (SHAP)

Production deployment (Docker + Cloud)

👤 Author

Motasem Alwedyan
AI Student | Machine Learning & Operational Intelligence
Jordan University of Science and Technology (JUST)

🧠 One-Line Summary

An end-to-end AI system that detects, quantifies, and prioritizes operational and revenue losses in a food delivery marketplace.
