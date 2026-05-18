# Authentication module
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image

from customer import customer_module
from employee import employee_module
from manager import manager_module

# Renaming users.txt file for this module
users_data_file = "data/users.txt"


class auth_module(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app)

        self.app = app

        self.auth_module()

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    # Launch page
    def auth_module(self):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=1)

        # self.background_image = ctk.CTkImage(Image.open(
        # "other_images/background_launch_image.jpg"), size=(1920, 1080))
        # self.background_image_label = ctk.CTkLabel(
        # image=self.background_image, text="", master=self)
        # self.background_image_label.grid(
        # row=0, column=0, rowspan=5, columnspan=5, sticky="nsew")

        title = ctk.CTkLabel(
            self,
            text="WELCOME TO DRAGON KING PALACE",
            font=("Arial", 32, "bold"),
            bg_color="#E6DEC9"
        )
        title.grid(row=0, column=1, padx=40, pady=40)

        subtitle = ctk.CTkLabel(
            self,
            text="Please login, register, or continue as guest.",
            font=("Arial", 18),
            bg_color="#E6DEC9"
        )
        subtitle.grid(row=1, column=1, padx=40, pady=40)

        login_button = ctk.CTkButton(
            self,
            text="Login",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=self.login_page
        )
        login_button.grid(row=2, column=0, padx=40, pady=(0, 40))

        register_button = ctk.CTkButton(
            self,
            text="Register",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=self.register_page
        )
        register_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        guest_button = ctk.CTkButton(
            self,
            text="Order as Guest",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=self.guest_login
        )
        guest_button.grid(row=2, column=2, padx=40, pady=(0, 40))

    # Login page
    def login_page(self):
        self.clear_frame()

        title = ctk.CTkLabel(
            self,
            text="Login",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=40)

        self.login_username_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter Username",
            width=260
        )
        self.login_username_entry.pack(pady=10)

        self.login_password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter Password",
            show="*",
            width=260
        )
        self.login_password_entry.pack(pady=10)

        login_button = ctk.CTkButton(
            self,
            text="Login",
            width=220,
            command=self.login_user
        )
        login_button.pack(pady=15)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="gray",
            command=self.auth_module
        )
        back_button.pack(pady=5)

    # Register page
    def register_page(self):
        self.clear_frame()

        title = ctk.CTkLabel(
            self,
            text="Register",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=40)

        self.register_username_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter Username",
            width=260
        )
        self.register_username_entry.pack(pady=10)

        self.register_password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Create password",
            show="*",
            width=260
        )
        self.register_password_entry.pack(pady=10)

        register_button = ctk.CTkButton(
            self,
            text="Register",
            width=220,
            command=self.register_user
        )
        register_button.pack(pady=15)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="gray",
            command=self.auth_module
        )
        back_button.pack(pady=5)

    # Read data from users.txt and determine username, password and role of each line
    def read_users(self):
        users = []

        try:
            with open(users_data_file, "r") as user_file:
                lines = user_file.readlines()

                for line in lines[1:]:  # Allows header of the users.txt to be skipped
                    line = line.strip()

                    if line != "":
                        username, password, role, points = line.split(",")
                        users.append({
                            "username": username,
                            "password": password,
                            "role": role,
                            "points": points
                        })

        except FileNotFoundError:  # If data is not found, error message printed
            print("Error: users.txt file not found.")

        return users

    # Validation of login information
    def login_user(self):
        username = self.login_username_entry.get()
        password = self.login_password_entry.get()

        if username == "" or password == "":
            messagebox.showwarning("Missing Information",
                                   "Please enter username and password.")
            return

        users = self.read_users()

        # Check for matching data in uses.txt file
        for user in users:
            if user["username"] == username and user["password"] == password:
                role = user["role"]

                messagebox.showinfo("Login Successful",
                                    f"Welcome, {username}!")

                # Redirect user based on their role
                if role == "customer":
                    self.app.show_customer_page(username)
                elif role == "employee":
                    self.app.show_employee_page(username)
                elif role == "manager":
                    self.app.show_manager_page(username)
                else:
                    messagebox.showerror("Error", "Unknown user role.")

                return

        messagebox.showerror("Login Failed", "Invalid username or password.")

    # Validation of registration data
    def register_user(self):
        username = self.register_username_entry.get()
        password = self.register_password_entry.get()

        if username == "" or password == "":
            messagebox.showwarning("Missing Information",
                                   "Please fill in all fields.")
            return

        if any(char.isspace() for char in username):
            messagebox.showwarning("Invalid Username",
                                   "Username cannot contain spaces.")
            return

        if any(char in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for char in username):
            messagebox.showwarning("Invalid Username",
                                   "Username cannot contain special characters.")
            return

        if any(char.isspace() for char in password):
            messagebox.showwarning("Invalid Password",
                                   "Password cannot contain spaces.")
            return

        if len(password) < 8:
            messagebox.showwarning("Invalid Password",
                                   "Password must be at least 8 characters long.")
            return

        if not any(char in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for char in password):
            messagebox.showwarning("Invalid Password",
                                   "Password must contain at least one special character.")
            return

        if not any(char.isupper() for char in password):
            messagebox.showwarning("Invalid Password",
                                   "Password must contain at least one uppercase letter.")
            return

        users = self.read_users()

        for user in users:
            if user["username"] == username:
                messagebox.showerror("Error", "Username already exists.")
                return

        with open(users_data_file, "a") as user_file:
            user_file.write(f"{username},{password},customer")

        messagebox.showinfo("Success", "Account registered successfully!")
        self.login_page()

    # Allow guest to be normal customers
    def guest_login(self):
        self.app.show_customer_page("guest")
