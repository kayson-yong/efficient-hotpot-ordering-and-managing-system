import csv
import os
import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import DateEntry
from datetime import datetime, date, timedelta


class reservation_module(ctk.CTkFrame):
    def __init__(self, reservation, username):
        super().__init__(reservation)

        self.reservation = reservation
        self.username = username

        self.reservation_module(username)

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

    def get_user_role(self, username):
        users_file = os.path.join(
            os.path.dirname(__file__), "data", "users.txt")
        try:
            with open(users_file, "r") as file:
                for line in file:
                    line = line.strip()
                    if not line or line.startswith("username,"):
                        continue
                    parts = [part.strip() for part in line.split(",")]
                    if len(parts) >= 3 and parts[0] == username:
                        return parts[2]
        except FileNotFoundError:
            pass
        return "customer"

    def return_to_main_menu(self):
        role = self.get_user_role(self.username)
        if role == "employee":
            self.reservation.show_employee_page(self.username)
        elif role == "manager":
            self.reservation.show_manager_page(self.username)
        else:
            self.reservation.show_customer_page(self.username)

    def reservation_module(self, username):
        self.clear_frame()

        self.grid_columnconfigure((0, 1), weight=1, pad=10)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(9, weight=1)

        self.title_label = ctk.CTkLabel(
            self,
            text="Reservation Form",
            font=("Arial", 40, "bold"),
            text_color="#FFB81C")
        
        self.title_label.grid(
            row=0, column=0, columnspan=2, pady=(24, 12), padx=20)

        self.status_label = ctk.CTkLabel(
            self,
            text="Reserve your table and we will confirm your booking soon.",
            font=("Arial", 18),
            text_color="#FFB81C")
        
        self.status_label.grid(row=1, column=0, columnspan=2, pady=(0, 12))

        def create_entry_pair(text, placeholder, width=320):
            label = ctk.CTkLabel(self, text=text, anchor="w",
                                 font=("Arial", 18, "bold"))
            entry = ctk.CTkEntry(
                self,
                placeholder_text=placeholder,
                width=width,
                height=36,
                corner_radius=8,
                border_color="#AA381E",
                fg_color="#2b2b2b",
                text_color="white")
            
            return label, entry

        self.first_name_label, self.first_name_entry = create_entry_pair(
            "First Name", "e.g., Alex")
        
        self.first_name_label.grid(
            row=2, column=0, padx=(40, 8), pady=(6, 2), sticky="w")
        self.first_name_entry.grid(
            row=3, column=0, padx=(40, 8), pady=(0, 6), sticky="ew")

        self.last_name_label, self.last_name_entry = create_entry_pair(
            "Last Name", "e.g., Tan")
        
        self.last_name_label.grid(
            row=2, column=1, padx=(8, 40), pady=(6, 2), sticky="w")
        self.last_name_entry.grid(row=3, column=1, padx=(
            8, 40), pady=(0, 6), sticky="ew")

        self.email_label, self.email_entry = create_entry_pair(
            "Email", "e.g., example@email.com")
        
        self.email_label.grid(row=4, column=0, padx=(
            40, 8), pady=(6, 2), sticky="w")
        self.email_entry.grid(row=5, column=0, padx=(
            40, 8), pady=(0, 6), sticky="ew")

        self.phone_label, self.phone_entry = create_entry_pair(
            "Phone", "e.g., 012-3456789")
        
        self.phone_label.grid(row=4, column=1, padx=(
            8, 40), pady=(6, 2), sticky="w")
        self.phone_entry.grid(row=5, column=1, padx=(
            8, 40), pady=(0, 6), sticky="ew")

        self.date_label = ctk.CTkLabel(
            self,
            text="Reservation Date",
            anchor="w",
            font=("Arial", 18, "bold"))
        
        self.date_label.grid(row=8, column=0, padx=(
            40, 8), pady=(8, 2), sticky="w")

        self.date_frame = ctk.CTkFrame(self, fg_color="transparent")

        self.date_frame.grid(row=8, column=0, padx=(
            40, 8), pady=(60, 6), sticky="w")
        self.date_frame.grid_columnconfigure(0, weight=1)

        self.date_entry = DateEntry(
            self.date_frame,
            width=38,
            foreground="white",
            background="#AA381E",
            selectbackground="#AA381E",
            selectforeground="white",
            date_pattern="mm/dd/yyyy",
            mindate=datetime.now().date(),
<<<<<<< HEAD
            font=("Arial",16))
        
=======
            font=("Arial", 16)
        )
