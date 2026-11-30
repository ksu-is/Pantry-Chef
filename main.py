from pantry import add_ingredient, load_pantry, save_pantry, sort_by_urgency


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
            print("[TODO] Find recipes flow goes here.")
        elif choice == "4":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()