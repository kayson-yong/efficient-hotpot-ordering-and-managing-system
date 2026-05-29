import csv
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import os
import re
from datetime import datetime

from payment import PaymentProcessor


class menu_module(ctk.CTkFrame):
    def __init__(self, master, username, role="customer", order_info=None):
        super().__init__(master)

        self.master = master
        self.username = username
        self.role = role
        self.order_info = order_info or {}

        # Load MENU DATA from text file
        self.menu_data = self.load_menu_data()
        self.image_cache = {}  # Cache images to avoid reloading

        # Tracking to know current categories
        self.category_frames = {}
        self.category_buttons = {}
        self.active_category = None

        # Memory for Cart Items
        self.cart_items = {}

        # Payment integration
        self.payment_processor = PaymentProcessor()
        self.payment_method_var = ctk.StringVar(value="Credit Card")

        # Menu Data Container
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.menu_page = ctk.CTkFrame(self, fg_color="transparent")
        self.menu_page.grid(row=0, column=1, sticky="nsew")
        self.menu_page.grid_columnconfigure(0, weight=1)
        self.menu_page.grid_rowconfigure(0, weight=1)

        # Setup Components
        self.setup_sidebar_menu_navigation()
        self.setup_menu_scroll()
        self.setup_checkout_bottom_bar()
        self.setup_checkout_page()
        self.setup_payment_page()

    def go_back(self):
        if self.role == "manager":
            self.master.show_manager_page(self.username)
        elif self.role == "employee":
            self.master.show_employee_page(self.username)
        else:
            self.master.show_customer_page(self.username)

    def load_menu_data(self):
        """Load menu data from text file"""
        try:
            # Get the directory of this file and navigate to data folder
            current_dir = os.path.dirname(os.path.abspath(__file__))
            menu_file = os.path.join(current_dir, "data", "menu.txt")

            menu_data = {}
            current_category = None

            with open(menu_file, 'r') as f:
                for line in f:
                    line = line.strip()

                    # Skip empty lines
                    if not line:
                        continue

                    # Check if it's a category header
                    if line.startswith('[') and line.endswith(']'):
                        current_category = line[1:-1]  # Extract category name
                        menu_data[current_category] = []
                    # Parse menu item line
                    elif current_category and '|' in line:
                        parts = line.split('|')
                        if len(parts) == 4:
                            item = {
                                "ID": parts[0],
                                "Name": parts[1],
                                "Price": float(parts[2]),
                                "Image": parts[3]}

                            menu_data[current_category].append(item)

            return menu_data
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load menu: {e}")
            return {}

    def users_data_file(self):
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "users.txt")

    def read_user_wallet(self):
        file_path = self.users_data_file()
        try:
            with open(file_path, "r") as f:
                lines = [line.strip() for line in f.readlines() if line.strip()]
        except FileNotFoundError:
            return 0.0

        for line in lines[1:]:
            parts = [part.strip() for part in line.split(",")]
            if len(parts) >= 4 and parts[0] == self.username:
                try:
                    return float(parts[3]) if parts[3] else 0.0
                except ValueError:
                    return 0.0

        return 0.0

    def write_user_wallet(self, wallet_amount):
        file_path = self.users_data_file()
        if not os.path.exists(file_path):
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
                if len(parts) < 4:
                    f.write(line)
                    continue

                if parts[0] == self.username:
                    if len(parts) < 5:
                        parts += ["0"] * (5 - len(parts))
                    parts[3] = f"{wallet_amount:.2f}"
                    f.write(",".join(parts) + "\n")
                else:
                    f.write(line)

        return True

    def setup_sidebar_menu_navigation(self):
        # Sidebar Menu Configurations
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.sidebar.grid_propagate(False)

        title = ctk.CTkLabel(self.sidebar, text="Menu",
                             font=("Arial", 36, "bold"))
        title.pack(pady=25, padx=15, anchor="w")

        for category in self.menu_data.keys():
            btn = ctk.CTkButton(
                self.sidebar,
                text=f"  {category}",
                height=45,
                corner_radius=8,
                fg_color="#AA381E",
                text_color=("gray10", "gray90"),
                hover_color=("#FFB81C"),
                anchor="w",
                font=("Arial", 16),
                command=lambda cat=category: self.show_category(cat))
            btn.pack(fill="x", pady=5, padx=10)
            self.category_buttons[category] = btn

        back_button = ctk.CTkButton(
            self.sidebar,
            text="Back",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.go_back)
        back_button.pack(side="bottom", fill="x", padx=10, pady=20)

    def create_food_frame(self, parent, item, row, col, category):
        # To Label Name and Price of Items
        card = ctk.CTkFrame(parent, corner_radius=12, height=280)
        card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        card.grid_propagate(False)

        # Load and display image
        image_path = item.get("Image", "")
        current_dir = os.path.dirname(os.path.abspath(__file__))
        full_image_path = os.path.join(current_dir, image_path)

        if image_path and os.path.exists(full_image_path):
            try:
                # Cache images for performance
                if full_image_path not in self.image_cache:
                    pil_image = Image.open(full_image_path)
                    pil_image.thumbnail((280, 130), Image.Resampling.LANCZOS)
                    self.image_cache[full_image_path] = ctk.CTkImage(
                        light_image=pil_image, size=(280, 130))

                image_label = ctk.CTkLabel(
                    card, image=self.image_cache[full_image_path], text="")
                image_label.pack(fill="both", expand=True, padx=5, pady=(5, 0))
            except Exception as e:
                # If image loading fails, show placeholder
                placeholder = ctk.CTkLabel(card, text="🍜", font=("Arial", 40))
                placeholder.pack(fill="both", expand=True, padx=5, pady=(5, 0))
        else:
            # Show placeholder if image doesn't exist
            placeholder = ctk.CTkLabel(
                card, text="🍜", font=("Arial", 40), fg_color="gray20")
            placeholder.pack(fill="both", expand=True, padx=5, pady=(5, 0))

        name_label = ctk.CTkLabel(
            card, text=item["Name"], font=("Arial", 13, "bold"), anchor="w", wraplength=250)
        name_label.pack(fill="x", padx=10, pady=(8, 2))

        price_label = ctk.CTkLabel(
            card,
            text=f"RM{item['Price']:.2f}",
            font=("Arial", 14),
            text_color="#408e53",
            anchor="w",)
        price_label.pack(fill="x", padx=10, pady=(0, 5))

        quantity_frame = ctk.CTkFrame(card, fg_color="transparent")
        quantity_frame.pack(fill="x", padx=10, pady=(0, 8))
        quantity_frame.grid_columnconfigure(1, weight=1)

        quantity_var = ctk.IntVar(value=1)

        decrement_btn = ctk.CTkButton(
            quantity_frame,
            text="-",
            width=30,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            height=28,
            corner_radius=6,
            command=lambda var=quantity_var: self.change_quantity(var, -1))
        decrement_btn.grid(row=0, column=0, padx=(0, 3))

        quantity_label = ctk.CTkLabel(
            quantity_frame,
            textvariable=quantity_var,
            width=35,
            anchor="center",
            font=("Arial", 13, "bold"))

        quantity_label.grid(row=0, column=1)

        increment_btn = ctk.CTkButton(
            quantity_frame,
            text="+",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            width=30,
            height=28,
            corner_radius=6,
            command=lambda var=quantity_var: self.change_quantity(var, 1))
        increment_btn.grid(row=0, column=2, padx=(3, 0))

        add_btn = ctk.CTkButton(
            card,
            text="+ Add to Order",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            height=28,
            corner_radius=6,
            command=lambda: self.add_to_cart(
                item["Name"], item["Price"], quantity_var.get(
                ), item["ID"], category))

        add_btn.pack(side="bottom", fill="x", padx=10, pady=(0, 10))

    def setup_menu_scroll(self):
        # Makes it Scrollable
        for category, items in self.menu_data.items():
            scroll_frame = ctk.CTkScrollableFrame(
                self.menu_page, corner_radius=0, fg_color="transparent")

            scroll_frame.grid_columnconfigure(
                (0, 1), weight=1, uniform="equal")

            # Math / places Food (Names/Prices) into it's own frame
            for index, item in enumerate(items):
                row = index // 2
                col = index % 2
                self.create_food_frame(scroll_frame, item, row, col, category)

            self.category_frames[category] = scroll_frame

        self.show_category(list(self.menu_data.keys())[0])

    def show_category(self, category_name):
        for cat, btn in self.category_buttons.items():
            if cat == category_name:
                btn.configure(
                    fg_color="#AA381E",
                    hover_color="#AA381E",
                    text_color="white",)

            else:
                btn.configure(
                    fg_color="transparent",
                    hover_color="#AA381E",
                    text_color=("gray10", "gray90"))

        # Hides Previous Category and shows a new one
        if self.active_category:
            self.category_frames[self.active_category].grid_forget()

        # Let users know current cateogry / Configuration for active button
        self.category_frames[category_name].grid(
            row=0, column=0, sticky="nsew", padx=15, pady=(15, 80))

        self.active_category = category_name

    def setup_checkout_bottom_bar(self):
        # Checkout Bar at bottom screen
        self.bottom_bar = ctk.CTkFrame(
            self.menu_page, height=60, fg_color="#408e53", corner_radius=10)
        self.bottom_bar.place(relx=0.05, rely=0.88,
                              relwidth=0.9, relheight=0.09)

        self.cart_label = ctk.CTkLabel(
            self.bottom_bar,
            text="Cart: 0 items (RM0.00)",
            text_color="white",
            font=("Arial", 20, "bold"))

        # padx will move the cart, increase = more left, decrease =  more right
        self.cart_label.pack(side="left", padx=10)

        view_cart_btn = ctk.CTkButton(
            self.bottom_bar,
            text="View Cart 🛒",
            font=("Arial", 20, "bold"),
            fg_color="#1b572a",
            hover_color="#286643",
            command=self.show_checkout_page)

        view_cart_btn.pack(side="right", padx=30, pady=5)

    def setup_checkout_page(self):
        # Checkout Page Configurations
        self.checkout_page = ctk.CTkScrollableFrame(self, corner_radius=0)

        title = ctk.CTkLabel(
            self.checkout_page, text="Checkout", font=("Arial", 50, "bold"))
        title.pack(pady=30)

        self.checkout_status_label = ctk.CTkLabel(
            self.checkout_page, text="Your cart is empty!", font=("Arial", 30))
        self.checkout_status_label.pack(pady=20)

        self.checkout_items_frame = ctk.CTkFrame(
            self.checkout_page, fg_color="transparent")
        self.checkout_items_frame.pack(
            fill="both", expand=True, padx=20, pady=10)

        self.total_label = ctk.CTkLabel(
            self.checkout_page, text="", font=("Arial", 20, "bold"))
        self.total_label.pack(pady=(5, 20))

        # Config for Back to Menu Button
        back_btn = ctk.CTkButton(
            self.checkout_page,
            text="← Back to Menu",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.show_menu_page)

        back_btn.pack(pady=10)

        # Config for Clear Cart Button
        clear_cart_btn = ctk.CTkButton(
            self.checkout_page,
            text="Clear Cart",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.clear_cart)

        clear_cart_btn.pack(pady=10)

        self.pay_cart_btn = ctk.CTkButton(
            self.checkout_page,
            text="Pay Now",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.pay_cart)

        self.pay_cart_btn.pack(pady=10)

    def setup_payment_page(self):
        self.payment_page = ctk.CTkScrollableFrame(self, corner_radius=0)

        title = ctk.CTkLabel(
            self.payment_page, text="Payment", font=("Arial", 50, "bold"))
        title.pack(pady=30)

        self.payment_summary_label = ctk.CTkLabel(
            self.payment_page,
            text="Order total: RM0.00",
            font=("Arial", 24, "bold"),
            text_color="#FFB81C")

        self.payment_summary_label.pack(pady=(0, 10))

        payment_method_title = ctk.CTkLabel(
            self.payment_page,
            text="Select Payment Method",
            font=("Arial", 24, "bold"))

        payment_method_title.pack(pady=(0, 5))

        self.payment_method_selector = ctk.CTkOptionMenu(
            self.payment_page,
            variable=self.payment_method_var,
            values=self.payment_processor.available_payment_methods(),
            font=("Arial", 18),
            fg_color="#408e53",
            button_color="#1b572a",
            button_hover_color="#FFB81C",
            command=self.update_payment_form)

        self.payment_method_selector.pack(pady=(0, 10))

        self.payment_instructions_label = ctk.CTkLabel(
            self.payment_page,
            text="Enter your card details to complete the payment.",
            font=("Arial", 18))

        self.payment_instructions_label.pack(pady=(0, 10))

        self.card_fields_frame = ctk.CTkFrame(
            self.payment_page, fg_color="transparent")

        self.card_fields_frame.pack(fill="x", padx=20, pady=10)

        card_holder_label = ctk.CTkLabel(
            self.card_fields_frame,
            text="Card Holder Name",
            anchor="w",
            font=("Arial", 18, "bold"))

        card_holder_label.pack(fill="x", pady=(0, 5))

        self.card_holder_entry = ctk.CTkEntry(
            self.card_fields_frame,
            placeholder_text="Name on card",
            font=("Arial", 18))

        self.card_holder_entry.pack(fill="x", pady=(0, 10))

        card_number_label = ctk.CTkLabel(
            self.card_fields_frame,
            text="Card Number",
            anchor="w",
            font=("Arial", 18, "bold"))

        card_number_label.pack(fill="x", pady=(0, 5))

        self.card_number_entry = ctk.CTkEntry(
            self.card_fields_frame,
            placeholder_text="1234567890123456",
            font=("Arial", 18))

        self.card_number_entry.pack(fill="x", pady=(0, 10))

        card_expiry_label = ctk.CTkLabel(
            self.card_fields_frame,
            text="Expiry (MM/YY)",
            anchor="w",
            font=("Arial", 18, "bold"))

        card_expiry_label.pack(fill="x", pady=(0, 5))

        self.card_expiry_entry = ctk.CTkEntry(
            self.card_fields_frame,
            placeholder_text="12/29",
            font=("Arial", 18))

        self.card_expiry_entry.pack(fill="x", pady=(0, 10))

        card_cvv_label = ctk.CTkLabel(
            self.card_fields_frame,
            text="CVV",
            anchor="w",
            font=("Arial", 18, "bold"))

        card_cvv_label.pack(fill="x", pady=(0, 5))

        self.card_cvv_entry = ctk.CTkEntry(
            self.card_fields_frame,
            placeholder_text="123",
            font=("Arial", 18))

        self.card_cvv_entry.pack(fill="x", pady=(0, 10))

        self.payment_status_label = ctk.CTkLabel(
            self.payment_page,
            text="Choose a payment method and fill in card details if required.",
            font=("Arial", 16),
            text_color="#FFB81C")

        self.payment_status_label.pack(pady=(0, 10))

        self.phone_fields_frame = ctk.CTkFrame(
            self.payment_page, fg_color="transparent")

        self.country_code_label = ctk.CTkLabel(
            self.phone_fields_frame,
            text="Country Code",
            anchor="w",
            font=("Arial", 18, "bold"))

        self.country_code_label.pack(fill="x", pady=(0, 5))
        self.country_code_entry = ctk.CTkEntry(
            self.phone_fields_frame,
            placeholder_text="e.g. +60",
            font=("Arial", 18))

        self.country_code_entry.pack(fill="x", pady=(0, 10))

        self.phone_number_label = ctk.CTkLabel(
            self.phone_fields_frame,
            text="Phone Number",
            anchor="w",
            font=("Arial", 18, "bold"))

        self.phone_number_label.pack(fill="x", pady=(0, 5))
        self.phone_number_entry = ctk.CTkEntry(
            self.phone_fields_frame,
            placeholder_text="e.g. 123456789",
            font=("Arial", 18))

        self.phone_number_entry.pack(fill="x", pady=(0, 10))

        self.payment_suggestion_label = ctk.CTkLabel(
            self.payment_page,
            text="Suggestions / Feedback",
            font=("Arial", 18, "bold"))

        self.payment_suggestion_label.pack(pady=(20, 5))

        self.payment_suggestion_textbox = ctk.CTkTextbox(
            self.payment_page,
            width=700,
            height=120,
            font=("Arial", 16))

        self.payment_suggestion_textbox.pack(fill="x", padx=20, pady=(0, 20))

        self.payment_success_frame = ctk.CTkFrame(
            self.payment_page,
            fg_color="#AA381E",
            corner_radius=12)

        self.payment_success_frame.pack(fill="x", padx=20, pady=10)
        self.payment_success_frame.pack_forget()

        self.payment_success_label = ctk.CTkLabel(
            self.payment_success_frame,
            text="Thank You!",
            font=("Arial", 34, "bold"),
            text_color="#FFB81C")

        self.payment_success_label.pack(pady=(15, 5))

        self.payment_success_details_label = ctk.CTkLabel(
            self.payment_success_frame,
            text="Your payment was completed successfully.",
            font=("Arial", 26),
            text_color="white")

        self.payment_success_details_label.pack(pady=(0, 15))

        self.back_to_checkout_btn = ctk.CTkButton(
            self.payment_page,
            text="← Back to Checkout",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.show_checkout_page)

        self.back_to_checkout_btn.pack(pady=10)

        self.confirm_payment_btn = ctk.CTkButton(
            self.payment_page,
            text="Confirm Payment",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.process_payment_page)

        self.confirm_payment_btn.pack(pady=10)

        self.update_payment_form()

    def show_payment_success_state(self, result):
        self.confirm_payment_btn.pack_forget()
        self.back_to_checkout_btn.configure(
            text="Back to Menu",
            command=self.show_menu_page)

        self.card_fields_frame.pack_forget()
        self.payment_success_details_label.configure(
            text=(
                f"Your order {result['order_id']} has been paid successfully via "
                f"{result['payment_method']}. Thank you for dining with us!"))

        self.payment_success_frame.pack(fill="x", padx=20, pady=10)
        self.payment_status_label.configure(
            text="Payment completed successfully.")

    def show_menu_page(self):
        # Back to menu from checkout page
        self.checkout_page.grid_forget()
        self.payment_page.grid_forget()
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.menu_page.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)

    def show_checkout_page(self):
        # The Checkout Page
        self.sidebar.grid_forget()
        self.menu_page.grid_forget()
        self.payment_page.grid_forget()
        self.refresh_checkout_items()
        self.checkout_page.grid(
            row=0, column=1, sticky="nsew", padx=0, pady=0)

    def show_payment_page(self):
        if not self.cart_items:
            messagebox.showwarning(
                "Cart is Empty",
                "Your cart is empty. Add items before paying.")
            return

        self.payment_success_frame.pack_forget()
        self.confirm_payment_btn.pack(pady=10)
        self.back_to_checkout_btn.configure(
            text="← Back to Checkout",
            command=self.show_checkout_page)

        self.menu_page.grid_forget()
        self.checkout_page.grid_forget()
        self.payment_summary_label.configure(
            text=f"Order total: RM{self._calculate_total():.2f}")

        self.update_payment_form()
        self.payment_page.grid(
            row=0, column=1, sticky="nsew", padx=0, pady=0)

    def change_quantity(self, quantity_var, delta):
        new_value = max(1, quantity_var.get() + delta)
        quantity_var.set(new_value)

    def add_to_cart(self, name, price, quantity, item_id=None, category=None):
        # Check if adding soup base exceeds limit of 4
        if category == "Soup Base":
            soup_base_quantity = sum(
                item["Quantity"]
                for item in self.cart_items.values()
                if item.get("Category") == "Soup Base")

            if soup_base_quantity + quantity > 4:
                messagebox.showwarning(
                    "Limit Exceeded",
                    "You can only select up to 4 soup bases. Current selection would exceed this limit.",)

                return

        key = item_id or name
        if key in self.cart_items:
            self.cart_items[key]["Quantity"] += quantity
        else:
            self.cart_items[key] = {
                "ID": item_id,
                "Name": name,
                "Price": price,
                "Quantity": quantity,
                "Category": category}

        self.update_cart_summary()

    def remove_item_from_cart(self, item_id):
        if item_id not in self.cart_items:
            return

        del self.cart_items[item_id]
        self.update_cart_summary()
        self.refresh_checkout_items()

    def clear_cart(self):
        self.cart_items.clear()
        self.update_cart_summary()
        self.refresh_checkout_items()

    def update_payment_form(self, selected_method=None):
        method = selected_method or self.payment_method_var.get()

        if method in ("Credit Card", "Debit Card"):
            self.card_fields_frame.pack(fill="x", padx=20, pady=10)
            self.phone_fields_frame.pack_forget()
            self.payment_instructions_label.configure(
                text="Card details are required for this payment method.")

            self.payment_status_label.configure(
                text=f"Selected {method}. Enter the card details below to complete payment.")

        elif method == "Cash":
            self.card_fields_frame.pack_forget()
            self.phone_fields_frame.pack_forget()
            self.payment_instructions_label.configure(
                text="Please pay at the counter when you arrive.")

            self.payment_status_label.configure(
                text="Selected Cash. Please pay at the counter.")

        elif method in ("Touch 'n Go", "Boost"):
            self.card_fields_frame.pack_forget()
            self.phone_fields_frame.pack(fill="x", padx=20, pady=10)
            self.payment_instructions_label.configure(
                text="Enter your country code and phone number for this e-wallet payment.")

            self.payment_status_label.configure(
                text=f"Selected {method}. Provide the phone number details below.")

        elif method == "Wallet":
            self.card_fields_frame.pack_forget()
            self.phone_fields_frame.pack_forget()
            wallet_balance = self.read_user_wallet()
            self.payment_instructions_label.configure(
                text=(
                    "Wallet payment will use your stored wallet balance. "
                    f"Current balance: RM{wallet_balance:.2f}."
                ))

            self.payment_status_label.configure(
                text="Selected Wallet. Your balance will be checked at payment time.")

        else:
            self.card_fields_frame.pack_forget()
            self.phone_fields_frame.pack_forget()
            self.payment_instructions_label.configure(
                text="No extra details are required for this payment method.")

            self.payment_status_label.configure(
                text=f"Selected {method}. Continue to complete payment.")

    def _calculate_total(self):
        return sum(
            item["Price"] * item["Quantity"] for item in self.cart_items.values())

    def _validate_card_details(self):
        payment_method = self.payment_method_var.get()
        if payment_method not in ("Credit Card", "Debit Card"):
            return True, {}

        card_holder = self.card_holder_entry.get().strip()
        card_number = self.card_number_entry.get().strip()
        card_expiry = self.card_expiry_entry.get().strip()
        card_cvv = self.card_cvv_entry.get().strip()

        if not card_holder:
            return False, "Please enter the card holder name."

        if not card_number.isdigit() or len(card_number) < 13 or len(card_number) > 19:
            return False, "Card number must contain 13 to 19 digits."

        if not re.match(r"^(0[1-9]|1[0-2])\/\d{2}$", card_expiry):
            return False, "Expiry must be in MM/YY format."

        if not card_cvv.isdigit() or len(card_cvv) not in (3, 4):
            return False, "CVV must be 3 or 4 digits."

        return True, {
            "card_holder": card_holder,
            "card_number": card_number,
            "card_expiry": card_expiry,
            "card_cvv": card_cvv}

    def clear_card_inputs(self):
        self.card_holder_entry.delete(0, "end")
        self.card_number_entry.delete(0, "end")
        self.card_expiry_entry.delete(0, "end")
        self.card_cvv_entry.delete(0, "end")

    def clear_phone_inputs(self):
        self.country_code_entry.delete(0, "end")
        self.phone_number_entry.delete(0, "end")

    def _validate_phone_details(self):
        country_code = self.country_code_entry.get().strip()
        phone_number = self.phone_number_entry.get().strip()

        if not country_code:
            return False, "Please enter your country code."

        if not phone_number:
            return False, "Please enter your phone number."

        if not re.match(r"^\+?\d+$", country_code):
            return False, "Country code should contain only numbers and an optional leading '+'."

        if not phone_number.isdigit():
            return False, "Phone number should contain only digits."

        return True, {
            "country_code": country_code,
            "phone_number": phone_number}

    def save_suggestion(self, username, suggestion):
        data_dir = os.path.join(os.path.dirname(
            os.path.abspath(__file__)), "data")
        os.makedirs(data_dir, exist_ok=True)
        feedback_file = os.path.join(data_dir, "feedback.txt")

        if not os.path.exists(feedback_file):
            with open(feedback_file, "w", newline="") as file:
                file.write("username,date,time,suggestion\n")

        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")

        sanitized_suggestion = suggestion.replace("\n", " ").replace("\r", " ")
        with open(feedback_file, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                [username, date_str, time_str, sanitized_suggestion])

    def pay_cart(self):
        if not self.cart_items:
            messagebox.showwarning(
                "Cart is Empty",
                "Your cart is empty. Add items before paying.")

            return

        self.show_payment_page()

    def process_payment_page(self):
        if not self.cart_items:
            messagebox.showwarning(
                "Cart is Empty",
                "Your cart is empty. Add items before paying.")

            return

        total_price = self._calculate_total()
        payment_method = self.payment_method_var.get()

        if payment_method in ("Touch 'n Go", "Boost"):
            is_valid, card_details_or_message = self._validate_phone_details()
            if not is_valid:
                messagebox.showerror("Missing Payment Details",
                                     card_details_or_message)
                self.payment_status_label.configure(
                    text=f"Payment blocked: {card_details_or_message}")

                return
            payment_details = card_details_or_message
        elif payment_method in ("Credit Card", "Debit Card"):
            is_valid, card_details_or_message = self._validate_card_details()
            if not is_valid:
                messagebox.showerror("Missing Payment Details",
                                     card_details_or_message)
                self.payment_status_label.configure(
                    text=f"Payment blocked: {card_details_or_message}")

                return
            payment_details = card_details_or_message
        elif payment_method == "Wallet":
            if self.username == "Guest":
                messagebox.showerror(
                    "Wallet Unavailable",
                    "Wallet payment is not available for guest checkout.")
                self.payment_status_label.configure(
                    text="Wallet payment is not available for Guest.")
                return

            wallet_balance = self.read_user_wallet()
            if total_price > wallet_balance:
                messagebox.showerror(
                    "Insufficient Wallet Balance",
                    f"Your wallet balance is RM{wallet_balance:.2f}, which is insufficient for this purchase.")
                self.payment_status_label.configure(
                    text="Wallet payment blocked: insufficient funds.")
                return

            payment_details = {}
            if not self.write_user_wallet(wallet_balance - total_price):
                messagebox.showerror(
                    "Wallet Update Failed",
                    "Could not deduct the amount from your wallet. Please try again.")
                self.payment_status_label.configure(
                    text="Failed to update wallet balance.")
                return
        else:
            payment_details = {}

        confirm = messagebox.askyesno(
            "Confirm Payment",
            (
                f"Payment method: {payment_method}\n"
                f"Total amount due is RM{total_price:.2f}.\n"
                "Proceed to pay?"
            ))

        if not confirm:
            return

        self.confirm_payment_btn.configure(state="disabled")
        self.payment_status_label.configure(
            text=f"Processing payment via {payment_method}...")

        result = self.payment_processor.process_payment(
            username=self.username,
            amount=total_price,
            payment_method=payment_method,
            order_items=self.cart_items,
            card_details=payment_details if isinstance(
                payment_details, dict) else None)

        if result["status"] == "success":
            suggestion = self.payment_suggestion_textbox.get(
                "0.0", "end").strip()
            if suggestion:
                self.save_suggestion(self.username, suggestion)
            messagebox.showinfo("Payment Successful", result["message"])
            self.payment_status_label.configure(
                text=(
                    f"Payment complete via {payment_method}. "
                    f"Order {result['order_id']} recorded."))

            self.clear_card_inputs()
            self.clear_phone_inputs()
            self.payment_suggestion_textbox.delete("0.0", "end")
            self.clear_cart()
            self.show_payment_success_state(result)
        else:
            messagebox.showerror("Payment Failed", result["message"])
            self.payment_status_label.configure(
                text=f"Payment failed: {result['message']}")

        self.confirm_payment_btn.configure(state="normal")

    def update_cart_summary(self):
        total_items = sum(item["Quantity"]
                          for item in self.cart_items.values())
        total_price = sum(
            item["Price"] * item["Quantity"] for item in self.cart_items.values())

        self.cart_label.configure(
            text=f"Cart: {total_items} items (RM{total_price:.2f})")

    def refresh_checkout_items(self):
        for widget in self.checkout_items_frame.winfo_children():
            widget.destroy()

        if not self.cart_items:
            self.checkout_status_label.configure(
                text="Your cart is empty!", font=("Arial", 30, "bold"))

            self.total_label.configure(text="Total: RM0.00")
            self.pay_cart_btn.configure(state="disabled")
            return

        self.checkout_status_label.configure(
            text="Your Cart", font=("Arial", 30, "bold"))

        self.pay_cart_btn.configure(state="normal")

        for row, (item_id, item) in enumerate(self.cart_items.items()):
            item_row = ctk.CTkFrame(
                self.checkout_items_frame, fg_color="#2b2b2b")
            item_row.pack(fill="x", pady=6, padx=10)
            item_row.grid_columnconfigure(0, weight=1)

            item_text = f"{item['Name']} x{item['Quantity']} – RM{item['Price'] * item['Quantity']:.2f}"
            item_label = ctk.CTkLabel(item_row, text=item_text, anchor="w")
            item_label.grid(row=0, column=0, sticky="w", padx=(10, 5), pady=10)

            remove_btn = ctk.CTkButton(
                item_row,
                text="Remove",
                width=100,
                fg_color="#c0392b",
                hover_color="#e74c3c",
                command=lambda iid=item_id: self.remove_item_from_cart(iid))

            remove_btn.grid(row=0, column=1, sticky="e", padx=(5, 10), pady=10)

        total_price = sum(
            item["Price"] * item["Quantity"] for item in self.cart_items.values())

        self.total_label.configure(text=f"Total: RM{total_price:.2f}")
