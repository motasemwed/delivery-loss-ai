import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()
np.random.seed(42)
random.seed(42)

# -----------------------------
# Configuration
# -----------------------------
NUM_ORDERS = 10000
NUM_MERCHANTS = 50
NUM_COURIERS = 120
ZONES = [f"Zone_{i}" for i in range(1, 11)]
PROMO_CODES = ["PROMO10", "PROMO20", "FREESHIP", None]

# -----------------------------
# Generate base entities
# -----------------------------
merchants = [f"M_{i}" for i in range(1, NUM_MERCHANTS + 1)]
couriers = [f"C_{i}" for i in range(1, NUM_COURIERS + 1)]

# -----------------------------
# Generate Orders
# -----------------------------
orders = []

start_date = datetime(2026, 1, 1)

for i in range(NUM_ORDERS):
    created_at = start_date + timedelta(
        minutes=random.randint(0, 60 * 24 * 14)
    )

    prep_time = random.randint(10, 30)
    travel_time = random.randint(10, 40)

    promised_eta = created_at + timedelta(minutes=prep_time + travel_time)
    delivered_at = promised_eta + timedelta(
        minutes=random.choice([0, 0, 0, 5, 10, 20])
    )

    order_value = round(random.uniform(5, 40), 2)
    discount = 0

    promo = random.choice(PROMO_CODES)
    if promo == "PROMO10":
        discount = round(order_value * 0.10, 2)
    elif promo == "PROMO20":
        discount = round(order_value * 0.20, 2)
    elif promo == "FREESHIP":
        discount = 3.0

    status = random.choices(
        ["delivered", "cancelled"],
        weights=[0.9, 0.1]
    )[0]

    orders.append({
        "order_id": f"O_{i}",
        "merchant_id": random.choice(merchants),
        "courier_id": random.choice(couriers),
        "zone": random.choice(ZONES),
        "created_at": created_at,
        "promised_eta": promised_eta,
        "delivered_at": delivered_at if status == "delivered" else None,
        "order_value": order_value,
        "discount_amount": discount,
        "promo_code": promo,
        "status": status
    })

orders_df = pd.DataFrame(orders)

# -----------------------------
# Inject Leakage (Intentional Problems)
# -----------------------------

# 1) Discount leakage: 5% orders get excessive discount
leak_indices = orders_df.sample(frac=0.05).index
orders_df.loc[leak_indices, "discount_amount"] *= 2

# 2) One bad merchant with high cancellations
bad_merchant = merchants[0]
mask = orders_df["merchant_id"] == bad_merchant
orders_df.loc[mask.sample(frac=0.3).index, "status"] = "cancelled"

# -----------------------------
# Save
# -----------------------------
orders_df.to_csv("data/raw/orders.csv", index=False)

print("✅ Synthetic orders data generated")
print(f"Total orders: {len(orders_df)}")
print("Saved to data/raw/orders.csv")
