import pandas as pd

def build_customer_summary(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    joined = orders.merge(customers, on="customer_id", how="inner", validate="many_to_one")
    completed = joined[joined["status"] == "completed"]
    summary = (completed.groupby(["customer_id", "customer_name", "city"], as_index=False)
               .agg(total_orders=("order_id", "count"),
                    total_spend=("amount", "sum"),
                    average_order_value=("amount", "mean")))
    return summary.sort_values("customer_id").reset_index(drop=True)
