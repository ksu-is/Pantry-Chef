from recipe_scrapers import scrape_me

DEFAULT_RECIPE_URLS = [
    "https://www.allrecipes.com/recipe/158968/spinach-and-feta-turkey-burgers/",
    "https://www.allrecipes.com/recipe/24074/alysias-basic-meat-lasagna/",
    "https://www.allrecipes.com/recipe/229960/shrimp-scampi-with-pasta/",
]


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


def find_missing_ingredients(recipe_ingredients: list[str], pantry_items: list[dict]) -> list[str]:
    pantry_names = [item["name"].strip().lower() for item in pantry_items]
    missing = []

    for line in recipe_ingredients:
        lower_line = line.lower()
        if not any(pantry_name in lower_line for pantry_name in pantry_names):
            missing.append(line)

    return missing


def rank_recipes(urls: list[str], pantry_items: list[dict]) -> list[dict]:
    ranked = []

    for url in urls:
        recipe = fetch_recipe(url)
        if not recipe:
            continue

        missing = find_missing_ingredients(recipe["ingredients"], pantry_items)
        recipe["missing"] = missing
        recipe["missing_count"] = len(missing)
        ranked.append(recipe)

    return sorted(ranked, key=lambda r: r["missing_count"])