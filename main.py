# Efficient Hotpot Ordering and Managing System
# Main module
from customtkinter import *
import tkinter


from auth import login, register_customer
from customer import customer_menu
# from worker import worker_menu
# from manager import manager_menu


app = customtkinter.CTk()  # Create the main application window


# Set the appearance mode to system settings
customtkinter.set_appearance_mode("system")
# Set the default color theme to blue
customtkinter.set_default_color_theme("blue")

# Read screen dimensions for displaying the program in full screen
width = app.winfo_screenwidth()
height = app.winfo_screenheight()
app.geometry("%dx%d" % (width, height))


# Creating an app title for the window
app.title("Efficient Hotpot Ordering and Managing System")


# Create a table window in the main menu
tabView = customtkinter.CTkTabview(master=app)
tabView.pack(padx=20, pady=20)


tabView.add("Main Menu")
tabView.add("Order")
tabView.add("My Account")
tabView.set("Main Menu")


# Frame in the main menu
frame = customtkinter.CTkFrame(
    master=tabView.tab("Main Menu"), width=400, height=300, corner_radius=0, bg_color="green")
frame.pack(padx=100, pady=100)


# Buttons in Front Page
order_mainmenu = customtkinter.CTkButton(
    master=tabView.tab("Order"), text="Order", command=lambda: customer_menu())
order_mainmenu.place(relx=0.5, rely=0.5, anchor=tkinter.CENTER)

login_mainmenu = customtkinter.CTkButton(
    master=tabView.tab("My Account"), text="Login", command=lambda: login())
login_mainmenu.place(relx=0.5, rely=0.5, anchor=tkinter.CENTER)

register_mainmenu = customtkinter.CTkButton(
    master=tabView.tab("My Account"), text="Register", command=lambda: register_customer())
register_mainmenu.place(relx=0.5, rely=0.7, anchor=tkinter.CENTER)

exit_mainmenu = customtkinter.CTkButton(
    master=frame, text="Exit", command=app.destroy)
exit_mainmenu.place(relx=0.5, rely=0.7, anchor=tkinter.CENTER)


# Display text in the main menu
welcome_label = customtkinter.CTkLabel(
    master=frame, text="Welcome to the Efficient Hotpot Ordering and Managing System!\n--------------------------------------------------------------\n")
welcome_label.place(relx=0.5, rely=0.3, anchor=tkinter.CENTER)


# Start the loop
app.mainloop()

print("HI")