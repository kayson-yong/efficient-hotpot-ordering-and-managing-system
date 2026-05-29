import customtkinter as ctk
from tkinter import messagebox, simpledialog
import os
import re
from datetime import datetime, date, timedelta

from auth import auth_module
from others import clockin_clockout_module, read_payment_records, parse_payment_date, parse_payment_amount


# For dine in (table number and pax)
def dinein_details(parent):
    table_number = simpledialog.askinteger(
        title="Dine-In Details",
        prompt="Enter your table number:",
        parent=parent,
        minvalue=1,
        maxvalue=20)

    pax = simpledialog.askinteger(
        title="Dine-In Details",
        prompt="Enter number of guests (pax):",
        parent=parent,
        minvalue=1,
        maxvalue=12)

    return {
        "order_type": "Dine-in",
        "table_number": table_number,
        "pax": pax}


# For takeaway and delivery (time)
def takeaway_delivery_time(parent, title, prompt):
    takeaway_delivery_time = simpledialog.askstring(
        title=title,
        prompt=prompt,
        parent=parent)

    if not takeaway_delivery_time:
        messagebox.showwarning(
            title="Time Required",
            message="Please enter a valid time in HH:MM format.",
            parent=parent)

        return None

    takeaway_delivery_time = takeaway_delivery_time.strip()
    if not re.match(r"^([01]\d|2[0-3]):[0-5]\d$", takeaway_delivery_time):
        messagebox.showwarning(
            title="Invalid Time",
            message="Please enter time in HH:MM format.",
            parent=parent)

        return None

    return takeaway_delivery_time


# Ask for address if delivery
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

        delivery_time = takeaway_delivery_time(
            parent,
            title="Delivery Time",
            prompt="Enter your preferred delivery time (HH:MM):")

        if delivery_time is None:
            return None

        return {
            "order_type": "Delivery",
            "address": address.strip(),
            "delivery_time": delivery_time}

    pickup_time = takeaway_delivery_time(
        parent,
        title="Pickup Time",
        prompt="Enter your preferred pickup time (HH:MM):")

    if pickup_time is None:
        return None

    return {
        "order_type": "Takeaway",
        "pickup_time": pickup_time}


class customer_module(ctk.CTkFrame):
    def __init__(self, customer, username):
        super().__init__(customer)

        self.customer = customer
        self.username = username

        self.customer_module(username)

    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def dinein_prompt(self):
        order_info = dinein_details(self)
        if order_info:
            self.customer.show_menu_page(
                self.username, role="customer", order_info=order_info)

    def takeaway_delivery_prompt(self):
        order_info = request_takeaway_delivery_details(self)
        if order_info:
            self.customer.show_menu_page(
                self.username, role="customer", order_info=order_info)

    def customer_module(self, username):
        self.clear_frame()

        # Set grid for buttons and texts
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

        customer_welcome = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C")
        customer_welcome.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        customer_task = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 26))
        customer_task.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        customer_dinein = ctk.CTkButton(
            self,
            text="Dine-in",
            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.dinein_prompt)
        customer_dinein.grid(row=2, column=1, padx=40, pady=(0, 40))

        customer_reservation = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.customer.show_reservation_page(self.username))
        customer_reservation.grid(row=2, column=2, padx=40, pady=(0, 40))

        customer_takeaway_delivery = ctk.CTkButton(
            self,
            text="Take-away/Delivery",

            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.takeaway_delivery_prompt)
        customer_takeaway_delivery.grid(row=2, column=3, padx=40, pady=(0, 40))

        # Show wallet if not guest
        if username != "Guest":
            customer_wallet = ctk.CTkButton(
                self,
                text="My Wallet",
                width=275,
                height=60,
                fg_color="#AA381E",
                hover_color="#FFB81C",
                command=lambda: self.customer.show_wallet_page(
                    self.username, role="customer"))
            customer_wallet.grid(row=2, column=4, padx=40, pady=(0, 40))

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

    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def dinein_prompt(self):
        order_info = request_dine_in_details(self)
        if order_info:
            self.employee.show_menu_page(
                self.username, role="employee", order_info=order_info)

    def takeaway_delivery_prompt(self):
        order_info = request_takeaway_delivery_details(self)
        if order_info:
            self.employee.show_menu_page(
                self.username, role="employee", order_info=order_info)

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

        employee_welcome = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C")
        employee_welcome.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        employee_task = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18))
        employee_task.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        employee_dinein = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.dinein_prompt)
        employee_dinein.grid(row=2, column=1, padx=40, pady=(0, 40))

        employee_reservation = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.employee.show_reservation_page(self.username))
        employee_reservation.grid(row=2, column=2, padx=40, pady=(0, 40))

        employee_takeaway_delivery = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.takeaway_delivery_prompt)
        employee_takeaway_delivery.grid(row=2, column=3, padx=40, pady=(0, 40))

        employee_wallet = ctk.CTkButton(
            self,
            text="My Wallet",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.employee.show_wallet_page(
                self.username, role="employee"))
        employee_wallet.grid(row=2, column=4, padx=40, pady=(0, 40))

        clockin_clockout = ctk.CTkButton(
            self,
            text="Clock-in/Clock-out",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: clockin_clockout_module(
                self,
                self.username))
        clockin_clockout.grid(row=2, column=5, padx=40, pady=(0, 40))

        employee_logout = ctk.CTkButton(
            self,
            text="Log Out",
            width=275,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.employee.show_auth_page)
        employee_logout.grid(row=5, column=2, pady=5)


