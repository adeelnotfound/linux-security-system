import json
import hashlib
import os
from intrusion import log_failed_login, logedin

USERS_DB = "db/users_db.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    if not os.path.exists(USERS_DB):
        return {}
    with open(USERS_DB, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_DB, "w") as f:
        json.dump(users, f, indent=4)

def register_user(username, password, role="user"):
    users = load_users()
    if username in users:
        return False, "User already exists"
    users[username] = {
       
        "password": hash_password(password),
        "role": role
    }
    save_users(users)
    
    return True, "Registered successfully"
   

def authenticate(username, password):
    users = load_users()
    if username not in users:
        log_failed_login(username)
        return False, "User not found"
    hashed = hash_password(password)
    if users[username]["password"] == hashed:
        logedin(username)
        return True, users[username]["role"]
    else:
        log_failed_login(username)
        return False, "Incorrect password"
