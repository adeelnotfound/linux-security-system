# user.py

import os
import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
from encryption import encrypt_file, decrypt_file

class UserDashboard(tk.Tk):
    def __init__(self, username):
        super().__init__()
        self.title("User Dashboard")
        self.geometry("400x450")
        self.configure(bg="#e8f0fe")
        self.username = username
        self.encrypted_file_path = None
        self.secret_key = None

        tk.Label(self, text=f"🎉 Welcome, {username}!", font=("Segoe UI", 14, "bold"), bg="#e8f0fe").pack(pady=20)
        tk.Label(self, text="You are now logged in.", font=("Segoe UI", 11), bg="#e8f0fe").pack(pady=5)

        self.upload_encrypt_btn = tk.Button(self, text="Upload File to Encrypt", command=self.upload_file, state="disabled")
        self.upload_encrypt_btn.pack(pady=10)

        self.upload_decrypt_btn = tk.Button(self, text="Upload Encrypted File to Decrypt", command=self.upload_file_to_decrypt, state="disabled")
        self.upload_decrypt_btn.pack(pady=10)

        self.decrypt_btn = tk.Button(self, text="Decrypt File", command=self.decrypt_file, state="disabled")
        self.decrypt_btn.pack(pady=10)

        self.ask_secret_key()
        tk.Button(self, text="Logout", command=self.destroy).pack(pady=20)

    def ask_secret_key(self):
        key = simpledialog.askstring("Secret Key", "Enter your secret key:", show='*', parent=self)
        if key:
            self.secret_key = key
            self.upload_encrypt_btn.config(state="normal")
            self.upload_decrypt_btn.config(state="normal")
            encrypted_file = f"{self.username}_file.enc"
            if os.path.exists(encrypted_file):
                self.encrypted_file_path = encrypted_file
                self.decrypt_btn.config(state="normal")
        else:
            messagebox.showerror("Error", "Secret key is required!")
            self.destroy()

    def upload_file(self):
        filepath = filedialog.askopenfilename()
        if filepath:
            enc_path = encrypt_file(filepath, self.secret_key)
            self.encrypted_file_path = enc_path
            messagebox.showinfo("File Encrypted", f"File encrypted and saved as:\n{enc_path}")
            self.decrypt_btn.config(state="normal")

    def upload_file_to_decrypt(self):
        filepath = filedialog.askopenfilename(title="Select encrypted file to decrypt")
        if filepath:
            self.encrypted_file_path = filepath
            self.decrypt_btn.config(state="normal")
            messagebox.showinfo("Encrypted File Selected", f"Encrypted file ready to decrypt:\n{filepath}")

    def decrypt_file(self):
        key = simpledialog.askstring("Secret Key", "Enter your secret key to decrypt:", show='*', parent=self)
        if key == self.secret_key:
            if self.encrypted_file_path:
                original_path = decrypt_file(self.encrypted_file_path, key)
                messagebox.showinfo("File Decrypted", f"File decrypted and restored as:\n{original_path}")
                self.decrypt_btn.config(state="disabled")
                self.encrypted_file_path = None
        else:
            messagebox.showerror("Error", "Incorrect secret key!")
