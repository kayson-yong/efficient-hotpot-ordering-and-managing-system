import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import os


class menu_module(ctk.CTkFrame):
    def __init__(self, master, username):
        super().__init__(master)

        self.master = master
        self.username = username

        # Load MENU DATA from text file
        self.menu_data = self.load_menu_data()
        self.image_cache = {}  # Cache images to avoid reloading

        # Tracking to know current categories
        self.category_frames = {}
        self.category_buttons = {}
        self.active_category = None

        # Memory for Cart Items
        self.cart_items = {}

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

    def load_menu_data(self):
        """Load menu data from text file"""
        try:
            # Get the directory of this file and navigate to data folder
            current_dir = os.path.dirname(os.path.abspath(__file__))
            menu_file = os.path.join(current_dir, "data", "menu.txt")

            menu_data = {}
            current_category = None

            with open(menu_file, 'r', encoding='utf-8') as f:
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
                                "Image": parts[3]
                            }
                            menu_data[current_category].append(item)

            return menu_data
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load menu: {e}")
            return {}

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
                command=lambda cat=category: self.show_category(cat),
            )
            btn.pack(fill="x", pady=5, padx=10)
            self.category_buttons[category] = btn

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
            card, text=item["Name"], font=("Arial", 13, "bold"), anchor="w", wraplength=250
        )
        name_label.pack(fill="x", padx=10, pady=(8, 2))

        price_label = ctk.CTkLabel(
            card,
            text=f"RM{item['Price']:.2f}",
            font=("Arial", 14),
            text_color="#408e53",
            anchor="w",
        )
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
            command=lambda var=quantity_var: self.change_quantity(var, -1),
        )
        decrement_btn.grid(row=0, column=0, padx=(0, 3))

        quantity_label = ctk.CTkLabel(
            quantity_frame,
            textvariable=quantity_var,
            width=35,
            anchor="center",
            font=("Arial", 13, "bold"),
        )
        quantity_label.grid(row=0, column=1)

        increment_btn = ctk.CTkButton(
            quantity_frame,
            text="+",
            fg_color="#AA381E",
            hover_color="#FFB81C",
            width=30,
            height=28,
            corner_radius=6,
            command=lambda var=quantity_var: self.change_quantity(var, 1),
        )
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
                ), item["ID"], category
            ),
        )

        add_btn.pack(side="bottom", fill="x", padx=10, pady=(0, 10))

    def setup_menu_scroll(self):
        # Makes it Scrollable
        for category, items in self.menu_data.items():
            scroll_frame = ctk.CTkScrollableFrame(
                self.menu_page, corner_radius=0, fg_color="transparent"
            )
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
        # Hides Previous Category and shows a new one
        if self.active_category:
            self.category_frames[self.active_category].grid_forget()
            self.category_buttons[self.active_category].configure(
                fg_color="transparent", text_color=("gray10", "gray90")
            )

        # Let users know current cateogry / Configuration for active button
        self.category_frames[category_name].grid(
            row=0, column=0, sticky="nsew", padx=15, pady=(15, 80)
        )
        self.category_buttons[category_name].configure(
            fg_color="#AA381E", text_color="white"
        )

        self.active_category = category_name

    def setup_checkout_bottom_bar(self):
        # Checkout Bar at bottom screen
        self.bottom_bar = ctk.CTkFrame(
            self.menu_page, height=60, fg_color="#408e53", corner_radius=10
        )
        self.bottom_bar.place(relx=0.05, rely=0.88,
                              relwidth=0.9, relheight=0.09)

        self.cart_label = ctk.CTkLabel(
            self.bottom_bar,
            text="Cart: 0 items (RM0.00)",
            text_color="white",
            font=("Arial", 20, "bold"),
        )

        # padx will move the cart, increase = more left, decrease =  more right
        self.cart_label.pack(side="left", padx=10)

        view_cart_btn = ctk.CTkButton(
            self.bottom_bar,
            text="View Cart 🛒",
            font=("Arial", 20, "bold"),
            fg_color="#1b572a",
            hover_color="#286643",
            command=self.show_checkout_page,
        )

        view_cart_btn.pack(side="right", padx=30, pady=5)

    def setup_checkout_page(self):
        # Checkout Page Configurations
        self.checkout_page = ctk.CTkScrollableFrame(self, corner_radius=0)

        title = ctk.CTkLabel(
            self.checkout_page, text="Checkout", font=("Arial", 50, "bold")
        )
        title.pack(pady=30)

        self.checkout_status_label = ctk.CTkLabel(
            self.checkout_page, text="Your cart is empty!", font=("Arial", 30)
        )
        self.checkout_status_label.pack(pady=20)

        self.checkout_items_frame = ctk.CTkFrame(
            self.checkout_page, fg_color="transparent"
        )
        self.checkout_items_frame.pack(
            fill="both", expand=True, padx=20, pady=10)

        self.total_label = ctk.CTkLabel(
            self.checkout_page, text="", font=("Arial", 20, "bold")
        )
        self.total_label.pack(pady=(5, 20))

        # Config for Back to Menu Button
        back_btn = ctk.CTkButton(
            self.checkout_page,
            text="← Back to Menu",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.show_menu_page,
        )

        back_btn.pack(pady=10)

        # Config for Clear Cart Button
        clear_cart_btn = ctk.CTkButton(
            self.checkout_page,
            text="Clear Cart",
            font=("Arial", 20, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.clear_cart,
        )

        clear_cart_btn.pack(pady=10)

        self.pay_cart_btn = ctk.CTkButton(
            self.checkout_page,
            text="Pay Now",
            font=("Arial", 20, "bold"),
            fg_color="#2d8aff",
            hover_color="#3b95ff",
            command=self.pay_cart,
        )

        self.pay_cart_btn.pack(pady=10)

    def show_menu_page(self):
        # Back to menu from checkout page
        self.checkout_page.grid_forget()
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.menu_page.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)

    def show_checkout_page(self):
        # The Checkout Page
        self.menu_page.grid_forget()
        self.sidebar.grid_forget()
        self.refresh_checkout_items()
        self.checkout_page.grid(
            row=0, column=0, columnspan=2, sticky="nsew", padx=0, pady=0
        )

    def change_quantity(self, quantity_var, delta):
        new_value = max(1, quantity_var.get() + delta)
        quantity_var.set(new_value)

    def add_to_cart(self, name, price, quantity, item_id=None, category=None):
        # Check if adding soup base exceeds limit of 4
        if category == "Soup Base":
            soup_base_quantity = sum(
                item["Quantity"]
                for item in self.cart_items.values()
                if item.get("Category") == "Soup Base"
            )
            if soup_base_quantity + quantity > 4:
                messagebox.showwarning(
                    "Limit Exceeded",
                    "You can only select up to 4 soup bases. Current selection would exceed this limit.",
                )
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
                "Category": category,
            }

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

    def pay_cart(self):
        if not self.cart_items:
            messagebox.showwarning(
                "Cart is Empty",
                "Your cart is empty. Add items before paying."
            )
            return

        total_price = sum(
            item["Price"] * item["Quantity"] for item in self.cart_items.values()
        )

        confirm = messagebox.askyesno(
            "Confirm Payment",
            f"Total amount due is RM{total_price:.2f}. Proceed to pay?"
        )
        if not confirm:
            return

        messagebox.showinfo(
            "Payment Successful",
            f"Payment of RM{total_price:.2f} completed. Thank you for your order!"
        )

        self.clear_cart()

    def update_cart_summary(self):
        total_items = sum(item["Quantity"]
                          for item in self.cart_items.values())
        total_price = sum(
            item["Price"] * item["Quantity"] for item in self.cart_items.values()
        )
        self.cart_label.configure(
            text=f"Cart: {total_items} items (RM{total_price:.2f})"
        )

    def refresh_checkout_items(self):
        for widget in self.checkout_items_frame.winfo_children():
            widget.destroy()

        if not self.cart_items:
            self.checkout_status_label.configure(
                text="Your cart is empty!", font=("Arial", 30, "bold")
            )
            self.total_label.configure(text="Total: RM0.00")
            self.pay_cart_btn.configure(state="disabled")
            return

        self.checkout_status_label.configure(
            text="Your Cart", font=("Arial", 30, "bold")
        )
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
                command=lambda iid=item_id: self.remove_item_from_cart(iid),
            )
            remove_btn.grid(row=0, column=1, sticky="e", padx=(5, 10), pady=10)

        total_price = sum(
            item["Price"] * item["Quantity"] for item in self.cart_items.values()
        )
        self.total_label.configure(text=f"Total: RM{total_price:.2f}")


if __name__ == "__main__":
    app = menu_module()
    app.mainloop()
