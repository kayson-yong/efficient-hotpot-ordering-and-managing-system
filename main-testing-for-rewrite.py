# Efficient Hotpot Ordering and Managing System
# Main module
import customtkinter
import tkinter


class MyScrollableCheckboxFrame(customtkinter.CTkScrollableFrame):
    def __init__(self, master, title, values):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.values = values
        self.title = title
        self.checkboxes = []

        self.title = customtkinter.CTkLabel(
            self, text=self.title, fg_color="gray30", corner_radius=6)
        self.title.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            checkbox = customtkinter.CTkCheckBox(self, text=value)
            checkbox.grid(row=i+1, column=0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    def get(self):
        checked_checkboxes = []
        for checkbox in self.checkboxes:
            if checkbox.get() == 1:
                checked_checkboxes.append(checkbox.cget("text"))
        return checked_checkboxes


class MyRadiobuttonFrame(customtkinter.CTkFrame):
    def __init__(self, master, title, values):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.values = values
        self.title = title
        self.radiobuttons = []
        self.variable = customtkinter.StringVar(value="")

        self.title = customtkinter.CTkLabel(
            self, text=self.title, fg_color="gray30", corner_radius=6)
        self.title.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            radiobutton = customtkinter.CTkRadioButton(
                self, text=value, value=value, variable=self.variable)
            radiobutton.grid(row=i + 1, column=0, padx=10,
                             pady=(10, 0), sticky="w")
            self.radiobuttons.append(radiobutton)

    def get(self):
        return self.variable.get()

    def set(self, value):
        self.variable.set(value)


# Class for main program
class hotpot_app(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Hotpot Ordering and Managing System")

        # Line 9-11 read user screen dimensions for full screen display
        userwidth = self.winfo_screenwidth()
        userheight = self.winfo_screenheight()
        self.geometry("%dx%d" % (userwidth, userheight))
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure((0, 1), weight=1)

        self.scrollable_checkbox_frame = MyScrollableCheckboxFrame(self, title="Food", values=[
                                                                   "Beef", "Chicken", "Fish", "Vegetables", "Tofu", "Noodles", "Mushrooms", "Dumplings"])
        self.scrollable_checkbox_frame.grid(
            row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")
        self.scrollable_checkbox_frame_2 = MyScrollableCheckboxFrame(
            self, title="Names", values=["Aidan", "Jadon"])
        self.scrollable_checkbox_frame_2.grid(
            row=0, column=1, padx=10, pady=(10, 0), sticky="nsew")
        self.scrollable_checkbox_frame_2.configure(fg_color="red")

        self.radiobutton_frame = MyRadiobuttonFrame(
            self, "Kiss who?", values=["Aidan", "Jadon"])
        self.radiobutton_frame.grid(row=1, column=1, padx=(
            0, 10), pady=(10, 0), sticky="nsew")

        self.button = customtkinter.CTkButton(
            self, text="my button", command=self.button_callback)
        self.button.grid(row=3, column=0, padx=10, pady=10,
                         sticky="ew", columnspan=2)

    def button_callback(self):
        print("checked checkboxes:", self.scrollable_checkbox_frame.get())
        print("checked checkboxes:", self.scrollable_checkbox_frame_2.get())
        print("selected radio button:", self.radiobutton_frame.get())


app = hotpot_app()
app.mainloop()
