from database import (
    initialize_database,
    add_item,
    search_items,
    update_status
)
import os
import django
from config.permissions import create_groups

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()


def main():
    initialize_database()

    create_groups()

    while True:
        print("\n=== LOST AND FOUND ===")
        print("1. Report lost item")
        print("2. Report found item")
        print("3. Search items")
        print("4. Mark item as returned")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice in ("1", "2"):
            item_type = "Lost" if choice == "1" else "Found"
            name = input("Item name: ")
            description = input("Description: ")
            location = input("Location: ")

            try:
                item_id = add_item(
                    name, description, location, item_type
                )
                print(f"Item saved! ID: {item_id}")
            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            keyword = input("Search: ")
            results = search_items(keyword)

            if not results:
                print("No items found.")

            for item in results:
                print(
                    f"{item['id']}: {item['name']} | "
                    f"{item['type']} | {item['location']} | "
                    f"{item['status']}"
                )

        elif choice == "4":
            try:
                item_id = int(input("Item ID: "))
                if update_status(item_id, "Returned"):
                    print("Item marked as returned.")
                else:
                    print("Item not found.")
            except ValueError:
                print("Please enter a valid item ID.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