# Manager module
class manager_module(ctk.CTkFrame):
    def __init__(self, manager, username):
        super().__init__(manager)

        self.manager = manager
        self.username = username

        self.manager_module(username)

    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def dinein_prompt(self):
        order_info = request_dine_in_details(self)
        if order_info:
            self.manager.show_menu_page(
                self.username, role="manager", order_info=order_info)

    def takeaway_delivery_prompt(self):
        order_info = request_takeaway_delivery_details(self)
        if order_info:
            self.manager.show_menu_page(
                self.username, role="manager", order_info=order_info)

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

        manager_welcome = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C",
            anchor="center",
            justify="center")
        manager_welcome.grid(row=1, column=2, columnspan=4,
                             padx=40, pady=(40, 10), sticky="ew")

        manager_task = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),
            anchor="center",
            justify="center")
        manager_task.grid(row=2, column=2, columnspan=4,
                          padx=40, pady=(10, 40), sticky="ew")

        manager_dinein = ctk.CTkButton(
            self,
            text="Dine-in",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.dinein_prompt)
        manager_dinein.grid(row=3, column=1, padx=15, pady=(0, 40))

        manager_reservation = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_reservation_page(self.username))
        manager_reservation.grid(row=3, column=2, padx=15, pady=(0, 40))

        manager_takeaway_delivery = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.takeaway_delivery_prompt)
        manager_takeaway_delivery.grid(row=3, column=3, padx=15, pady=(0, 40))

        manager_wallet = ctk.CTkButton(
            self,
            text="My Wallet",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_wallet_page(
                self.username, role="manager"))
        manager_wallet.grid(row=3, column=4, padx=15, pady=(0, 40))

        review_feedback = ctk.CTkButton(
            self,
            text="Review Customer Feedback",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.review_feedback_module(self.username))
        review_feedback.grid(row=3, column=5, padx=15, pady=(0, 40))

        check_income = ctk.CTkButton(
            self,
            text="Check Income",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.check_income_module(self.username))
        check_income.grid(row=3, column=6, padx=15, pady=(0, 40))

        manager_logout = ctk.CTkButton(
            self,
            text="Log Out",
            width=175,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.manager.show_auth_page)
        manager_logout.grid(row=5, column=3, columnspan=2, pady=5)

    # Review feedback for manager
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

        customer_feedback_title = ctk.CTkLabel(
            self,
            text="Customer Feedback",
            font=("Arial", 32, "bold"),
            text_color="#FFB81C")
        customer_feedback_title.grid(row=0, column=0, columnspan=8,
                                     padx=40, pady=(40, 10), sticky="w")

        customer_feedback_subtitle = ctk.CTkLabel(
            self,
            text="Review all suggestions submitted by customers after payment.",
            font=("Arial", 18),
            text_color="#FFFFFF")
        customer_feedback_subtitle.grid(row=1, column=0, columnspan=8,
                                        padx=40, pady=(0, 20), sticky="w")

        customer_feedback_scroll_frame = ctk.CTkScrollableFrame(
            self,
            corner_radius=12,
            fg_color="transparent")
        customer_feedback_scroll_frame.grid(row=2, column=0, columnspan=8,
                                            sticky="nsew", padx=40, pady=(0, 20))

        feedback_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data", "feedback.txt")

        if os.path.exists(feedback_file):
            with open(feedback_file, "r") as file:
                lines = [line.strip()
                         for line in file.readlines() if line.strip()]

            if not lines:
                no_feedback = ctk.CTkLabel(
                    customer_feedback_scroll_frame,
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
                        customer_feedback_scroll_frame,
                        text="No customer feedback has been submitted yet.",
                        font=("Arial", 18),
                        text_color="#FFB81C",
                        anchor="w")

                    no_feedback.pack(fill="x", padx=10, pady=10)
                else:
                    for line in data_lines:
                        parts = line.split(",", 3)
                        if len(parts) < 4:
                            continue

                        username_value, date_str, time_str, suggestion = parts
                        entry_frame = ctk.CTkFrame(
                            customer_feedback_scroll_frame,
                            fg_color="white",
                            corner_radius=12)
                        entry_frame.pack(fill="x", padx=10, pady=8)

                        customer_detail = ctk.CTkLabel(
                            entry_frame,
                            text=f"{username_value} — {date_str} {time_str}",
                            font=("Arial", 16, "bold"),
                            anchor="w")
                        customer_detail.pack(fill="x", padx=12, pady=(12, 0))

                        customer_suggestion = ctk.CTkLabel(
                            entry_frame,
                            text=suggestion,
                            font=("Arial", 16),
                            anchor="w",
                            justify="left",
                            wraplength=1080)
                        customer_suggestion.pack(
                            fill="x", padx=12, pady=(8, 12))
        else:
            no_feedback = ctk.CTkLabel(
                customer_feedback_scroll_frame,
                text="No customer feedback file found.",
                font=("Arial", 18),
                text_color="#FFB81C",
                anchor="w")

            no_feedback.pack(fill="x", padx=10, pady=10)

        review_feedback_back = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_manager_page(self.username))
        review_feedback_back.grid(row=3, column=0, columnspan=8, pady=(0, 30))

    # Check income for manager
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

        check_income_title = ctk.CTkLabel(
            self,
            text="Income Summary",
            font=("Arial", 32, "bold"),
            text_color="#FFB81C")
        check_income_title.grid(row=0, column=0, columnspan=8,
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
            f"Previous year ({previous_year}): RM{previous_year_total:.2f}")

        check_income_totals = ctk.CTkLabel(
            self,
            text=totals_text,
            font=("Arial", 22),
            text_color="#FFB81C",
            justify="left",
            anchor="w")
        check_income_totals.grid(row=2, column=0, columnspan=8,
                                 padx=40, pady=(20, 10), sticky="w")

        note_label = ctk.CTkLabel(
            self,
            text="This summary is generated from recorded payment transactions.",
            font=("Arial", 16),
            text_color="#FFB81C",
            justify="left",
            anchor="w")
        note_label.grid(row=3, column=0, columnspan=8,
                        padx=40, pady=(0, 20), sticky="w")

        check_income_back = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_manager_page(username))
        check_income_back.grid(row=6, column=0, columnspan=8, pady=(0, 30))
