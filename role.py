import customtkinter as ctk
from tkinter import messagebox
import os
from datetime import datetime

from auth import auth_module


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

        # self.background_image = ctk.CTkImage(Image.open(
        # "other_images/background_launch_image.jpg"), size=(1920, 1080))
        # self.background_image_label = ctk.CTkLabel(
        # image=self.background_image, text="", master=self)
        # self.background_image_label.grid(
        # row=0, column=0, rowspan=5, columnspan=5, sticky="nsew")

        welcome_title = ctk.CTkLabel(
            self,
            text=f"Welcome, {self.username}.",
            font=("Arial", 60, "bold"),
            text_color="#FFB81C",

        )
        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 26),

        )
        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=300,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.customer.show_menu_page(self.username)
        )
        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=300,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.customer.show_reservation_page(self.username)
        )
        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",

            width=300,
            height=60,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.customer.show_menu_page(self.username)
        )
        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        if username != "Guest":
            my_wallet_button = ctk.CTkButton(
                self,
                text="My Wallet",
                width=220,
                height=45,
                fg_color="#AA381E",
                hover_color="#FFB81C",

                # command=
            )
            my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))

            logout_button = ctk.CTkButton(
                self,
                text="Log Out",
                width=300,
                fg_color="#AA381E",
                hover_color="#FFB81C",
                command=self.customer.show_auth_page
            )
            logout_button.grid(row=5, column=2, pady=5)
        else:
            back_button = ctk.CTkButton(
                self,
                text="Back",
                width=300,
                fg_color="#AA381E",
                hover_color="#FFB81C",
                command=self.customer.show_auth_page
            )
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

        )
        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),

        )
        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.employee.show_menu_page(self.username)
        )
        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.employee.show_reservation_page(self.username)
        )
        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.employee.show_menu_page(self.username)
        )
        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        my_wallet_button = ctk.CTkButton(
            self,
            text="My Wallet",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            # command=
        )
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
                self.username,
            ),
        )
        clockin_clockout_button.grid(row=2, column=5, padx=40, pady=(0, 40))

        logout_button = ctk.CTkButton(
            self,
            text="Log Out",
            width=300,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.employee.show_auth_page
        )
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

        )
        welcome_title.grid(row=0, column=1, columnspan=4, padx=40, pady=40)

        task_subtitle = ctk.CTkLabel(
            self,
            text="What would you like to do today?",
            font=("Arial", 18),

        )
        task_subtitle.grid(row=1, column=1, columnspan=4, padx=40, pady=40)

        dinein_button = ctk.CTkButton(
            self,
            text="Dine-in",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.manager.show_menu_page(self.username)
        )
        dinein_button.grid(row=2, column=1, padx=40, pady=(0, 40))

        reservation_button = ctk.CTkButton(
            self,
            text="Make a Reservation",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_reservation_page(self.username)
        )
        reservation_button.grid(row=2, column=2, padx=40, pady=(0, 40))

        takeaway_delivery_button = ctk.CTkButton(
            self,
            text="Take-away/Delivery",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            command=lambda: self.manager.show_menu_page(self.username)
        )
        takeaway_delivery_button.grid(row=2, column=3, padx=40, pady=(0, 40))

        my_wallet_button = ctk.CTkButton(
            self,
            text="My Wallet",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            # command=
        )
        my_wallet_button.grid(row=2, column=4, padx=40, pady=(0, 40))

        review_feedback_button = ctk.CTkButton(
            self,
            text="Review Customer Feedback",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.review_feedback_module(self.username)
        )
        review_feedback_button.grid(row=2, column=5, padx=40, pady=(0, 40))

        check_income_button = ctk.CTkButton(
            self,
            text="Check Income",
            width=220,
            height=45,
            fg_color="#AA381E",
            hover_color="#FFB81C",

            # command=
        )
        check_income_button.grid(row=2, column=6, padx=40, pady=(0, 40))

        logout_button = ctk.CTkButton(
            self,
            text="Log Out",
            width=300,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.manager.show_auth_page
        )
        logout_button.grid(row=5, column=2, pady=5)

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
            text_color="#FFB81C",
        )
        title.grid(row=0, column=0, columnspan=8,
                   padx=40, pady=(40, 10), sticky="w")

        subtitle = ctk.CTkLabel(
            self,
            text="Review all suggestions submitted by customers after payment.",
            font=("Arial", 18),
            text_color="#212529",
        )
        subtitle.grid(row=1, column=0, columnspan=8,
                      padx=40, pady=(0, 20), sticky="w")

        scroll_frame = ctk.CTkScrollableFrame(
            self,
            corner_radius=12,
            fg_color="#f5f5f5",
        )
        scroll_frame.grid(row=2, column=0, columnspan=8,
                          sticky="nsew", padx=40, pady=(0, 20))

        feedback_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data", "feedback.txt"
        )

        if os.path.exists(feedback_file):
            with open(feedback_file, "r") as file:
                lines = [line.strip()
                         for line in file.readlines() if line.strip()]

            if not lines:
                no_feedback = ctk.CTkLabel(
                    scroll_frame,
                    text="No customer feedback has been submitted yet.",
                    font=("Arial", 18),
                    anchor="w",
                )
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
                        anchor="w",
                    )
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
                            corner_radius=12,
                        )
                        entry_frame.pack(fill="x", padx=10, pady=8)

                        header = ctk.CTkLabel(
                            entry_frame,
                            text=f"{username_value} — {date_str} {time_str}",
                            font=("Arial", 16, "bold"),
                            anchor="w",
                        )
                        header.pack(fill="x", padx=12, pady=(12, 0))

                        body = ctk.CTkLabel(
                            entry_frame,
                            text=suggestion,
                            font=("Arial", 16),
                            anchor="w",
                            justify="left",
                            wraplength=1080,
                        )
                        body.pack(fill="x", padx=12, pady=(8, 12))
        else:
            no_feedback = ctk.CTkLabel(
                scroll_frame,
                text="No customer feedback file found.",
                font=("Arial", 18),
                anchor="w",
            )
            no_feedback.pack(fill="x", padx=10, pady=10)

        back_button = ctk.CTkButton(
            self,
            text="Back",
            width=220,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=lambda: self.manager.show_manager_page(self.username),
        )
        back_button.grid(row=3, column=0, columnspan=8, pady=(0, 30))


