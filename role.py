import customtkinter as ctk
from tkinter import messagebox, simpledialog
import os
import re
from datetime import datetime, date, timedelta

from auth import auth_module
from others import clockin_clockout_module, read_payment_records, parse_payment_date, parse_payment_amount


def request_dine_in_details(parent):
    table_number = simpledialog.askinteger(
        title="Dine-In Details",
        prompt="Enter your table number:",
        parent=parent,
        minvalue=1,
        maxvalue=100)

    if table_number is None:
        return None

    pax = simpledialog.askinteger(
        title="Dine-In Details",
        prompt="Enter number of guests (pax):",
        parent=parent,
        minvalue=1,
        maxvalue=20)

    if pax is None:
        return None

    return {
        "order_type": "Dine-in",
        "table_number": table_number,
        "pax": pax}


def request_time(parent, title, prompt):
    time_str = simpledialog.askstring(
        title=title,
        prompt=prompt,
        parent=parent)

    if not time_str:
        messagebox.showwarning(
            title="Time Required",
            message="Please enter a valid time in HH:MM format.",
            parent=parent)

        return None

    time_str = time_str.strip()
    if not re.match(r"^([01]\d|2[0-3]):[0-5]\d$", time_str):
        messagebox.showwarning(
            title="Invalid Time",
            message="Please enter time in HH:MM format, e.g. 14:30.",
            parent=parent)

        return None

    return time_str


