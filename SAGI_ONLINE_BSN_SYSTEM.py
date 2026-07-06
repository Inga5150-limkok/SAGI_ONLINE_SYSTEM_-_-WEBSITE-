import tkinter as tk

from pages.home import HomePage
from pages.services import ServicesPage
from pages.about import AboutPage
from pages.contact import ContactPage

class SAGIApp(tk.Tk):
    """Main application wiring that composes pages from the package.

    This file intentionally keeps only the application glue. Individual
    pages (home, services, about, contact, auth, dashboard) live in their
    own modules to keep code maintainable.
    """

    def __init__(self):
        super().__init__()
        self.title("SAGI - Agro & Tech Solutions")
        self.geometry("1200x700")
        self.minsize(1000, 650)
        self.configure(bg="#f4f9f4")

        self.create_navigation()
        self.create_main_area()
        self.show_home()

    def create_navigation(self):
        nav = tk.Frame(self, bg="#15803d", height=60)
        nav.pack(fill="x")

        title = tk.Label(
            nav, text="SAGI", fg="white", bg="#15803d", font=("Segoe UI", 18, "bold")
        )
        title.pack(side="left", padx=20)

        buttons = [
            ("Login", self.login_window),
            ("Home", self.show_home),
            ("Services", self.show_services),
            ("About", self.show_about),
            ("Contact", self.show_contact),

        ]

        for text, command in buttons:
            btn = tk.Button(
                nav,
                text=text,
                command=command,
                bg="#15803d",
                fg="white",
                activebackground="#166534",
                activeforeground="red",
                bd=0,
                padx=15,
                font=("Tahoma", 11, "bold"),
                cursor="hand2",
            )
            btn.pack(side="left", padx=5)


    def create_main_area(self):
        self.main_frame = tk.Frame(self, bg="blue")
        self.main_frame.pack(fill="both", expand=True)

    def clear_page(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_page()
        HomePage(self.main_frame).pack(fill="both", expand=True)

    def show_services(self):
        self.clear_page()
        ServicesPage(self.main_frame).pack(fill="both", expand=True)

    def show_about(self):
        self.clear_page()
        AboutPage(self.main_frame).pack(fill="both", expand=True)

    def show_contact(self):
        self.clear_page()
        ContactPage(self.main_frame).pack(fill="both", expand=True)



if __name__ == "__main__":
    app = SAGIApp()
    app.mainloop()
