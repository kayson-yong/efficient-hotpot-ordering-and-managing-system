# Authentication module
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image


# Renaming users.txt file for this module
users_data_file = "data/users.txt"

translations = {
    "English": {
        "subtitle": "Please login, register, or continue as guest",
        "login": "Login",
        "register": "Register",
        "guest": "Order as Guest",
        "language": "Change Language",
    },
    "Chinese": {
        "subtitle": "请登录，注册或以游客身份继续。",
        "login": "登录",
        "register": "注册",
        "guest": "以游客身份订购",
        "language": "更改语言",
    },
    "Malay": {
        "subtitle": "Sila log masuk, daftar atau teruskan sebagai tetamu.",
        "login": "Log Masuk",
        "register": "Daftar",
        "guest": "Pesan Sebagai Tetamu",
        "language": "Tukar Bahasa",
    },
}


class auth_module(ctk.CTkFrame):
    def __init__(self, auth):
        super().__init__(auth)

        self.auth = auth
        self.language_var = ctk.StringVar(value="English")

        self.auth_module()

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def t(self, key):
        language = self.language_var.get()
        return translations.get(language, translations["English"]).get(key, key)

    def change_language(self, value):
        self.language_var.set(value)
        self.auth_module()

    # Launch authentication page
    def auth_module(self):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=0)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=0)
        self.grid_rowconfigure(6, weight=1)

        language_label = ctk.CTkLabel(
            self,
            text=self.t("language"),
            font=("Arial", 18)
        )
        language_label.grid(row=0, column=3, padx=(0, 10),
                            pady=(20, 10), sticky="e")

        language_menu = ctk.CTkOptionMenu(
            self,
            variable=self.language_var,
            values=list(translations.keys()),
            command=self.change_language,
            fg_color="#AA381E",
            button_color="#AA381E",
            button_hover_color="#FFB81C")
        language_menu.grid(row=0, column=4, padx=(
            0, 40), pady=(20, 10), sticky="e")

        title = ctk.CTkLabel(
            self,
            text="王 DRAGON KING PALACE 龙",
            text_color="#FFB81C",
            font=("Arial", 70, "bold"))

        title.grid(row=1, column=1, columnspan=3, padx=40, pady=40)

        subtitle = ctk.CTkLabel(
            self,
            text=self.t("subtitle"),
            font=("Arial", 26))
        subtitle.grid(row=2, column=1, columnspan=3, padx=40, pady=40)

        login_button = ctk.CTkButton(
            self,
            text=self.t("login"),
            width=300,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.login_page)

        login_button.grid(row=3, column=1, padx=40, pady=(0, 40))

        register_button = ctk.CTkButton(
            self,
            text=self.t("register"),
            width=300,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.register_page)

        register_button.grid(row=3, column=2, padx=40, pady=(0, 40))

        guest_button = ctk.CTkButton(
            self,
            text=self.t("guest"),
            width=300,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.guest_login)

        guest_button.grid(row=3, column=3, padx=40, pady=(0, 40))

    # Login page

    def login_page(self):
        self.clear_frame()

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=0)
        self.grid_rowconfigure(6, weight=0)
        self.grid_rowconfigure(7, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=1)

        title = ctk.CTkLabel(
            self,
            text="Login",
            font=("Arial", 70, "bold"))

        title.grid(row=1, column=2, padx=50, pady=50)

        self.login_username_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter Username",
            width=300)

        self.login_username_entry.grid(row=2, column=2, pady=5)

        self.login_password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter Password",
            show="*",
            width=300)

        self.login_password_entry.grid(row=3, column=2, pady=5)

        login_button = ctk.CTkButton(
            self,
            text="Login",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            width=300,
            command=self.login_user)

        login_button.grid(row=5, column=2, pady=(45, 5))

        back_button = ctk.CTkButton(
            self,
            text="Back",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            width=300,
            command=self.auth_module)

        back_button.grid(row=6, column=2, pady=5)

    # Register page
    def register_page(self):
        self.clear_frame()

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=0)
        self.grid_rowconfigure(6, weight=0)
        self.grid_rowconfigure(7, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=1)

        title = ctk.CTkLabel(
            self,
            text="Register",
            font=("Arial", 70, "bold"))

        title.grid(row=1, column=2, padx=50, pady=50)

        self.register_username_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter Username",
            width=300)

        self.register_username_entry.grid(row=2, column=2, pady=5)

        self.register_password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Create password",
            show="*",
            width=300)

        self.register_password_entry.grid(row=3, column=2, pady=5)

        register_button = ctk.CTkButton(
            self,
            text="Register",
            width=300,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.register_user)

        register_button.grid(row=4, column=2, pady=(45, 5))

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=300,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.auth_module)

        back_button.grid(row=5, column=2, pady=5)

    # Read data from users.txt and determine username, password and role of each line
    def read_users(self):
        users = []

        try:
            with open(users_data_file, "r") as user_file:
                lines = user_file.readlines()

                for line in lines[1:]:  # Allows header of the users.txt to be skipped
                    line = line.strip()

                    if line != "":
                        username, password, role, wallet, points = line.split(
                            ",")
                        users.append({
                            "username": username,
                            "password": password,
                            "role": role,
                            "wallet": wallet,
                            "points": points})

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
                    self.auth.show_customer_page(username)
                elif role == "employee":
                    self.auth.show_employee_page(username)
                elif role == "manager":
                    self.auth.show_manager_page(username)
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
            user_file.write(f"{username},{password},customer,0,0\n")

        messagebox.showinfo("Success", "Account registered successfully!")
        self.login_page()

    # Allow guest to be normal customers
    def guest_login(self):
        self.auth.show_customer_page("Guest")
