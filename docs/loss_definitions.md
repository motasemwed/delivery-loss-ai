# Marketplace Loss Definitions

This document defines what is considered a "loss" in a food delivery marketplace
(Talabat-style platform).

---

## 1. Pricing & Discount Leakage
A loss occurs when:
- Applied discount exceeds the allowed maximum.
- Multiple promotions are stacked incorrectly.
- Discount is applied to orders below the minimum basket value.

Impact:
- Direct revenue loss per order.

---

## 2. Refund Abuse
A loss occurs when:
- Refund rate for a merchant is significantly higher than platform average.
- Repeated refunds are issued for similar reasons.

Impact:
- Direct refund cost.
- Potential abuse or operational issues.

---

## 3. Late Delivery Compensation
A loss occurs when:
- Orders are delivered significantly later than promised ETA.
- Late deliveries trigger refunds or credits.

Impact:
- Compensation cost.
- Increased churn risk.

---

## 4. Cancellation After Preparation
A loss occurs when:
- Orders are cancelled after food preparation has started.

Impact:
- Wasted food cost.
- Courier time loss.

---

## 5. Zone Operational Collapse
A loss occurs when:
- A delivery zone shows abnormal delay and cancellation patterns during peak hours.

Impact:
- Lost orders.
- Customer dissatisfaction.
