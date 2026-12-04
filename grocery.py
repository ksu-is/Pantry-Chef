from pathlib import Path

DEFAULT_GROCERY_FILE = Path("grocery_list.txt")


def build_grocery_list(recipe_title: str, missing_ingredients: list[str]) -> str:
    lines = [
        f"Grocery List for: {recipe_title}",
        "=" * (len(recipe_title) + 18),
    ]

    if not missing_ingredients:
        lines.append("You already have all the ingredients in your pantry!")
    else:
        for idx, item in enumerate(missing_ingredients, start=1):
            lines.append(f"{idx}. [ ] {item}")

    return "\n".join(lines) + "\n"


def save_grocery_list(content: str, filepath: Path = DEFAULT_GROCERY_FILE) -> Path:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open("w", encoding="utf-8") as file:
        file.write(content)
    return filepath