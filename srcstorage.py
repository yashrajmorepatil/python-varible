import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "students.json"
REPORTS_DIR = BASE_DIR / "reports"


def load_data(file_path: Path = DATA_FILE) -> dict[str, dict[str, Any]]:
    """Load student records from disk; return empty dict if missing or invalid."""
    try:
        if not file_path.exists():
            file_path.parent.mkdir(parents=True, exist_ok=True)
            save_data({}, file_path)
            return {}

        with file_path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, dict):
            raise ValueError("Corrupted data format: expected a JSON object.")
        return data

    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"[Warning] Could not load records cleanly ({exc}). Starting with empty store.")
        return {}


def save_data(records: dict[str, dict[str, Any]], file_path: Path = DATA_FILE) -> bool:
    """Persist student records to disk."""
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)
        return True
    except OSError as exc:
        print(f"[Error] Failed to save records: {exc}")
        return False