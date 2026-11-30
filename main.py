def print_menu() -> None:
    print("\n=== Pantry & Recipe Assistant ===")
    print("1. Add ingredient")
    print("2. View pantry")
    print("3. Find recipes")
    print("4. Exit")


def main() -> None:
    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            print("[TODO] Add ingredient flow goes here.")
        elif choice == "2":
            print("[TODO] View pantry flow goes here.")
        elif choice == "3":
            print("[TODO] Find recipes flow goes here.")
        elif choice == "4":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()