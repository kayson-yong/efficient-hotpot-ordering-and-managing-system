# Authentication module
import customtkinter as ctk
from tkinter import messagebox


# Renaming users.txt file for this module
users_data_file = "data/users.txt"


class auth_module(ctk.CTkFrame):
    def __init__(self, app):
        super().__init__(app)

        self.app = app

        self.create_launch_page()

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    # Launch page
    # self.background_image = ctk.CTkImage(Image.open("bg.png"), size=(1920, 1080))
    # self.background_label = ctk.CTkLabel(self, image=self.bg_image, text="")
    # self.background_label.grid(row=0, column=0, rowspan=2, columnspan=2, sticky="nsew")

    def create_launch_page(self):
        self.clear_frame()

        title = ctk.CTkLabel(
            self,
            text="Welcome to Efficient Hotpot\nOrdering and Managing System",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=60)

        subtitle = ctk.CTkLabel(
            self,
            text="Please login, register, or continue as guest.",
            font=("Arial", 16)
        )
        subtitle.pack(pady=10)

        login_button = ctk.CTkButton(
            self,
            text="Login",
            width=220,
            height=45,
            command=self.login_page
        )
        login_button.pack(pady=10)

        register_button = ctk.CTkButton(
            self,
            text="Register",
            width=220,
            height=45,
            command=self.register_page
        )
        register_button.pack(pady=10)

        guest_button = ctk.CTkButton(
            self,
            text="Order as Guest",
            width=220,
            height=45,
            command=self.guest_login
        )
        guest_button.pack(pady=10)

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
            command=self.create_launch_page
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
            command=self.create_launch_page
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
                        username, password, role = line.split(",")
                        users.append({
                            "username": username,
                            "password": password,
                            "role": role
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
        self.parent.show_customer_page("guest")
