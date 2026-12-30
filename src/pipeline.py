from pathlib import Path
from src.config import load_config, PROJECT_ROOT
from src.ingestion.file_ingestion import read_csv
from src.ingestion.api_ingestion import fetch_json
from src.processing.validation import validate_customers, validate_orders
from src.processing.transformation import build_customer_summary
from src.storage.database import load_summary
from src.utils.logger import get_logger

logger = get_logger(__name__)

def main() -> None:
    config = load_config()
    def project_path(value: str) -> str:
        path = Path(value)
        return str(path if path.is_absolute() else PROJECT_ROOT / path)

    customers = read_csv(project_path(config["paths"]["customers_csv"]))
    orders = read_csv(project_path(config["paths"]["orders_csv"]))
    api_url = config["api"]["base_url"].rstrip("/") + "/users"
    api_users = fetch_json(api_url, config["api"]["timeout_seconds"],
                           config["api"]["max_retries"],
                           config["api"]["retry_backoff_seconds"])
    logger.info("API users fetched for ingestion demonstration: %s", len(api_users))

    customers = validate_customers(customers)
    orders = validate_orders(orders)
    summary = build_customer_summary(customers, orders)

    output_dir = Path(project_path(config["paths"]["output_dir"]))
    output_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output_dir / "customer_order_summary.csv", index=False)
    load_summary(summary, project_path(config["database"]["path"]))
    logger.info("Pipeline completed. Summary rows: %s", len(summary))

if __name__ == "__main__":
    main()
