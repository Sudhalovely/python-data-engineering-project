from pathlib import Path
import pandas as pd
from src.utils.exceptions import IngestionError

def read_csv(path: str | Path) -> pd.DataFrame:
    try:
        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(file_path)
        return pd.read_csv(file_path)
    except Exception as exc:
        raise IngestionError(f"Could not read CSV {path}: {exc}") from exc
