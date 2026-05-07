# Efficient Hotpot Ordering and Managing System
# Main module
from auth import login, register_customer


def main_menu():
    print()
    print("Welcome to the Efficient Hotpot Ordering and Managing System!")
    print("-----------------------------------------------")
    print("1. Login")
    print("2. Register")
    print("3. Exit")


while True:
    main_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        role, username = login()

    elif choice == "2":
        register_customer()

    elif choice == "3":
        print("Thank you for using the system.")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
