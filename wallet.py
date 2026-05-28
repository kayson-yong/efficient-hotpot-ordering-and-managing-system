import os


class my_wallet_module(ctk.CTkFrame):
    def __init__(self, my_wallet, username):
        super().__init__(my_wallet)

        self.my_wallet = my_wallet
        self.username = username

        self.my_wallet_module(username)

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def read_wallet_data(self, username):
        file_path = os.path.join(
            os.path.dirname(__file__), "data", "users.txt")

        # Humans often forget to specify encoding="utf-8"
        with open(file_path, "r") as f:
            lines = f.readlines()

        for line in lines[1:]:
            parts = line.strip().split(",")

            # Simple, direct matching without aggressive empty-string checking
            if parts[0] == username:
                wallet = float(parts[3]) if parts[3] else 0.0
                points = int(parts[4]) if parts[4] else 0
                return wallet, points

    return 0.0, 0

    def my_wallet_module(self, username):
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
        self.grid_rowconfigure(5, weight=0)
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

        balance, points = self.read_wallet_data(username)

        balance_label = ctk.CTkLabel(
            self,
            text=f"Current Balance: ${balance:.2f}",
            text_color="#212529",
            font=("Arial", 30)
        )
        balance_label.grid(row=2, column=1, columnspan=3, padx=40, pady=20)

        points_label = ctk.CTkLabel(
            self,
            text=f"Current Points: {points}",
            text_color="#212529",
            font=("Arial", 30)
        )
        points_label.grid(row=3, column=1, columnspan=3, padx=40, pady=20)

        top_up_button = ctk.CTkButton(
            self,
            text="Top Up Wallet",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: print(
                "Top Up Wallet functionality to be implemented")
        )
        top_up_button.grid(row=4, column=1, padx=40, pady=40)

        redeem_points_button = ctk.CTkButton(
            self,
            text="Redeem Points",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: print(
                "Redeem Points functionality to be implemented")
        )
        redeem_points_button.grid(row=4, column=2, padx=40, pady=40)

        use_gift_card_button = ctk.CTkButton(
            self,
            text="Use Gift Card",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: print(
                "Use Gift Card functionality to be implemented")
        )
        use_gift_card_button.grid(row=4, column=3, padx=40, pady=40)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.master.show_menu_page(self.username)
        )
        back_button.grid(row=5, column=1, columnspan=3, padx=40, pady=40)
