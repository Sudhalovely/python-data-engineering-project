import pandas as pd
from src.processing.transformation import build_customer_summary

def test_customer_summary_counts_completed_orders_only():
    customers = pd.DataFrame([{"customer_id": 1, "customer_name": "Asha", "email": "a@x.com", "city": "Hyderabad"}])
    orders = pd.DataFrame([
        {"order_id": 1, "customer_id": 1, "order_date": pd.Timestamp("2026-01-01"), "amount": 100.0, "status": "completed"},
        {"order_id": 2, "customer_id": 1, "order_date": pd.Timestamp("2026-01-02"), "amount": 50.0, "status": "pending"},
    ])
    result = build_customer_summary(customers, orders)
    assert result.loc[0, "total_orders"] == 1
    assert result.loc[0, "total_spend"] == 100.0
