
import os
from datetime import datetime

LOG_FILE = "logs/auth_logs.txt"

def log_failed_login(username):
    os.makedirs("logs", exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.now()}] Failed login attempt for user: {username}\n")

def logedin(username):
    os.makedirs("logs", exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(f"[{datetime.now()}] logged in successfully: {username}\n")
        