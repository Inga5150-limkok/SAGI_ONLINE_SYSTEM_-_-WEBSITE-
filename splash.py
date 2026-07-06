import tkinter as tk


class SplashScreen(tk.Toplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.overrideredirect(True)

        self.geometry("600x350")

        self.configure(bg="#16a34a")

        tk.Label(
            self, text="🌱", font=("Segoe UI Emoji", 60), bg="#16a34a", fg="white"
        ).pack(pady=20)

        tk.Label(
            self, text="SAGI", font=("Segoe UI", 30, "bold"), bg="#16a34a", fg="white"
        ).pack()

        tk.Label(
            self,
            text="Agro & Technology Solutions",
            font=("Segoe UI", 14),
            bg="#16a34a",
            fg="white",
        ).pack(pady=10)

        self.after(3000, self.destroy)


# Splash screen placeholder
