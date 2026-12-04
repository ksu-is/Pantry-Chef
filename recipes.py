import re
from recipe_scrapers import scrape_me

DEFAULT_RECIPE_URLS = [
    "https://www.allrecipes.com/recipe/158968/spinach-and-feta-turkey-burgers/",
    "https://www.allrecipes.com/recipe/24074/alysias-basic-meat-lasagna/",
    "https://www.allrecipes.com/recipe/229960/shrimp-scampi-with-pasta/",
]


def normalize_ingredient(text: str) -> str:
    cleaned = re.sub(r"[^a-z\s]", " ", text.lower())
    normalized_words = []

    for word in cleaned.split():
        if word.endswith("ies") and len(word) > 4:
            word = word[:-3] + "y"
        elif word.endswith(("es", "s")) and not word.endswith("ss") and len(word) > 3:
            word = word[:-2] if word.endswith(("ches", "shes", "xes", "zes", "oes")) else word[:-1]
        normalized_words.append(word)

    return " ".join(normalized_words)


def fetch_recipe(url: str) -> dict | None:
    try:
        scraper = scrape_me(url)
        return {
            "title": scraper.title(),
            "url": url,
            "ingredients": scraper.ingredients(),
            "total_time": scraper.total_time(),
        }
    except Exception as error:
        print(f"Could not scrape {url}: {error}")
        return None


def analyze_ingredients(recipe_ingredients: list[str], pantry_items: list[dict]) -> tuple[list[str], int]:
    missing = []
    urgent_matches = 0

    for line in recipe_ingredients:
        norm_line = normalize_ingredient(line)
        matched_items = [
            item for item in pantry_items
            if normalize_ingredient(item["name"]) in norm_line
        ]

        if not matched_items:
            missing.append(line)
        elif any(item.get("urgency") == "high" for item in matched_items):
            urgent_matches += 1

    return missing, urgent_matches


def rank_recipes(urls: list[str], pantry_items: list[dict]) -> list[dict]:
    ranked = []

    for url in urls:
        recipe = fetch_recipe(url)
        if not recipe:
            continue

        missing, urgent_matches = analyze_ingredients(recipe["ingredients"], pantry_items)
        recipe["missing"] = missing
        recipe["missing_count"] = len(missing)
        recipe["urgent_matches"] = urgent_matches
        ranked.append(recipe)

    return sorted(ranked, key=lambda r: (r["missing_count"], -r["urgent_matches"]))