def request_takeaway_delivery_details(parent):
    delivery = messagebox.askyesno(
        title="Takeaway or Delivery",
        message="Is this a delivery order? Click Yes for Delivery, No for Takeaway.",
        parent=parent)

    if delivery:
        address = simpledialog.askstring(
            title="Delivery Address",
            prompt="Enter your delivery address:",
            parent=parent)

        if not address:
            messagebox.showwarning(
                title="Address Required",
                message="Delivery address is required for delivery orders.",
                parent=parent)

            return None

        delivery_time = request_time(
            parent,
            title="Delivery Time",
            prompt="Enter your preferred delivery time (HH:MM):")

        if delivery_time is None:
            return None

        return {
            "order_type": "Delivery",
            "address": address.strip(),
            "delivery_time": delivery_time}

    pickup_time = request_time(
        parent,
        title="Pickup Time",
        prompt="Enter your preferred pickup time (HH:MM):")

    if pickup_time is None:
        return None

    return {
        "order_type": "Takeaway",
        "pickup_time": pickup_time}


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

    def prompt_dine_in_then_menu(self):
        order_info = request_dine_in_details(self)
        if order_info:
            self.customer.show_menu_page(
                self.username, role="customer", order_info=order_info)

    def prompt_takeaway_delivery_then_menu(self):
        order_info = request_takeaway_delivery_details(self)
        if order_info:
            self.customer.show_menu_page(
                self.username, role="customer", order_info=order_info)

    def customer_module(self, username):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=0)
        self.grid_columnconfigure(5, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=1)

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C")

        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 26))

        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.prompt_dine_in_then_menu)

        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.customer.show_reservation_page(self.username))

        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",

            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.prompt_takeaway_delivery_then_menu)

        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        if username != "Guest":
            my_wallet_button = ctk.CTkButton(
                self,
                text="My Wallet",
                width=275,
                height=60,
                fg_color="#AA381E",
                hover_color="#FFB81C",
                command=lambda: self.customer.show_wallet_page(
                    self.username, role="customer"))

            my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))

            logout_button = ctk.CTkButton(
                self,
                text="Log Out",
                width=275,
                height=30,
                fg_color="#AA381E",
                hover_color="#FFB81C",
                command=self.customer.show_auth_page)

            logout_button.grid(row=5, column=2, columnspan=2, pady=5)
        else:
            back_button = ctk.CTkButton(
                self,
                text="Back",
                width=275,
                height=30,
                fg_color="#AA381E",
                hover_color="#FFB81C",
                command=self.customer.show_auth_page)

            back_button.grid(row=5, column=2, pady=5)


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

    def prompt_dine_in_then_menu(self):
        order_info = request_dine_in_details(self)
        if order_info:
            self.employee.show_menu_page(
                self.username, role="employee", order_info=order_info)

    def prompt_takeaway_delivery_then_menu(self):
        order_info = request_takeaway_delivery_details(self)
        if order_info:
            self.employee.show_menu_page(
                self.username, role="employee", order_info=order_info)

    # Launch page for manager module
    def employee_module(self, username):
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
        self.grid_rowconfigure(6, weight=1)

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C")

        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18))

        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.prompt_dine_in_then_menu)

        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.employee.show_reservation_page(self.username))

        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.prompt_takeaway_delivery_then_menu)

        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        my_wallet_button = ctk.CTkButton(
            self,
            text="My Wallet",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.employee.show_wallet_page(
                self.username, role="employee"))

        my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))

        clockin_clockout_button = ctk.CTkButton(
            self,
            text="Clock-in/Clock-out",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: clockin_clockout_module(
                self,
                self.username))

        clockin_clockout_button.grid(row=2, column=5, padx=40, pady=(0, 40))

        logout_button = ctk.CTkButton(
            self,
            text="Log Out",
            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.employee.show_auth_page)

        logout_button.grid(row=5, column=2, pady=5)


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

    def prompt_dine_in_then_menu(self):
        order_info = request_dine_in_details(self)
        if order_info:
            self.manager.show_menu_page(
                self.username, role="manager", order_info=order_info)

    def prompt_takeaway_delivery_then_menu(self):
        order_info = request_takeaway_delivery_details(self)
        if order_info:
            self.manager.show_menu_page(
                self.username, role="manager", order_info=order_info)

    # Launch page for manager module
    def manager_module(self, username):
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
        self.grid_rowconfigure(6, weight=1)

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C",
            anchor="center",
            justify="center"
        )

        welcome_title.grid(row=1, column=2, columnspan=4,
                           padx=40, pady=(40, 10), sticky="ew")

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),
            anchor="center",
            justify="center"
        )

        task_subtitle.grid(row=2, column=2, columnspan=4,
                           padx=40, pady=(10, 40), sticky="ew")

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=self.prompt_dine_in_then_menu)

        dinein_button.grid(row=3, column=1, padx=15, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_reservation_page(self.username))

        reservation_button.grid(row=3, column=2, padx=15, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=self.prompt_takeaway_delivery_then_menu)

        takeaway_delivery_button.grid(row=3, column=3, padx=15, pady=(0, 40))

        my_wallet_button = ctk.CTkButton(
            self,
            text="My Wallet",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_wallet_page(
                self.username, role="manager"))

        my_wallet_button.grid(row=3, column=4, padx=15, pady=(0, 40))

        review_feedback_button = ctk.CTkButton(
            self,
            text="Review Customer Feedback",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.review_feedback_module(self.username))

        review_feedback_button.grid(row=3, column=5, padx=15, pady=(0, 40))

        check_income_button = ctk.CTkButton(
            self,
            text="Check Income",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.check_income_module(self.username))

        check_income_button.grid(row=3, column=6, padx=15, pady=(0, 40))

        logout_button = ctk.CTkButton(
            self,
            text="Log Out",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.manager.show_auth_page)

        logout_button.grid(row=5, column=3, columnspan=2, pady=5)

    def review_feedback_module(self, username):
        self.clear_frame()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=0)
        self.grid_columnconfigure(5, weight=0)
        self.grid_columnconfigure(6, weight=0)
        self.grid_columnconfigure(7, weight=1)

        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=0)

        title = ctk.CTkLabel(
            self,
            text="Customer Feedback",
            font=("Arial", 32, "bold"),
            text_color="#FFB81C")

        title.grid(row=0, column=0, columnspan=8,
                   padx=40, pady=(40, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self,
            text="Review all suggestions submitted by customers after payment.",
            font=("Arial", 18),
            text_color="#FFFFFF")

        subtitle.grid(row=1, column=0, columnspan=8,
                      padx=40, pady=(0, 20), sticky="w")

        scroll_frame = ctk.CTkScrollableFrame(
            self,
            corner_radius=12,
            fg_color="transparent")

        scroll_frame.grid(row=2, column=0, columnspan=8,
                          sticky="nsew", padx=40, pady=(0, 20))

        feedback_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data", "feedback.txt")

        if os.path.exists(feedback_file):
            with open(feedback_file, "r") as file:
                lines = [line.strip()
                         for line in file.readlines() if line.strip()]

            if not lines:
                no_feedback = ctk.CTkLabel(
                    scroll_frame,
                    text="No customer feedback has been submitted yet.",
                    font=("Arial", 18),
                    text_color="#FFB81C",
                    anchor="w")

                no_feedback.pack(fill="x", padx=10, pady=10)
            else:
                if lines[0].lower().startswith("username,date,time,suggestion"):
                    data_lines = lines[1:]
                else:
                    data_lines = lines

                if not data_lines:
                    no_feedback = ctk.CTkLabel(
                        scroll_frame,
                        text="No customer feedback has been submitted yet.",
                        font=("Arial", 18),
                        anchor="w")

                    no_feedback.pack(fill="x", padx=10, pady=10)
                else:
                    for line in data_lines:
                        parts = line.split(",", 3)
                        if len(parts) < 4:
                            continue

                        username_value, date_str, time_str, suggestion = parts
                        entry_frame = ctk.CTkFrame(
                            scroll_frame,
                            fg_color="white",
                            corner_radius=12)

                        entry_frame.pack(fill="x", padx=10, pady=8)

                        header = ctk.CTkLabel(
                            entry_frame,
                            text=f"{username_value} — {date_str} {time_str}",
                            font=("Arial", 16, "bold"),
                            anchor="w")

                        header.pack(fill="x", padx=12, pady=(12, 0))

                        body = ctk.CTkLabel(
                            entry_frame,
                            text=suggestion,
                            font=("Arial", 16),
                            anchor="w",
                            justify="left",
                            wraplength=1080)

                        body.pack(fill="x", padx=12, pady=(8, 12))
        else:
            no_feedback = ctk.CTkLabel(
                scroll_frame,
                text="No customer feedback file found.",
                font=("Arial", 18),
                text_color="#FFB81C",
                anchor="w")

            no_feedback.pack(fill="x", padx=10, pady=10)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_manager_page(self.username))

        back_button.grid(row=3, column=0, columnspan=8, pady=(0, 30))

    def check_income_module(self, username):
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

        title = ctk.CTkLabel(
            self,
            text="Income Summary",
            font=("Arial", 32, "bold"),
            text_color="#FFB81C",
        )
        title.grid(row=0, column=0, columnspan=8,
                   padx=40, pady=(40, 10), sticky="w")

        records = []
        for record in read_payment_records():
            record_date = parse_payment_date(record)
            if record_date is not None:
                records.append((record_date, parse_payment_amount(record)))

        today = date.today()
        yesterday = today - timedelta(days=1)
        first_day_of_this_month = today.replace(day=1)
        last_day_of_previous_month = first_day_of_this_month - \
            timedelta(days=1)
        previous_month = last_day_of_previous_month.month
        previous_month_year = last_day_of_previous_month.year
        previous_year = today.year - 1

        previous_day_total = sum(amount for record_date,
                                 amount in records if record_date == yesterday)
        previous_month_total = sum(amount for record_date, amount in records if record_date.year ==
                                   previous_month_year and record_date.month == previous_month)
        previous_year_total = sum(
            amount for record_date, amount in records if record_date.year == previous_year)

        totals_text = (
            f"Previous day ({yesterday.strftime('%Y-%m-%d')}): RM{previous_day_total:.2f}\n"
            f"Previous month ({last_day_of_previous_month.strftime('%B %Y')}): RM{previous_month_total:.2f}\n"
            f"Previous year ({previous_year}): RM{previous_year_total:.2f}"
        )

        totals_label = ctk.CTkLabel(
            self,
            text=totals_text,
            font=("Arial", 22),
            text_color="#FFB81C",
            justify="left",
            anchor="w",
        )
        totals_label.grid(row=2, column=0, columnspan=8,
                          padx=40, pady=(20, 10), sticky="w")

        note_label = ctk.CTkLabel(
            self,
            text="This summary is generated from recorded payment transactions.",
            font=("Arial", 16),
            text_color="#FFB81C",
            justify="left",
            anchor="w",
        )
        note_label.grid(row=3, column=0, columnspan=8,
                        padx=40, pady=(0, 20), sticky="w")

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_manager_page(username),
        )
        back_button.grid(row=6, column=0, columnspan=8, pady=(0, 30))
