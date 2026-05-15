# Efficient Hotpot Ordering and Managing System
# Main module
import customtkinter
import tkinter


from auth import check_login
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


# HERE RN!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
main_frame = customtkinter.CTkFrame(app)
main_frame.pack(fill="both", expand=True)


# Create a table window in the main menu
tabView = customtkinter.CTkTabview(master=app)
tabView.pack(padx=20, pady=20)


tabView.add("Main Menu")
tabView.add("Order")
tabView.add("My Account")
tabView.set("Main Menu")


# Frame in the main menu
frame = customtkinter.CTkFrame(
    master=tabView.tab("Main Menu"),
    width=400,
    height=300,
    corner_radius=0,
    bg_color="green"
)
frame.pack(padx=100, pady=100)


# Buttons in Front Page
order_mainmenu = customtkinter.CTkButton(
    master=tabView.tab("Order"),
    text="Order",
    command=lambda: print("Order page clicked")
)
order_mainmenu.place(
    relx=0.5,
    rely=0.5,
    anchor=tkinter.CENTER
)


# Login function and buttons
def login_button_clicked():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    role = check_login(username, password)

    if role == "customer":
        message_label.configure(
            text=f"Login successful! Welcome back, {username}.")
        print("Customer login:", username)

    elif role == "worker":
        message_label.configure(
            text=f"Login successful! Welcome back, employee {username}.")
        print("Worker login:", username)

    elif role == "manager":
        message_label.configure(
            text=f"Login successful! Welcome back, manager {username}.")
        print("Manager login:", username)

    else:
        message_label.configure(text="Invalid username or password.")


username_entry = customtkinter.CTkEntry(
    master=tabView.tab("My Account"),
    placeholder_text="Username",
    width=250
)
username_entry.place(
    relx=0.5,
    rely=0.3,
    anchor=tkinter.CENTER
)

password_entry = customtkinter.CTkEntry(
    master=tabView.tab("My Account"),
    placeholder_text="Password",
    show="*",
    width=250
)
password_entry.place(
    relx=0.5,
    rely=0.4,
    anchor=tkinter.CENTER
)

login_mainmenu = customtkinter.CTkButton(
    master=tabView.tab("My Account"),
    text="Login",
    command=login_button_clicked
)
login_mainmenu.place(
    relx=0.5,
    rely=0.5,
    anchor=tkinter.CENTER
)


message_label = customtkinter.CTkLabel(
    master=tabView.tab("My Account"),
    text=""
)
message_label.place(relx=0.5, rely=0.6, anchor=tkinter.CENTER)


register_mainmenu = customtkinter.CTkButton(
    master=tabView.tab("My Account"),
    text="Register",
    command=lambda: message_label.configure(
        text="Register will be added later.")
)
register_mainmenu.place(
    relx=0.5,
    rely=0.7,
    anchor=tkinter.CENTER
)

exit_mainmenu = customtkinter.CTkButton(
    master=frame,
    text="Exit",
    command=app.destroy
)
exit_mainmenu.place(
    relx=0.5,
    rely=0.7,
    anchor=tkinter.CENTER
)


# Display text in the main menu
welcome_label = customtkinter.CTkLabel(
    master=frame,
    text="Welcome to the Efficient Hotpot Ordering and Managing System!\n--------------------------------------------------------------\n"
)
welcome_label.place(
    relx=0.5,
    rely=0.3,
    anchor=tkinter.CENTER
)


def all_widgets(window):
    _list = window.winfo_children()

    for item in _list:
        if item.winfo_children():
            _list.extend(item.winfo_children())

    return _list


widget_list = all_widgets(main_frame)
for item in widget_list:
    item.pack_forget()


# Start the loop
app.mainloop()


print("HI")
