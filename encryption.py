# encryption.py
import os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet
import base64

SALT_FILE = "keys/salt.key"

def generate_salt():
    os.makedirs("keys", exist_ok=True)
    if not os.path.exists(SALT_FILE):
        salt = os.urandom(16)
        with open(SALT_FILE, "wb" ) as f:
            f.write(salt)

def load_salt():
    with open(SALT_FILE, "rb") as f:
        return f.read()

def derive_key_from_password(password: str) -> bytes:
    generate_salt()
    salt = load_salt()
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100_000,
        backend=default_backend()
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return key

def encrypt_file(filepath, password):
    key = derive_key_from_password(password)
    fernet = Fernet(key)

    with open(filepath, "rb") as file:
        original = file.read()

    encrypted = fernet.encrypt(original)

    encrypted_path = filepath + ".enc"
    with open(encrypted_path, "wb") as enc_file:
        enc_file.write(encrypted)
    os.remove(filepath)  # delete original

    return encrypted_path

def decrypt_file(filepath, password):
    key = derive_key_from_password(password)
    fernet = Fernet(key)

    with open(filepath, "rb") as enc_file:
        encrypted = enc_file.read()

    decrypted = fernet.decrypt(encrypted)

    original_path = filepath.replace(".enc", "")
    with open(original_path, "wb") as dec_file:
        dec_file.write(decrypted)
    os.remove(filepath)  # delete encrypted file

    return original_path
