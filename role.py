import customtkinter as ctk
import tkinter


# Customer module
class customer_module(ctk.CTkFrame):
    def __init__(self, customer, username):
        super().__init__(customer)

        self.customer = customer
        self.username = username

        self.customer_module(username)

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def customer_module(self, username):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=1)

        # self.background_image = ctk.CTkImage(Image.open(
        # "other_images/background_launch_image.jpg"), size=(1920, 1080))
        # self.background_image_label = ctk.CTkLabel(
        # image=self.background_image, text="", master=self)
        # self.background_image_label.grid(
        # row=0, column=0, rowspan=5, columnspan=5, sticky="nsew")

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 32, "bold"),
            bg_color="#E6DEC9",
        )
        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),
            bg_color="#E6DEC9"
        )
        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=lambda: self.customer.show_menu_page(self.username)
        )
        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=lambda: self.customer.show_menu_page(self.username)
        )
        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        if username != "Guest":
            my_wallet_button = ctk.CTkButton(
                self,
                text="My Wallet",
                width=220,
                height=45,
                bg_color="#E6DEC9",
                # command=
            )
            my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))


# Employee module
class employee_module(ctk.CTkFrame):
    def __init__(self, employee, username):
        super().__init__(employee)

        self.employee = employee
        self.username = username

        self.employee_module(username)

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    # Launch page for manager module
    def employee_module(self, username):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)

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

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 32, "bold"),
            bg_color="#E6DEC9",
        )
        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),
            bg_color="#E6DEC9"
        )
        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=lambda: self.employee.show_menu_page(self.username)
        )
        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=lambda: self.employee.show_menu_page(self.username)
        )
        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        my_wallet_button = ctk.CTkButton(
            self,
            text="My Wallet",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))

        clockin_clockout_button = ctk.CTkButton(
            self,
            text="Clock-in/Clock-out",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        clockin_clockout_button.grid(row=2, column=5, padx=40, pady=(0, 40))

        check_wages_button = ctk.CTkButton(
            self,
            text="Check My Wages",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        check_wages_button.grid(row=2, column=6, padx=40, pady=(0, 40))

    # To allow employees to clock-in and clock-out
    def clockin_clockout_module(self, username):
        self.clear_frame

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)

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


# Manager module
class manager_module(ctk.CTkFrame):
    def __init__(self, manager, username):
        super().__init__(manager)

        self.manager = manager
        self.username = username

        self.manager_module(username)

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    # Launch page for manager module
    def manager_module(self, username):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)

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

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 32, "bold"),
            bg_color="#E6DEC9",
        )
        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),
            bg_color="#E6DEC9"
        )
        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=lambda: self.manager.show_menu_page(self.username)
        )
        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            command=lambda: self.manager.show_menu_page(self.username)
        )
        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        my_wallet_button = ctk.CTkButton(
            self,
            text="My Wallet",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))

        review_feedback_button = ctk.CTkButton(
            self,
            text="Review Customer Feedback",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        review_feedback_button.grid(row=2, column=5, padx=40, pady=(0, 40))

        check_income_button = ctk.CTkButton(
            self,
            text="Check Income",
            width=220,
            height=45,
            bg_color="#E6DEC9",
            # command=
        )
        check_income_button.grid(row=2, column=6, padx=40, pady=(0, 40))
