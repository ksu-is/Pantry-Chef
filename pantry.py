import json
from pathlib import Path

DATA_FILE = Path("data/pantry.json")
URGENCY_RANK = {"high": 1, "medium": 2, "low": 3}


def load_pantry(filepath: Path = DATA_FILE) -> list[dict]:
    if not filepath.exists():
        return []
    with filepath.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_pantry(items: list[dict], filepath: Path = DATA_FILE) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open("w", encoding="utf-8") as file:
        json.dump(items, file, indent=2)


def add_ingredient(items: list[dict], name: str, location: str, urgency: str) -> list[dict]:
    cleaned_urgency = urgency.strip().lower()
    if cleaned_urgency not in URGENCY_RANK:
        cleaned_urgency = "medium"

    items.append({
        "name": name.strip().lower(),
        "location": location.strip().lower(),
        "urgency": cleaned_urgency,
    })
    return items


def sort_by_urgency(items: list[dict]) -> list[dict]:
    return sorted(items, key=lambda item: URGENCY_RANK.get(item.get("urgency", "medium"), 2))