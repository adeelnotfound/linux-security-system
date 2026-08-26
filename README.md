# Linux Security System

A desktop file-security application built with Python and Tkinter. It provides user authentication with role-based access (admin/user), a login-attempt audit log, and password-protected file encryption/decryption.

## Features

- **Authentication** — Register and log in with a username/password. Passwords are hashed with SHA-256 before storage.
- **Role-based dashboards**
  - **Admin Dashboard** — View the authentication log (successful and failed login attempts).
  - **User Dashboard** — Encrypt and decrypt personal files using a secret key.
- **File encryption** — Uses `Fernet` (symmetric AES-based encryption) from the `cryptography` library, with a key derived from the user's secret key via `PBKDF2HMAC` (SHA-256, 100,000 iterations) and a randomly generated salt.
- **Intrusion logging** — Every login attempt (success or failure) is timestamped and written to `logs/auth_logs.txt`.

## Project structure

```
linux-security-system/
├── main.py         # Entry point — launches the GUI
├── gui.py          # Login/Register window (Tkinter)
├── auth.py         # User registration & authentication logic
├── admin.py        # Admin dashboard (views auth logs)
├── user.py         # User dashboard (encrypt/decrypt files)
├── encryption.py   # Key derivation + Fernet encryption/decryption
├── intrusion.py    # Login attempt logging
├── db/             # Stores users_db.json (created at runtime)
├── keys/           # Stores the encryption salt (created at runtime)
├── logs/           # Stores auth_logs.txt (created at runtime)
└── requirements.txt
```

## Requirements

- Python 3.9+
- Linux (developed/tested for Linux; Tkinter must be available — on Debian/Ubuntu: `sudo apt install python3-tk`)

## Setup

```bash
git clone https://github.com/<your-username>/linux-security-system.git
cd linux-security-system

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Usage

```bash
python3 main.py
```

1. **Register** a new account with a username, password, and role (`user` or `admin`).
2. **Log in** — admins are routed to the Admin Dashboard, regular users to the User Dashboard.
3. As a **user**, you'll be asked for a secret key on login. Use it to encrypt files (saved as `<filename>.enc`, with the original deleted) and decrypt them later with the same key.
4. As an **admin**, view a live log of every login attempt.

## Security notes

- This is an educational/portfolio project, not a production-hardened security tool.
- Password hashing uses plain SHA-256 with no per-user salt — for real-world use, prefer a dedicated password-hashing algorithm (e.g. `bcrypt`, `argon2`, or `scrypt`).
- Encryption keys are derived from whatever secret key the user types in — losing that key means the encrypted file cannot be recovered.
- Runtime-generated data (`db/`, `keys/`, `logs/`) is excluded from version control via `.gitignore`, since it can contain real credentials and file-encryption salts.

## License

MIT — feel free to use and adapt this project.
