# Authentication module
# Handles login and customer registration (by matching or appending user information into "users.txt" file)
import customtkinter
import tkinter


users_data_file = "data/users.txt"


# Read through the "users.txt" file and return data if the username and password match
def read_users():
    users = []

    try:
        with open(users_data_file, "r") as user_file:
            lines = user_file.readlines()

            for line in lines[1:]:  # skip header
                line = line.strip()

                if line != "":
                    username, password, role = line.split(",")
                    users.append({
                        "username": username,
                        "password": password,
                        "role": role
                    })

    except FileNotFoundError:  # If data not found, print error message
        print("Error: users.txt file not found.")

    return users


def check_login(username, password):
    users = read_users()

    for user in users:
        if user["username"] == username and user["password"] == password:
            return user["role"]

    return None


# Prompt user to login
def login():
    print()
    print("---------- LOGIN ----------")

    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    users = read_users()

    for user in users:  # If match data found, login is successful
        if user["username"] == username and user["password"] == password:
            print()
            print("Login successful")
            print("Hello,", username)
            input("Press Enter to continue...")
            return user["role"], username

    # If no match data found, print error message
    print("Invalid username or password.")
    input("Press Enter to continue...")
    return None, None


# Check if username already exists in "users.txt" file
def username_exists(username):
    users = read_users()

    for user in users:
        if user["username"] == username:
            return True

    return False


# Allow new customers to register new account by appending information
def register_customer():
    print()
    print("---------- REGISTER CUSTOMER ----------")

    username = input("Enter new username: ").strip()
    password = input("Enter new password: ").strip()
    confirm_password = input("Confirm new password: ").strip()

    if username == "":
        print("Username cannot be empty.")
        input("Press Enter to continue...")
        return

    if password == "":
        print("Password cannot be empty.")
        input("Press Enter to continue...")
        return

    if password != confirm_password:
        print("Password do not match.")
        input("Press Enter to continue...")
        return

    if username_exists(username):
        print("Username already exists.")
        input("Press Enter to continue...")
        return

    with open(users_data_file, "a") as user_file:
        user_file.write(f"\n{username},{password},customer")

    print("Registration successful! You can now login as customer.")
    input("Press Enter to continue...")
