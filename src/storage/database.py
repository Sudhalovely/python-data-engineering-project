from pathlib import Path
import sqlite3
import pandas as pd
from src.utils.exceptions import LoadError

def load_summary(df: pd.DataFrame, db_path: str) -> None:
    """Replace target table atomically; safe to rerun for the same input snapshot."""
    try:
        path = Path(db_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(path) as connection:
            connection.execute("BEGIN")
            connection.execute("DROP TABLE IF EXISTS customer_order_summary")
            connection.execute("""
                CREATE TABLE customer_order_summary (
                    customer_id INTEGER PRIMARY KEY,
                    customer_name TEXT NOT NULL,
                    city TEXT,
                    total_orders INTEGER NOT NULL,
                    total_spend REAL NOT NULL,
                    average_order_value REAL NOT NULL
                )
            """)
            rows = list(df[["customer_id", "customer_name", "city", "total_orders",
                            "total_spend", "average_order_value"]].itertuples(index=False, name=None))
            connection.executemany("""
                INSERT INTO customer_order_summary
                (customer_id, customer_name, city, total_orders, total_spend, average_order_value)
                VALUES (?, ?, ?, ?, ?, ?)
            """, rows)
            connection.commit()
    except Exception as exc:
        raise LoadError(f"Could not load summary to {db_path}: {exc}") from exc
