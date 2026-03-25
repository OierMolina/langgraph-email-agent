import json
from pathlib import Path

from src.email_agent.models import EmailExample


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_PATH = PROJECT_ROOT / "data" / "emails.json"


def load_emails() -> list[EmailExample]:
    raw_data = json.loads(DATASET_PATH.read_text(encoding="utf-8"))
    return [EmailExample.model_validate(item) for item in raw_data]

