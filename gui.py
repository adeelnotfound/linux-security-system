# gui.py

import os
import tkinter as tk
from tkinter import messagebox, ttk
from auth import authenticate, register_user
from admin import AdminDashboard
from user import UserDashboard

class LoginApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Security System")
        self.geometry("400x300")
        self.configure(bg="#f0f0f0")
        self.resizable(False, False)
        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(self, text="🔐 Linux Security System", font=("Segoe UI", 16, "bold"), bg="#f0f0f0", fg="#2c3e50")
        title.pack(pady=10)

        tab_control = ttk.Notebook(self)
        self.login_tab = ttk.Frame(tab_control)
        self.register_tab = ttk.Frame(tab_control)

        tab_control.add(self.login_tab, text='Login')
        tab_control.add(self.register_tab, text='Register')
        tab_control.pack(expand=1, fill="both")

        self.build_login_tab()
        self.build_register_tab()

    def build_login_tab(self):
        self.login_user = tk.StringVar()
        self.login_pass = tk.StringVar()

        ttk.Label(self.login_tab, text="Username:").pack(pady=5)
        ttk.Entry(self.login_tab, textvariable=self.login_user).pack(pady=5)

        ttk.Label(self.login_tab, text="Password:").pack(pady=5)
        ttk.Entry(self.login_tab, textvariable=self.login_pass, show="*").pack(pady=5)

        ttk.Button(self.login_tab, text="Login", command=self.handle_login).pack(pady=10)

    def build_register_tab(self):
        self.reg_user = tk.StringVar()
        self.reg_pass = tk.StringVar()
        self.reg_role = tk.StringVar(value="user")

        ttk.Label(self.register_tab, text="Username:").pack(pady=5)
        ttk.Entry(self.register_tab, textvariable=self.reg_user).pack(pady=5)

        ttk.Label(self.register_tab, text="Password:").pack(pady=5)
        ttk.Entry(self.register_tab, textvariable=self.reg_pass, show="*").pack(pady=5)

        ttk.Label(self.register_tab, text="Role:").pack(pady=5)
        ttk.Combobox(self.register_tab, textvariable=self.reg_role, values=["user", "admin"], state="readonly").pack(pady=5)

        ttk.Button(self.register_tab, text="Register", command=self.handle_register).pack(pady=10)

    def handle_login(self):
        user = self.login_user.get()
        pwd = self.login_pass.get()
        success, result = authenticate(user, pwd)
        if success:
            role = result
            messagebox.showinfo("Login Successful", f"Welcome, {user} ({role})!")
            self.redirect_to_dashboard(user, role)
        else:
            messagebox.showerror("Login Failed", result)

    def handle_register(self):
        user = self.reg_user.get()
        pwd = self.reg_pass.get()
        role = self.reg_role.get()
        success, msg = register_user(user, pwd, role)
        if success:
            messagebox.showinfo("Registration Successful", msg)
            self.login_user.set(user)
            self.login_pass.set(pwd)
        else:
            messagebox.showerror("Registration Failed", msg)

    def redirect_to_dashboard(self, username, role):
        self.destroy()
        if role == "admin":
            AdminDashboard().mainloop()
        else:
            UserDashboard(username).mainloop()

def start_gui():
    app = LoginApp()
    app.mainloop()
