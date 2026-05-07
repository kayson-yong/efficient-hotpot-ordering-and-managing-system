# Customer module
# Handles customer ordering features


menu_file = "data/menu.txt"


def customer_menu(username):
    while True:
        print()
        print("1. Order")
        print("2. Logout")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("Order selected")
            input("Press Enter to continue...")

        elif choice == "2":
            print("Logging out...")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")
            input("Press Enter to continue...")
