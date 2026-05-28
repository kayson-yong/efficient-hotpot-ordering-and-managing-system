import customtkinter as ctk
from tkcalendar import DateEntry
from datetime import datetime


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

    def reservation_module(self, username):
        self.clear_frame()

        # self.grid_columnconfigure(0, weight=1)
        # self.grid_columnconfigure(1, weight=0)
        # self.grid_columnconfigure(2, weight=1)

        # self.grid_rowconfigure(0, weight=1)
        # self.grid_rowconfigure(1, weight=0)
        # self.grid_rowconfigure(2, weight=0)
        # self.grid_rowconfigure(3, weight=0)
        # self.grid_rowconfigure(4, weight=0)
        # self.grid_rowconfigure(5, weight=1)

        # self.background_image = ctk.CTkImage(Image.open(
        # "other_images/background_launch_image.jpg"), size=(1920, 1080))
        # self.background_image_label = ctk.CTkLabel(
        # image=self.background_image, text="", master=self)
        # self.background_image_label.grid(
        # row=0, column=0, rowspan=5, columnspan=5, sticky="nsew")

        self.grid_columnconfigure((0, 1), weight=1, pad=10)

        self.title_label = ctk.CTkLabel(self, text="Reservation Form")
        self.title_label.grid(
            row=0, column=0, columnspan=2, pady=(40, 30), padx=20)

        def create_entry_pair(self, text, placeholder, width=300):
            label = ctk.CTkLabel(self, text=text, anchor="w")
            entry = ctk.CTkEntry(
                self,
                placeholder_text=placeholder,
                width=width,
                height=35,
                corner_radius=5,
                border_color="#CED4DA",
                text_color="#212529",
            )
            return label, entry

        self.email_label, self.email_entry = create_entry_pair(
            self, "Email", "e.g., example@email.com", width=300
        )
        self.email_label.grid(row=3, column=0, padx=(
            40, 20), pady=(10, 5), sticky="w")
        self.email_entry.grid(row=4, column=0, padx=(40, 20), pady=(0, 15))

        self.phone_label, self.phone_entry = create_entry_pair(
            self, "Phone", "e.g., 012-3456789", width=300
        )
        self.phone_label.grid(row=3, column=1, padx=(
            20, 40), pady=(10, 5), sticky="w")
        self.phone_entry.grid(row=4, column=1, padx=(20, 40), pady=(0, 15))

        self.date_label = ctk.CTkLabel(
            self, text="Reservation Date", anchor="w")
        self.date_label.grid(row=5, column=0, padx=(
            40, 20), pady=(10, 5), sticky="w")

        # Wrapping tkcalendar DateEntry within a CTkFrame to maintain visual styling
        self.date_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.date_frame.grid(row=6, column=0, padx=(
            40, 20), pady=(0, 15), sticky="w")

        self.date_entry = DateEntry(
            self.date_frame,
            width=28,  # Standard DateEntry width
            foreground="white",
            date_pattern="mm/dd/yyyy",
            mindate=datetime.now().date(),  # Prevent past dates
        )
        self.date_entry.pack()

        self.time_label = ctk.CTkLabel(
            self, text="Reservation Time", anchor="w")
        self.time_label.grid(row=5, column=1, padx=(
            20, 40), pady=(10, 5), sticky="w")

        # OptionMenu for specific time slots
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
            "8:30 PM",
            "09:00 PM",
        ]
        self.time_menu = ctk.CTkOptionMenu(
            self,
            values=time_options,
            width=300,
            height=35,
            corner_radius=5,
            text_color="#212529",
        )
        self.time_menu.grid(row=6, column=1, padx=(20, 40), pady=(0, 15))
        self.time_menu.set("Select a time slot")

        # --- ROW 4: PERSON COUNT (Typed Custom Entry field) ---
        self.person_label = ctk.CTkLabel(self, text="Pax", anchor="w")
        self.person_label.grid(row=7, column=0, padx=40,
                               pady=(15, 5), sticky="w")

        self.person_entry = ctk.CTkEntry(
            self,
            placeholder_text="e.g., 2",
            width=300,
            height=35,
            corner_radius=5,
            border_color="#CED4DA",
            text_color="#212529",
        )
        self.person_entry.grid(row=8, column=0, padx=40,
                               pady=(0, 15), sticky="w")

        # --- ROW 5: NOTES (Full width) ---
        self.notes_label = ctk.CTkLabel(self, text="Special Notes", anchor="w")
        self.notes_label.grid(
            row=9, column=0, columnspan=2, padx=40, pady=(15, 5), sticky="w"
        )

        self.notes_text = ctk.CTkTextbox(
            self,
            width=620,
            height=100,
            corner_radius=5,
            border_color="#CED4DA",
            text_color="#212529",
        )
        self.notes_text.grid(
            row=10, column=0, columnspan=2, padx=40, pady=(0, 20))

        # --- ROW 6: SUBMIT BUTTON (Full width, green) ---
        self.submit_btn = ctk.CTkButton(
            self,
            text="SUBMIT",
            command=self.validate_and_submit,
            height=50,
            width=200,
            corner_radius=25,
            text_color="white",
        )
        self.submit_btn.grid(row=11, column=0, columnspan=2, pady=(20, 30))

    # Placeholder function for processing the form data
    def validate_and_submit(self):
        # Gather data
        first_name = self.first_name_entry.get().strip()
        last_name = self.last_name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        date = self.date_entry.get()
        time = self.time_menu.get()
        persons = self.person_menu.get()
        notes = self.notes_text.get("1.0", "end-1c").strip()

        # Basic validation checks
        errors = []
        if not first_name or not last_name:
            errors.append("Full Name is required.")
        if not email or "@" not in email:
            errors.append("Valid Email is required.")
        if not phone:
            errors.append("Phone number is required.")
        if time == "Select a time slot":
            errors.append("Please select a time.")
        if persons == "Select count":
            errors.append("Please select a person count.")

        if errors:
            # Display errors professionally (a status label or popup would go here)
            print("Validation Errors:\n" + "\n".join(errors))
        else:
            # All checks passed! Proceed to booking logic
            success_msg = f"--- Reservation Request Confirmed! ---\n\nName: {first_name} {last_name}\nEmail: {email}\nPhone: {phone}\nDate: {date} at {time}\nGuests: {persons}\nNotes: {notes if notes else 'None'}"
            print(success_msg)

# To allow employees to clock-in and clock-out


class my_wallet_module(ctk.CTkFrame):
    def __init__(self, reservation, username):
        super().__init__(reservation)

        self.my_wallet = my_wallet
        self.username = username

        self.my_wallet_module(username)

    # Clear all widgets in current frame
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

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

        self.title_label = ctk.CTkLabel(self, text="My Wallet")
        self.title_label.grid(
            row=1, column=1, columnspan=6, pady=(40, 30), padx=20)
