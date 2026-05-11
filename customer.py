# Customer module
# Handles customer ordering features
from customtkinter import *
import tkinter


full_menu_file = "data/menu.txt"


def customer_menu(username):
    while True:
        print("""
        1. Order
        2. Logout
        """)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            start_order(username)

        elif choice == "2":
            print("Logging out...")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")
            input("Press Enter to continue...")


def read_menu():
    menu_items = []

    try:
        with open(full_menu_file, "r") as menu_file:
            lines = menu_file.readlines()

            for line in lines[1:]:  # skip header
                line = line.strip()

                if line != "":
                    item_id, item_name, category, price = line.split(",")

                    menu_items.append({
                        "item_id": item_id,
                        "item_name": item_name,
                        "category": category,
                        "price": float(price)
                    })

    except FileNotFoundError:
        print("Error: menu.txt file not found.")

    return menu_items


def choose_order_type():
    while True:
        print("""
        ---------- ORDER TYPE ----------
        1. Dine-in
        2. Takeaway
        3. Delivery
        4. Back
        """)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            return "Dine-in"

        elif choice == "2":
            return "Takeaway"

        elif choice == "3":
            return "Delivery"

        elif choice == "4":
            return None

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


def start_order(username):
    order_type = choose_order_type()

    if order_type is None:
        return

    print("Order type selected:", order_type)
    display_menu()

    input("Press Enter to return to customer dashboard...")