>>>>>>> 86133e1ddc7c915c65ceef6adf4bd836c0eb672c
        self.date_entry.pack(fill="x", expand=True)

        self.time_label = ctk.CTkLabel(
            self,
            text="Reservation Time",
            anchor="w",
            font=("Arial", 18, "bold"))
        
        self.time_label.grid(row=6, column=1, padx=(
            8, 40), pady=(6, 2), sticky="w")

        time_options = [
            "10:00 AM",
            "10:30 AM",
            "11:00 AM",
            "11:30 AM",
            "12:00 PM",
            "12:30 PM",
            "01:00 PM",
            "01:30 PM",
            "02:00 PM",
            "02:30 PM",
            "03:00 PM",
            "03:30 PM",
            "04:00 PM",
            "04:30 PM",
            "05:00 PM",
            "05:30 PM",
            "06:00 PM",
            "06:30 PM",
            "07:00 PM",
            "07:30 PM",
            "08:00 PM",
            "08:30 PM",
            "09:00 PM",
        ]
        self.time_menu = ctk.CTkOptionMenu(
            self,
            values=time_options,
            width=320,
            height=36,
            corner_radius=8,
            fg_color="#AA381E",
            button_color="#AA381E",
            button_hover_color="#FFB81C",
            text_color="white")
        
        self.time_menu.grid(row=7, column=1, padx=(8, 40),
                            pady=(0, 6), sticky="ew")
        self.time_menu.set("Select a time slot")

        self.person_label = ctk.CTkLabel(
            self,
            text="Pax",
            anchor="w",
            font=("Arial", 18, "bold"))
        
        self.person_label.grid(row=6, column=0, padx=(
            40, 8), pady=(0, 0), sticky="w")

        person_options = [str(count) for count in range(1, 13)]
        self.person_menu = ctk.CTkOptionMenu(
            self,
            values=person_options,
            width=320,
            height=36,
            corner_radius=8,
            fg_color="#AA381E",
            button_color="#AA381E",
            button_hover_color="#FFB81C",
            text_color="white")
        
        self.person_menu.grid(row=7, column=0, padx=(
            40, 8), pady=(0, 0), sticky="w")
        self.person_menu.set("Select count")

        self.notes_label = ctk.CTkLabel(
            self,
            text="Special Notes",
            anchor="w",
            font=("Arial", 18, "bold"))
        
        self.notes_label.grid(
            row=8, column=1, padx=(8, 40), pady=(5, 2), sticky="w")
        

        self.notes_text = ctk.CTkTextbox(
            self,
            width=620,
            height=100,
            corner_radius=8,
            border_color="#AA381E",
            fg_color="#ffffff",
            text_color="black")
        
        self.notes_text.configure(state="normal")
        self.notes_text.grid(
            row=9, column=1, padx=(8, 40), pady=(0, 6), sticky="nw")
        

        self.submit_btn = ctk.CTkButton(
            self,
            text="SUBMIT RESERVATION",
            command=self.validate_and_submit,
            height=50,
            width=260,
            corner_radius=25,
            fg_color="#AA381E",
            hover_color="#FFB81C",
            font=("Arial", 20, "bold"),
            text_color="white")
        
        self.submit_btn.grid(row=9, column=0, columnspan=2, pady=(8, 10))

        self.back_btn = ctk.CTkButton(
            self,
            text="← Back to Menu",
            font=("Arial", 18, "bold"),
            fg_color="#AA381E",
            hover_color="#FFB81C",
            command=self.return_to_main_menu)
        
        self.back_btn.grid(row=9, column=0, columnspan=2, pady=(160, 16))

    def validate_and_submit(self):
        first_name = self.first_name_entry.get().strip()
        last_name = self.last_name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        date = self.date_entry.get()
        time = self.time_menu.get()
        persons = self.person_menu.get()
        notes = self.notes_text.get("1.0", "end-1c").strip()

        errors = []
        if not first_name:
            errors.append("First name is required.")
        if not last_name:
            errors.append("Last name is required.")
        if not email or "@" not in email:
            errors.append("A valid email is required.")
        if not phone:
            errors.append("Phone number is required.")
        if time == "Select a time slot":
            errors.append("Please select a reservation time.")
        if persons == "Select count":
            errors.append("Please select the number of guests.")

        if errors:
            self.status_label.configure(
                text="Please fix the following: " + " ".join(errors),
                text_color="#FFB81C")
            
            return

        success_message = (
            f"Reservation confirmed for {first_name} {last_name} on {date} at {time} "
            f"for {persons} guests.")
        
        self.status_label.configure(
            text=success_message,
            text_color="#FFB81C")
        
        self.notes_text.delete("1.0", "end")


