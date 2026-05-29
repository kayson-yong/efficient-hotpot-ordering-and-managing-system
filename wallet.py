import os
import customtkinter as ctk
from tkinter import messagebox


class my_wallet_module(ctk.CTkFrame):
    POINTS_PER_DOLLAR = 10
    GIFT_CARD_VALUES = {
        "HOTPOT10": 10.0,
        "HOTPOT25": 25.0,
        "HOTPOT50": 50.0,
    }

    def __init__(self, my_wallet, username, role="customer"):
        super().__init__(my_wallet)

        self.my_wallet = my_wallet
        self.username = username
        self.role = role
        self.show_wallet_page()

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def go_back(self):
        if self.role == "manager":
            self.master.show_manager_page(self.username)
        elif self.role == "employee":
            self.master.show_employee_page(self.username)
        else:
            self.master.show_customer_page(self.username)

    def data_file_path(self):
        return os.path.join(os.path.dirname(__file__), "data", "users.txt")

    def read_wallet_data(self):
        file_path = self.data_file_path()
        try:
            with open(file_path, "r") as f:
                lines = [line.strip()
                         for line in f.readlines() if line.strip()]
        except FileNotFoundError:
            return 0.0, 0

        for line in lines[1:]:
            parts = [part.strip() for part in line.split(",")]
            if len(parts) < 5:
                continue
            if parts[0] == self.username:
                wallet = float(parts[3]) if parts[3] else 0.0
                points = int(parts[4]) if parts[4] else 0
                return wallet, points

        return 0.0, 0

    def write_wallet_data(self, wallet, points):
        file_path = self.data_file_path()
        if not os.path.exists(file_path):
            messagebox.showerror("Data Error", "User data file not found.")
            return False

        with open(file_path, "r") as f:
            lines = f.readlines()

        with open(file_path, "w") as f:
            for line in lines:
                if line.strip() == "":
                    continue
                if line.startswith("username,"):
                    f.write(line)
                    continue

                parts = [part.strip() for part in line.strip().split(",")]
                if len(parts) < 5:
                    f.write(line)
                    continue

                if parts[0] == self.username:
                    parts[3] = f"{wallet:.2f}"
                    parts[4] = str(points)
                    f.write(",".join(parts) + "\n")
                else:
                    f.write(line)

        return True

    def show_wallet_page(self):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=0)
        self.grid_columnconfigure(5, weight=0)
        self.grid_columnconfigure(6, weight=0)
        self.grid_columnconfigure(7, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=1)
        self.grid_rowconfigure(6, weight=0)
        self.grid_rowconfigure(7, weight=1)

        # self.background_image = ctk.CTkImage(Image.open(
        # "other_images/background_launch_image.jpg"), size=(1920, 1080))
        # self.background_image_label = ctk.CTkLabel(
        # image=self.background_image, text="", master=self)
        # self.background_image_label.grid(
        # row=0, column=0, rowspan=5, columnspan=5, sticky="nsew")

        title = ctk.CTkLabel(
            self,
            text="My Wallet",
            text_color="#FFB81C",
            font=("Arial", 60, "bold")
        )
        title.grid(row=1, column=1, columnspan=3, padx=40, pady=40)

        balance, points = self.read_wallet_data()
        self.balance_label = ctk.CTkLabel(
            self,
            text=f"Current Balance: ${balance:.2f}",
            text_color="#212529",
            font=("Arial", 30)
        )
        self.balance_label.grid(
            row=2, column=1, columnspan=3, padx=40, pady=20)

        self.points_label = ctk.CTkLabel(
            self,
            text=f"Current Points: {points}",
            text_color="#212529",
            font=("Arial", 30)
        )
        self.points_label.grid(row=3, column=1, columnspan=3, padx=40, pady=20)

        top_up_button = ctk.CTkButton(
            self,
            text="Top Up Wallet",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.show_top_up_form
        )
        top_up_button.grid(row=4, column=1, padx=40, pady=40)

        redeem_points_button = ctk.CTkButton(
            self,
            text="Redeem Points",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.show_redeem_points_form
        )
        redeem_points_button.grid(row=4, column=2, padx=40, pady=40)

        use_gift_card_button = ctk.CTkButton(
            self,
            text="Use Gift Card",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.show_gift_card_form
        )
        use_gift_card_button.grid(row=4, column=3, padx=40, pady=40)

        self.form_frame = ctk.CTkFrame(
            self, fg_color="#f8f8f8", corner_radius=12)
        self.form_frame.grid(row=5, column=1, columnspan=3,
                             padx=40, pady=20, sticky="nsew")
        self.grid_rowconfigure(5, weight=1)
        self.show_wallet_info()

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.go_back
        )
        back_button.grid(row=6, column=1, columnspan=3, padx=40, pady=40)

    def clear_form_frame(self):
        for widget in self.form_frame.winfo_children():
            widget.destroy()

    def show_wallet_info(self):
        self.clear_form_frame()
        description = ctk.CTkLabel(
            self.form_frame,
            text="Choose an action to top up your wallet, redeem earned points, or apply a gift card.",
            font=("Arial", 16),
            text_color="#212529",
            wraplength=720,
            justify="left"
        )
        description.grid(row=0, column=0, padx=20, pady=20, sticky="w")

    def show_top_up_form(self):
        self.clear_form_frame()
        amount_label = ctk.CTkLabel(
            self.form_frame,
            text="Enter top up amount:",
            font=("Arial", 18),
            text_color="#212529"
        )
        amount_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        amount_entry = ctk.CTkEntry(
            self.form_frame, placeholder_text="Amount in dollars")
        amount_entry.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")

        confirm_button = ctk.CTkButton(
            self.form_frame,
            text="Add Funds",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.process_top_up(amount_entry.get())
        )
        confirm_button.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="w")

    def process_top_up(self, amount_text):
        try:
            amount = float(amount_text)
        except ValueError:
            messagebox.showwarning(
                "Invalid Amount", "Please enter a valid number.")
            return

        if amount <= 0:
            messagebox.showwarning(
                "Invalid Amount", "Top up amount must be greater than zero.")
            return

        wallet, points = self.read_wallet_data()
        wallet += amount
        if self.write_wallet_data(wallet, points):
            self.update_wallet_display(wallet, points)
            messagebox.showinfo("Top Up Complete",
                                f"${amount:.2f} added to your wallet.")

    def show_redeem_points_form(self):
        self.clear_form_frame()
        wallet, points = self.read_wallet_data()
        if points < self.POINTS_PER_DOLLAR:
            empty_label = ctk.CTkLabel(
                self.form_frame,
                text=f"You need at least {self.POINTS_PER_DOLLAR} points to redeem.",
                font=("Arial", 18),
                text_color="#212529"
            )
            empty_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")
            return

        points_label = ctk.CTkLabel(
            self.form_frame,
            text=f"Available points: {points}",
            font=("Arial", 18),
            text_color="#212529"
        )
        points_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        redeem_label = ctk.CTkLabel(
            self.form_frame,
            text=f"Enter points to redeem ({self.POINTS_PER_DOLLAR} points = $1):",
            font=("Arial", 18),
            text_color="#212529"
        )
        redeem_label.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="w")

        redeem_entry = ctk.CTkEntry(
            self.form_frame, placeholder_text="Points to redeem")
        redeem_entry.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="ew")

        redeem_button = ctk.CTkButton(
            self.form_frame,
            text="Redeem",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.process_redeem_points(redeem_entry.get())
        )
        redeem_button.grid(row=3, column=0, padx=20, pady=(0, 20), sticky="w")

    def process_redeem_points(self, points_text):
        try:
            redeem_points = int(points_text)
        except ValueError:
            messagebox.showwarning(
                "Invalid Points", "Enter a whole number of points.")
            return

        wallet, points = self.read_wallet_data()
        if redeem_points <= 0:
            messagebox.showwarning(
                "Invalid Points", "Enter a positive number of points.")
            return

        if redeem_points > points:
            messagebox.showwarning(
                "Too Many Points", "You do not have that many points.")
            return

        if redeem_points % self.POINTS_PER_DOLLAR != 0:
            messagebox.showwarning(
                "Invalid Points", f"Redeem in multiples of {self.POINTS_PER_DOLLAR} points.")
            return

        credit = redeem_points / self.POINTS_PER_DOLLAR
        wallet += credit
        points -= redeem_points

        if self.write_wallet_data(wallet, points):
            self.update_wallet_display(wallet, points)
            messagebox.showinfo(
                "Redeem Complete", f"Redeemed {redeem_points} points for ${credit:.2f}.")

    def show_gift_card_form(self):
        self.clear_form_frame()
        code_label = ctk.CTkLabel(
            self.form_frame,
            text="Enter gift card code:",
            font=("Arial", 18),
            text_color="#212529"
        )
        code_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        code_entry = ctk.CTkEntry(
            self.form_frame, placeholder_text="Gift card code")
        code_entry.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")

        apply_button = ctk.CTkButton(
            self.form_frame,
            text="Apply Gift Card",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.process_gift_card(code_entry.get())
        )
        apply_button.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="w")

    def process_gift_card(self, code_text):
        code = code_text.strip().upper()
        if not code:
            messagebox.showwarning(
                "Missing Code", "Please enter a gift card code.")
            return

        if code not in self.GIFT_CARD_VALUES:
            messagebox.showwarning(
                "Invalid Code", "That gift card code is not valid.")
            return

        wallet, points = self.read_wallet_data()
        wallet += self.GIFT_CARD_VALUES[code]
        if self.write_wallet_data(wallet, points):
            self.update_wallet_display(wallet, points)
            messagebox.showinfo(
                "Gift Card Applied", f"${self.GIFT_CARD_VALUES[code]:.2f} has been added to your wallet.")

    def update_wallet_display(self, wallet=None, points=None):
        if wallet is None or points is None:
            wallet, points = self.read_wallet_data()

        self.balance_label.configure(text=f"Current Balance: ${wallet:.2f}")
        self.points_label.configure(text=f"Current Points: {points}")
