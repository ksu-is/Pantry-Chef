from pathlib import Path

DEFAULT_GROCERY_FILE = Path("grocery_list.txt")

AISLE_KEYWORDS = {
    "Produce": ["spinach", "garlic", "onion", "tomato", "lemon", "parsley", "basil", "pepper", "carrot", "lettuce"],
    "Dairy & Fridge": ["cheese", "feta", "parmesan", "butter", "milk", "cream", "egg", "yogurt", "ricotta", "mozzarella"],
    "Meat & Seafood": ["turkey", "beef", "chicken", "shrimp", "pork", "salmon", "sausage", "bacon"],
}


def categorize_ingredient(ingredient: str) -> str:
    lower = ingredient.lower()
    for aisle, keywords in AISLE_KEYWORDS.items():
        if any(word in lower for word in keywords):
            return aisle
    return "Pantry & Dry Goods"


def build_grocery_list(recipe_title: str, missing_ingredients: list[str]) -> str:
    lines = [
        f"Grocery List for: {recipe_title}",
        "=" * (len(recipe_title) + 18),
    ]

    if not missing_ingredients:
        lines.append("You already have all the ingredients in your pantry!")
        return "\n".join(lines) + "\n"

    grouped: dict[str, list[str]] = {}
    for item in missing_ingredients:
        aisle = categorize_ingredient(item)
        grouped.setdefault(aisle, []).append(item)

    for aisle, items in grouped.items():
        lines.append(f"\n[{aisle}]")
        for item in items:
            lines.append(f"  [ ] {item}")

    return "\n".join(lines) + "\n"


def save_grocery_list(content: str, filepath: Path = DEFAULT_GROCERY_FILE) -> Path:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open("w", encoding="utf-8") as file:
        file.write(content)
    return filepath