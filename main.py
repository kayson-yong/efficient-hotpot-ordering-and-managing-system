# Efficient Hotpot Ordering and Managing System
# Main module
import customtkinter as ctk

from auth import auth_module
from role import customer_module, employee_module, manager_module
from menu import menu_module
from others import reservation_module
from wallet import my_wallet_module


# Dragon King Palace Launcher
class dragon_king_palace_app(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Dragon King Palace")

        # Center the application window instead of fullscreen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = min(1920, screen_width - 80)
        window_height = min(1080, screen_height - 80)
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.geometry(f"{window_width}x{window_height}+{x}+{y}")

        ctk.set_appearance_mode("default")
        ctk.set_default_color_theme("green")

        # Allow frame to fill all space in window
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.show_auth_page()

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

    def show_auth_page(self):
        self.clear_window()
        auth_module(self).grid(row=0, column=0, rowspan=5,
                               columnspan=5, sticky="nsew")

    def show_customer_page(self, username):
        self.clear_window()
        customer_module(self, username).grid(row=0, column=0, rowspan=5,
                                             columnspan=6, sticky="nsew")

    def show_employee_page(self, username):
        self.clear_window()
        employee_module(self, username).grid(row=0, column=0, rowspan=5,
                                             columnspan=8, sticky="nsew")

    def show_manager_page(self, username):
        self.clear_window()
        manager_module(self, username).grid(row=0, column=0, rowspan=5,
                                            columnspan=8, sticky="nsew")

    def show_menu_page(self, username, role="customer", order_info=None):
        self.clear_window()
        menu_module(self, username, role, order_info).grid(row=0, column=0, sticky="nsew")

    def show_reservation_page(self, username):
        self.clear_window()
        reservation_module(self, username).grid(row=0, column=0, sticky="nsew")

    def show_wallet_page(self, username, role="customer"):
        self.clear_window()
        my_wallet_module(self, username, role).grid(
            row=0, column=0, sticky="nsew")


# Start the loop
if __name__ == "__main__":
    app = dragon_king_palace_app()
    app.mainloop()
