from grocery import build_grocery_list, save_grocery_list
from pantry import add_ingredient, load_pantry, save_pantry, sort_by_urgency
from recipes import DEFAULT_RECIPE_URLS, rank_recipes


def print_menu() -> None:
    print("\n=== Pantry & Recipe Assistant ===")
    print("1. Add ingredient")
    print("2. View pantry")
    print("3. Find recipes")
    print("4. Exit")


def handle_add_ingredient(items: list[dict]) -> list[dict]:
    name = input("Ingredient name: ").strip()
    if not name:
        print("Ingredient name cannot be empty.")
        return items

    location = input("Location (fridge / pantry / freezer): ").strip() or "pantry"
    urgency = input("Urgency (high / medium / low): ").strip() or "medium"

    updated = add_ingredient(items, name, location, urgency)
    save_pantry(updated)
    print(f"Saved '{name}' ({urgency} urgency) in {location}.")
    return updated


def handle_view_pantry(items: list[dict]) -> None:
    if not items:
        print("Your pantry is empty.")
        return

    prioritized = sort_by_urgency(items)
    print("\n--- Current Inventory (Sorted by Urgency) ---")
    for idx, item in enumerate(prioritized, start=1):
        print(f"{idx}. {item['name'].title()} | {item['location']} | urgency: {item['urgency']}")


def handle_find_recipes(items: list[dict]) -> None:
    custom_url = input("\nPaste a recipe URL to check (or press Enter to use saved recipes): ").strip()
    urls_to_check = [custom_url] if custom_url else DEFAULT_RECIPE_URLS

    print("Checking recipes against your pantry...")
    ranked = rank_recipes(urls_to_check, items)

    if not ranked:
        print("No recipes could be loaded right now.")
        return

    print("\n--- Ranked Recipes ---")
    for idx, recipe in enumerate(ranked, start=1):
        time_label = f"{recipe['total_time']} min" if recipe.get("total_time") else "time N/A"
        print(
            f"{idx}. {recipe['title']} ({time_label}) - "
            f"{recipe['missing_count']} missing | {recipe['urgent_matches']} urgent items used"
        )

    choice = input("\nEnter a recipe number to view missing items (or Enter to cancel): ").strip()
    if not choice.isdigit():
        return

    selected_idx = int(choice) - 1
    if selected_idx < 0 or selected_idx >= len(ranked):
        print("Invalid recipe number.")
        return

    selected = ranked[selected_idx]
    grocery_text = build_grocery_list(selected["title"], selected["missing"])
    print("\n" + grocery_text)

    save_choice = input("Save this list to grocery_list.txt? (y/n): ").strip().lower()
    if save_choice == "y":
        output_path = save_grocery_list(grocery_text)
        print(f"Saved grocery list to {output_path}.")


def main() -> None:
    pantry_items = load_pantry()

    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            pantry_items = handle_add_ingredient(pantry_items)
        elif choice == "2":
            handle_view_pantry(pantry_items)
        elif choice == "3":
            handle_find_recipes(pantry_items)
        elif choice == "4":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()