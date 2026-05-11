# Efficient Hotpot Ordering and Managing System
# Main module
import customtkinter
import tkinter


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

        self.checkbox_frame = customtkinter.CTkFrame(self)
        self.checkbox_frame.grid(
            row=0, column=0, padx=10, pady=(10, 0), sticky="nsw")
        self.checkbox_1 = customtkinter.CTkCheckBox(
            self.checkbox_frame, text="checkbox 1")
        self.checkbox_1.grid(row=0, column=0, padx=10,
                             pady=(10, 0), sticky="w")
        self.checkbox_2 = customtkinter.CTkCheckBox(
            self.checkbox_frame, text="checkbox 2")
        self.checkbox_2.grid(row=1, column=0, padx=10,
                             pady=(10, 0), sticky="w")

        self.button = customtkinter.CTkButton(
            self, text="my button", command=self.button_callback)
        self.button.grid(row=3, column=0, padx=10, pady=10,
                         sticky="ew", columnspan=2)

    def button_callback(self):
        print("button pressed")


app = hotpot_app()
app.mainloop()
