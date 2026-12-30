import pandas as pd
from src.utils.exceptions import ValidationError

def validate_customers(customers: pd.DataFrame) -> pd.DataFrame:
    required = {"customer_id", "customer_name", "email", "city"}
    missing = required - set(customers.columns)
    if missing:
        raise ValidationError(f"Customers missing columns: {sorted(missing)}")
    result = customers.copy()
    result["customer_id"] = pd.to_numeric(result["customer_id"], errors="coerce")
    result = result.dropna(subset=["customer_id", "customer_name"])
    result["customer_id"] = result["customer_id"].astype("int64")
    result["email"] = result["email"].astype("string").str.strip().str.lower()
    result["city"] = result["city"].astype("string").str.strip().str.title()
    return result.drop_duplicates(subset=["customer_id"])

def validate_orders(orders: pd.DataFrame) -> pd.DataFrame:
    required = {"order_id", "customer_id", "order_date", "amount", "status"}
    missing = required - set(orders.columns)
    if missing:
        raise ValidationError(f"Orders missing columns: {sorted(missing)}")
    result = orders.copy()
    result["order_id"] = pd.to_numeric(result["order_id"], errors="coerce")
    result["customer_id"] = pd.to_numeric(result["customer_id"], errors="coerce")
    result["amount"] = pd.to_numeric(result["amount"], errors="coerce")
    result["order_date"] = pd.to_datetime(result["order_date"], errors="coerce")
    result = result.dropna(subset=["order_id", "customer_id", "order_date", "amount"])
    result = result[result["amount"] >= 0]
    result["order_id"] = result["order_id"].astype("int64")
    result["customer_id"] = result["customer_id"].astype("int64")
    result["status"] = result["status"].astype("string").str.strip().str.lower()
    return result.drop_duplicates(subset=["order_id"])
