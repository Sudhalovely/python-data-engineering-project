from pathlib import Path
from src.ingestion.file_ingestion import read_csv

def test_read_csv(tmp_path: Path):
    file_path = tmp_path / "sample.csv"
    file_path.write_text("id,name\n1,Asha\n", encoding="utf-8")
    result = read_csv(file_path)
    assert result.to_dict("records") == [{"id": 1, "name": "Asha"}]
