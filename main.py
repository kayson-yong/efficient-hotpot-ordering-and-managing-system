# Efficient Hotpot Ordering and Managing System
# Main module
from auth import login, register_customer
from customer import customer_menu
# from worker import worker_menu
# from manager import manager_menu


def main_menu():
    print("""
    
    Welcome to the Efficient Hotpot Ordering and Managing System!
    --------------------------------------------------------------
    1. Login
    2. Register
    3. Exit
    """)


while True:
    main_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        role, username = login()
        if role == "customer":
            customer_menu(username)
        # elif role == "worker":
            # worker_menu(username)
        # elif role == "manager":
            # manager_menu(username)

    elif choice == "2":
        register_customer()

    elif choice == "3":
        print("Thank you for using the system.")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
