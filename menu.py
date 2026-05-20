import customtkinter as ctk


class menu_module(ctk.CTkFrame):
    def __init__(self, master, username):
        super().__init__(master)

        self.master = master
        self.username = username

        # MENU DATA
        self.menu_data = {
            "Soup Base": [
                {"ID": "MB01", "Name": "MB01 Mala Spicy Soup Base", "Price": 19.99},
                {"ID": "MB02", "Name": "MB02 Tomato Soup Base", "Price": 19.99},
                {"ID": "MB03", "Name": "MB03 Tom Yum Soup Base", "Price": 19.99},
                {"ID": "MB04", "Name": "MB04 Mushroom Soup Base", "Price": 19.99},
                {"ID": "MB05", "Name": "MB05 Sichuan Picked Soup Base", "Price": 19.99},
                {"ID": "MB06", "Name": "MB06 Bak Kut Teh Soup Base", "Price": 19.99},
                {"ID": "MB07", "Name": "MB07 Milk Tea Base", "Price": 19.99},
                {"ID": "MB08", "Name": "MB08 Water Soup Base", "Price": 0.99}],

            "Pork Meat": [
                {"ID": "MP01", "Name": "MP01 Pork Belly", "Price": 19.99},
                {"ID": "MP02", "Name": "MP02 Pork Belly Rolls", "Price": 24.99},
                {"ID": "MP03", "Name": "MP03 Pork Collar", "Price": 24.99},
                {"ID": "MP04", "Name": "MP04 Pork Collar", "Price": 21.99},
                {"ID": "MP05", "Name": "MP05 Pork Kidney Slices", "Price": 34.99},
                {"ID": "MP06", "Name": "MP06 Pork Sausages", "Price": 29.99}],

            "Beef Meat": [
                {"ID": "MB01", "Name": "MB01 Beef Sirloin", "Price": 29.99},
                {"ID": "MB02", "Name": "MB02 Beef Tenderloin", "Price": 31.99},
                {"ID": "MB03", "Name": "MB03 Sliced Beef Tongue", "Price": 34.99},
                {"ID": "MB04", "Name": "MB04 Sliced Beef Belly", "Price": 24.99},
                {"ID": "MB05", "Name": "MB05 Australian Waygu Roll", "Price": 49.99},
                {"ID": "MB06", "Name": "MB06 A5 Waygu Miyazaki", "Price": 79.99}],
            "Seafood": [
                {"ID": "SF01", "Name": "SF01 Prawns", "Price": 14.99},
                {"ID": "SF02", "Name": "SF02 Crab", "Price": 35.99},
                {"ID": "SF03", "Name": "SF03 Lobster", "Price": 19.25},
                {"ID": "SF04", "Name": "SF04 Oysters", "Price": 17.49},
                {"ID": "SF05", "Name": "SF05 Fish Fillet", "Price": 13.99},
                {"ID": "SF06", "Name": "SF06 Squid", "Price": 17.99},
                {"ID": "SF07", "Name": "SF07 Scallops", "Price": 18.99},
                {"ID": "SF08", "Name": "SF08 Mussels", "Price": 18.99},
                {"ID": "SF09", "Name": "SF09 Clams", "Price": 16.99},
                {"ID": "SF10", "Name": "SF10 Fish Balls", "Price": 8.99}],

            "Vegetables": [
                {"ID": "V01", "Name": "V01 Fried Tofu Skin", "Price": 8.50},
                {"ID": "V02", "Name": "V02 Tofu Slices", "Price": 7.99},
                {"ID": "V03", "Name": "V03 Beansprouts", "Price": 3.50},
                {"ID": "V04", "Name": "V04 Salad", "Price": 8.99},
                {"ID": "V05", "Name": "V05 Corn", "Price": 4.99},
                {"ID": "V06", "Name": "V06 Enoki Mushrooms", "Price": 5.99},
                {"ID": "V07", "Name": "V07 Spinach", "Price": 4.50},
                {"ID": "V08", "Name": "V08 Cabbage", "Price": 4.50},
                {"ID": "V09", "Name": "V09 Lotus Root", "Price": 5.99},
                {"ID": "V10", "Name": "V10 Winter Melon", "Price": 7.99}],

            "Side Dishes": [
                {"ID": "SD01", "Name": "SD01 Spring rolls", "Price": 4.50},
                {"ID": "SD02", "Name": "SD02 Fried Rice", "Price": 6.99},
                {"ID": "SD03", "Name": "SD03 Fried Noodles", "Price": 7.50},
                {"ID": "SD04", "Name": "SD04 Chinese Bao", "Price": 2.99},
                {"ID": "SD05", "Name": "SD05 Dumplings", "Price": 5.99},
                {"ID": "SD06", "Name": "SD06 Rice Cakes", "Price": 4.99},
                {"ID": "SD07", "Name": "SD07 Rice", "Price": 1.99}],


            "Drinks": [
                {"ID": "D01", "Name": "Sparkling Water", "Price": 1.99},
                {"ID": "D02", "Name": "ANY Canned Drinks", "Price": 3.50},
                {"ID": "D03", "Name": "Iced Lemon Tea", "Price": 4.99},
                {"ID": "D04", "Name": "Green Tea", "Price": 3.99},
                {"ID": "D05", "Name": "Oolong Tea", "Price": 3.99},
                {"ID": "D06", "Name": "Premium Chinese Tea", "Price": 3.99},
                {"ID": "D07", "Name": "Chrysanthemum Tea", "Price": 3.99},
                {"ID": "D08", "Name": "Barley Tea", "Price": 3.99}]}

        # Tracking to know current categories
        self.category_frames = {}
        self.category_buttons = {}
        self.active_category = None

        # Memory for Cart Items
        self.cart_items = []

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

    def setup_sidebar_menu_navigation(self):
        # Sidebar Menu Configurations
        sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        sidebar.grid_propagate(False)

        title = ctk.CTkLabel(sidebar, text="Menu", font=("Arial", 36, "bold"))
        title.pack(pady=25, padx=15, anchor="w")

        for category in self.menu_data.keys():
            btn = ctk.CTkButton(
                sidebar,
                text=f"  {category}",
                height=45,
                corner_radius=8,
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray75", "gray25"),
                anchor="w",
                font=("Arial", 16),
                command=lambda cat=category: self.show_category(cat))
            btn.pack(fill="x", pady=5, padx=10)
            self.category_buttons[category] = btn

    def create_food_frame(self, parent, item, row, col):
        # To Label Name and Price of Items
        card = ctk.CTkFrame(parent, corner_radius=12, height=140)
        card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        card.grid_propagate(False)

        name_label = ctk.CTkLabel(card, text=item["Name"], font=(
            "Arial", 16, "bold"), anchor="w")
        name_label.pack(fill="x", padx=15, pady=(15, 2))

        price_label = ctk.CTkLabel(card, text=f"RM{item['Price']:.2f}", font=(
            "Arial", 13), text_color="#2ecc71", anchor="w")
        price_label.pack(fill="x", padx=15, pady=(0, 10))

        # Action Button
        add_btn = ctk.CTkButton(
            card,
            text="+ Add to Order",
            height=28,
            corner_radius=6,
            command=lambda: self.add_to_cart(item["Name"], item["Price"]))

        add_btn.pack(side="bottom", fill="x", padx=15, pady=15)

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
                self.create_food_frame(scroll_frame, item, row, col)

            self.category_frames[category] = scroll_frame

        self.show_category(list(self.menu_data.keys())[0])

    def show_category(self, category_name):
        # Hides Previous Category and shows a new one
        if self.active_category:
            self.category_frames[self.active_category].grid_forget()
            self.category_buttons[self.active_category].configure(
                fg_color="transparent", text_color=("gray10", "gray90"))

        # Let users know current cateogry / Configuration for active button
        self.category_frames[category_name].grid(
            row=0, column=0, sticky="nsew", padx=15, pady=(15, 80))
        self.category_buttons[category_name].configure(
            fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"],
            text_color="white")

        self.active_category = category_name

    def setup_checkout_bottom_bar(self):
        # Checkout Bar at bottom screen
        self.bottom_bar = ctk.CTkFrame(
            self.menu_page, height=60, fg_color="#2ecc71", corner_radius=10)
        self.bottom_bar.place(relx=0.05, rely=0.88,
                              relwidth=0.9, relheight=0.09)

        self.cart_label = ctk.CTkLabel(
            self.bottom_bar,
            text="Cart: 0 items (RM0.00)",
            text_color="white",
            font=("Arial", 14, "bold"))

        self.cart_label.pack(side="left", padx=20)

        view_cart_btn = ctk.CTkButton(
            self.bottom_bar,
            text="View Cart 🛒",
            fg_color="#27ae60",
            hover_color="#219653",
            command=self.show_checkout_page)

        view_cart_btn.pack(side="right", padx=20, pady=10)

    def setup_checkout_page(self):
        # Checkout Page Configurations / after clicking checkout
        self.checkout_page = ctk.CTkScrollableFrame(self, corner_radius=0)

        title = ctk.CTkLabel(self.checkout_page,
                             text="Checkout", font=("Arial", 22, "bold"))
        title.pack(pady=30)

        self.receipt_label = ctk.CTkLabel(
            self.checkout_page, text="Your cart is empty!", font=("Arial", 35))
        self.receipt_label.pack(pady=20)

        back_btn = ctk.CTkButton(
            self.checkout_page,
            text="← Back to Menu",
            fg_color="gray",
            hover_color="darkgray",
            command=self.show_menu_page)

        back_btn.pack(pady=20)

        remove_btn = ctk.CTkButton(
            self.checkout_page,
            text="Remove item from cart",
            fg_color="gray",
            hover_color="darkgray",
            command=self.remove_from_cart)

        remove_btn.pack(pady=25)

    def show_menu_page(self):
        # Back to menu from checkout page
        self.checkout_page.grid_forget()
        self.menu_page.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)

    def show_checkout_page(self):
        # The Checkout Page
        self.menu_page.grid_forget()
        if self.cart_items:
            # Item Checkout Display Format.  (/n = new line) (.2f = 2 decimal)
            item_list = "\n".join(
                [f"• {item['Name']} - RM{item['Price']:.2f}" for item in self.cart_items])
            self.receipt_label.configure(text=item_list)
        else:
            self.receipt_label.configure(
                text="Your cart is empty! Buy Something!!")

        self.checkout_page.grid(
            row=0, column=0, columnspan=2, sticky="nsew", padx=20, pady=20)

    def add_to_cart(self, name, price):
        # Add Items into Checkout
        new_item = {"Name": name, "Price": price}
        self.cart_items.append(new_item)

        total_items = len(self.cart_items)
        total_price = sum(item["Price"] for item in self.cart_items)

        self.cart_label.configure(
            text=f"Cart: {total_items} items (RM{total_price:.2f})")

    def remove_from_cart(self):
        # self.cart_items.remove(item_dict)
        for row_widget in self.winfo_children():
            row_widget.destroy()

        total_items = len(self.cart_items)
        total_price = sum(item["Price"] for item in self.cart_items)

        self.cart_label.configure(
            text=f"Cart: {total_items} items (RM{total_price:.2f})")
