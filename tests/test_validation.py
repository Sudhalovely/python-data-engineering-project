import pandas as pd
from src.processing.validation import validate_customers, validate_orders

def test_customer_email_is_normalized():
    df = pd.DataFrame([{"customer_id": 1, "customer_name": "Asha",
                        "email": " ASHA@EXAMPLE.COM ", "city": "hyderabad"}])
    result = validate_customers(df)
    assert result.loc[0, "email"] == "asha@example.com"
    assert result.loc[0, "city"] == "Hyderabad"

def test_negative_order_is_removed():
    df = pd.DataFrame([
        {"order_id": 1, "customer_id": 1, "order_date": "2026-01-01", "amount": -2, "status": "completed"},
        {"order_id": 2, "customer_id": 1, "order_date": "2026-01-02", "amount": 10, "status": "completed"},
    ])
    result = validate_orders(df)
    assert result["order_id"].tolist() == [2]
