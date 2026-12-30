from typing import Any
import time
import requests
from src.utils.exceptions import IngestionError
from src.utils.logger import get_logger

logger = get_logger(__name__)

def fetch_json(url: str, timeout: int = 15, max_retries: int = 3,
               backoff_seconds: float = 1.0) -> list[dict[str, Any]]:
    """Fetch a JSON list with bounded retries.

    Demo endpoint returns a bounded list. For true pagination, adapt this function
    to follow the API's next-page token or page/limit contract.
    """
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            payload = response.json()
            if not isinstance(payload, list):
                raise ValueError("Expected a JSON array response")
            logger.info("Fetched %s records from %s", len(payload), url)
            return payload
        except (requests.RequestException, ValueError) as exc:
            logger.warning("API attempt %s/%s failed: %s", attempt, max_retries, exc)
            if attempt == max_retries:
                raise IngestionError(f"API request failed after {max_retries} attempts") from exc
            time.sleep(backoff_seconds * attempt)
    raise IngestionError("API request failed")
