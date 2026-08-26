import tkinter as tk
from tkinter import scrolledtext
import os

class AdminDashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Admin Dashboard")
        self.geometry("600x450")
        self.configure(bg="#f8f9fa")

        tk.Label(self, text="🛠 Admin Panel", font=("Arial", 16, "bold"), bg="#f8f9fa").pack(pady=10)

        self.log_display = scrolledtext.ScrolledText(self, wrap=tk.WORD, width=70, height=20)
        self.log_display.pack(pady=10)

        self.load_logs()

        tk.Button(self, text="Logout", command=self.logout).pack(pady=10)

    def load_logs(self):
        log_path = os.path.join("logs", "auth_logs.txt")
        if os.path.exists(log_path):
            with open(log_path, "r") as log_file:
                logs = log_file.read()
            self.log_display.insert(tk.END, logs)
        else:
            self.log_display.insert(tk.END, "No logs found at logs/auth_logs.txt.")

    def logout(self):
        self.destroy()