# Clock in and clock out module for employees


def clockin_clockout_module(self, username):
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
    self.grid_rowconfigure(4, weight=1)
    self.grid_rowconfigure(5, weight=0)
    self.grid_rowconfigure(6, weight=0)
    self.grid_rowconfigure(7, weight=1)

    title = ctk.CTkLabel(
        self,
        text="Attendance",
        font=("Arial", 32, "bold"),
        text_color="#FFB81C",
    )
    title.grid(row=0, column=0, columnspan=8,
               padx=40, pady=(40, 10), sticky="w")

    attendance_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "data", "attendance.txt"
    )
    os.makedirs(os.path.dirname(attendance_file), exist_ok=True)

    if not os.path.exists(attendance_file):
        with open(attendance_file, "w") as file:
            file.write("staff_username,date,clock_in,clock_out\n")

    def read_attendance():
        records = []
        with open(attendance_file, "r") as file:
            lines = [line.strip() for line in file if line.strip()]

        if not lines:
            return records

        if lines[0].lower().startswith("staff_username"):
            lines = lines[1:]

        for line in lines:
            parts = [part.strip() for part in line.split(",")]
            while len(parts) < 4:
                parts.append("")
            records.append(
                {
                    "username": parts[0],
                    "date": parts[1],
                    "clock_in": parts[2],
                    "clock_out": parts[3],
                }
            )

        return records

    def get_open_record():
        for record in reversed(read_attendance()):
            if record["username"] == username and record["clock_out"] == "":
                return record
        return None

    def get_latest_record():
        for record in reversed(read_attendance()):
            if record["username"] == username:
                return record
        return None

    def refresh_history():
        for widget in history_frame.winfo_children():
            widget.destroy()

        records = [r for r in read_attendance() if r["username"] == username]
        if not records:
            no_record_label = ctk.CTkLabel(
                history_frame,
                text="No attendance records yet.",
                font=("Arial", 18),
                anchor="w",
            )
            no_record_label.pack(fill="x", padx=10, pady=10)
            return

        for record in reversed(records[-10:]):
            line_text = (
                f"{record['date']}  |  In: {record['clock_in']}  |  Out: {record['clock_out'] or '---'}"
            )
            record_label = ctk.CTkLabel(
                history_frame,
                text=line_text,
                font=("Arial", 16),
                anchor="w",
            )
            record_label.pack(fill="x", padx=10, pady=6)

    def refresh_status():
        open_record = get_open_record()
        latest_record = get_latest_record()

        if open_record:
            status_text = (
                f"Status: CLOCKED IN\n"
                f"Date: {open_record['date']}\n"
                f"Clock in: {open_record['clock_in']}\n"
                "Clock out: not recorded yet"
            )
        elif latest_record:
            status_text = (
                f"Status: CLOCKED OUT\n"
                f"Date: {latest_record['date']}\n"
                f"Clock in: {latest_record['clock_in']}\n"
                f"Clock out: {latest_record['clock_out'] or '---'}"
            )
        else:
            status_text = "Status: No attendance records found for you."

        status_label.configure(text=status_text)
        refresh_history()

    def append_clock_in():
        open_record = get_open_record()
        if open_record:
            messagebox.showwarning(
                "Already clocked in",
                "You already have an active clock-in record. Please clock out first.",
            )
            return

        today = datetime.now().date().isoformat()
        current_time = datetime.now().strftime("%H:%M:%S")

        with open(attendance_file, "a") as file:
            file.write(f"{username},{today},{current_time},\n")

        messagebox.showinfo("Clock In", "Clock-in recorded successfully.")
        refresh_status()

    def append_clock_out():
        with open(attendance_file, "r") as file:
            lines = [line for line in file]

        if not lines:
            messagebox.showwarning(
                "Clock Out Error",
                "No attendance file found. Please clock in first.",
            )
            return

        header = []
        data_lines = lines
        if lines[0].lower().startswith("staff_username"):
            header = [lines[0]]
            data_lines = lines[1:]

        updated = False
        for index, line in enumerate(data_lines):
            parts = [part.strip() for part in line.strip().split(",")]
            while len(parts) < 4:
                parts.append("")

            if parts[0] == username and parts[3] == "":
                parts[3] = datetime.now().strftime("%H:%M:%S")
                data_lines[index] = ",".join(parts) + "\n"
                updated = True
                break

        if not updated:
            messagebox.showwarning(
                "Clock Out Error",
                "No open clock-in record found. Please clock in before clocking out.",
            )
            return

        with open(attendance_file, "w") as file:
            file.writelines(header + data_lines)

        messagebox.showinfo("Clock Out", "Clock-out recorded successfully.")
        refresh_status()

    status_label = ctk.CTkLabel(
        self,
        text="",
        font=("Arial", 18),
        anchor="w",
        justify="left",
    )
    status_label.grid(row=1, column=0, columnspan=8,
                      padx=40, pady=(0, 20), sticky="w")

    clock_in_button = ctk.CTkButton(
        self,
        text="Clock In",
        width=220,
        height=45,
        fg_color="#408e53",
        hover_color="#59b864",
        command=append_clock_in,
    )
    clock_in_button.grid(row=2, column=2, padx=10, pady=(0, 10))

    clock_out_button = ctk.CTkButton(
        self,
        text="Clock Out",
        width=220,
        height=45,
        fg_color="#AA381E",
        hover_color="#FFB81C",
        command=append_clock_out,
    )
    clock_out_button.grid(row=2, column=3, padx=10, pady=(0, 10))

    history_frame = ctk.CTkScrollableFrame(
        self,
        corner_radius=12,
        fg_color="#f5f5f5",
    )
    history_frame.grid(row=4, column=0, columnspan=8,
                       sticky="nsew", padx=40, pady=(0, 20))

    back_button = ctk.CTkButton(
        self,
        text="Back",
        width=220,
        fg_color="#AA381E",
        hover_color="#FFB81C",
        command=lambda: self.employee.show_employee_page(username),
    )
    back_button.grid(row=6, column=0, columnspan=8, pady=(0, 30))

    refresh_status()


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

    # self.background_image = ctk.CTkImage(Image.open(
    # "other_images/background_launch_image.jpg"), size=(1920, 1080))
    # self.background_image_label = ctk.CTkLabel(
    # image=self.background_image, text="", master=self)
    # self.background_image_label.grid(
    # row=0, column=0, rowspan=5, columnspan=5, sticky="nsew")

    # START CODE HERE