def payments_file_path():
    return os.path.join(os.path.dirname(__file__), "data", "payments.txt")


def read_payment_records():
    file_path = payments_file_path()
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        return [row for row in reader]


def parse_payment_date(record):
    try:
        return datetime.strptime(record.get("date", ""), "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def parse_payment_amount(record):
    try:
        return float(record.get("amount", "0").strip())
    except (ValueError, TypeError):
        return 0.0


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
        text_color="#FFB81C")
    
    title.grid(row=0, column=0, columnspan=8,
               padx=40, pady=(40, 10), sticky="w")

    attendance_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "data", "attendance.txt")
    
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
                })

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
                anchor="w")
            
            no_record_label.pack(fill="x", padx=10, pady=10)
            return

        for record in reversed(records[-10:]):
            line_text = (
                f"{record['date']}  |  In: {record['clock_in']}  |  Out: {record['clock_out'] or '---'}")
            
            record_label = ctk.CTkLabel(
                history_frame,
                text=line_text,
                font=("Arial", 16),
                anchor="w")
            
            record_label.pack(fill="x", padx=10, pady=6)

    def refresh_status():
        open_record = get_open_record()
        latest_record = get_latest_record()

        if open_record:
            status_text = (
                f"Status: CLOCKED IN\n"
                f"Date: {open_record['date']}\n"
                f"Clock in: {open_record['clock_in']}\n"
                f"Clock out: not recorded yet")
            
        elif latest_record:
            status_text = (
                f"Status: CLOCKED OUT\n"
                f"Date: {latest_record['date']}\n"
                f"Clock in: {latest_record['clock_in']}\n"
                f"Clock out: {latest_record['clock_out'] or '---'}")
            
        else:
            status_text = "Status: No attendance records found for you."

        status_label.configure(text=status_text)
        refresh_history()

    def append_clock_in():
        if get_open_record():
            messagebox.showwarning(
                "Already clocked in",
                "You already have an active clock-in record. Please clock out first.")
            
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
                "No attendance file found. Please clock in first.")
            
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
                "No open clock-in record found. Please clock in before clocking out.")
            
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
        justify="left")
    
    status_label.grid(row=1, column=0, columnspan=8,
                      padx=40, pady=(0, 20), sticky="w")

    clock_in_button = ctk.CTkButton(
        self,
        text="Clock In",
        width=220,
        height=45,
        fg_color="#408e53",
        hover_color="#59b864",
        command=append_clock_in)
    
    clock_in_button.grid(row=2, column=2, padx=10, pady=(0, 10))

    clock_out_button = ctk.CTkButton(
        self,
        text="Clock Out",
        width=220,
        height=45,
        fg_color="#AA381E",
        hover_color="#FFB81C",
        command=append_clock_out)
    
    clock_out_button.grid(row=2, column=3, padx=10, pady=(0, 10))

    history_frame = ctk.CTkScrollableFrame(
        self,
        corner_radius=12,
        fg_color="#f5f5f5")
    
    history_frame.grid(row=4, column=0, columnspan=8,
                       sticky="nsew", padx=40, pady=(0, 20))

    back_button = ctk.CTkButton(
        self,
        text="Back",
        width=220,
        fg_color="#AA381E",
        hover_color="#FFB81C",
        command=lambda: self.employee.show_employee_page(username))
    
    back_button.grid(row=6, column=0, columnspan=8, pady=(0, 30))

    refresh_status()
<<<<<<< HEAD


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
        text_color="#FFB81C")
    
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
    last_day_of_previous_month = first_day_of_this_month - timedelta(days=1)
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
    

    totals_label = ctk.CTkLabel(
        self,
        text=totals_text,
        font=("Arial", 22),
        text_color="#212529",
        justify="left",
        anchor="w")
    
    totals_label.grid(row=2, column=0, columnspan=8,
                      padx=40, pady=(20, 10), sticky="w")

    note_label = ctk.CTkLabel(
        self,
        text="This summary is generated from recorded payment transactions.",
        font=("Arial", 16),
        text_color="#212529",
        justify="left",
        anchor="w")
    
    note_label.grid(row=3, column=0, columnspan=8,
                    padx=40, pady=(0, 20), sticky="w")

    back_button = ctk.CTkButton(
        self,
        text="Back",
        width=220,
        fg_color="#AA381E",
        hover_color="#FFB81C",
        command=lambda: self.manager.show_manager_page(username))
    
    back_button.grid(row=6, column=0, columnspan=8, pady=(0, 30))
=======
>>>>>>> 86133e1ddc7c915c65ceef6adf4bd836c0eb672c
