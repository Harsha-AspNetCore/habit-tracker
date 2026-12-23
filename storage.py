"""Load and save the habits in habits.json."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "habits.json"


def load_habits() -> list[dict]:
    """Return the saved habits, or an empty list before the first save."""
    if not DATA_FILE.exists():
        return []
    text = DATA_FILE.read_text(encoding="utf-8")
    return json.loads(text)


def save_habits(habits: list[dict]) -> None:
    """Save all the habits to habits.json."""
    text = json.dumps(habits, indent=2, ensure_ascii=False)
    DATA_FILE.write_text(text, encoding="utf-8")
