# manager.py
import sqlite3
import os
import cryptography
from cryptography.fernet import Fernet

# ----------------------------
# Paths
# ----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_FILE = os.path.join(BASE_DIR, "database", "passwords.db")
KEY_FILE = os.path.join(BASE_DIR, "key.key")

# ----------------------------
# Key Handling
# ----------------------------
def load_key():
    """Load the Fernet key from key.key file"""
    if not os.path.exists(KEY_FILE):
        # Auto-generate key if not exists
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return key

KEY = load_key()
CIPHER = Fernet(KEY)

# ----------------------------
# Encryption / Decryption
# ----------------------------
def encrypt_password(password: str) -> bytes:
    """Encrypt password as bytes"""
    return CIPHER.encrypt(password.encode())

def decrypt_password(encrypted_password: bytes) -> str:
    """Decrypt password from bytes to string"""
    return CIPHER.decrypt(encrypted_password).decode()

# ----------------------------
# Database Setup
# ----------------------------
def create_table():
    """Create passwords table if not exists"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT,
            username TEXT,
            password BLOB
        )
    """)
    conn.commit()
    conn.close()

# Call once to ensure table exists
create_table()

# ----------------------------
# CRUD Functions
# ----------------------------
def add_password(website: str, username: str, password: str):
    """Add encrypted password to DB"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO passwords (website, username, password) VALUES (?, ?, ?)",
        (website, username, encrypt_password(password))
    )
    conn.commit()
    conn.close()
    print("Password saved successfully!")

def view_passwords():
    """Return list of all passwords decrypted"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT website, username, password FROM passwords")
    rows = cursor.fetchall()
    conn.close()

    decrypted_rows = []
    for website, username, encrypted in rows:
        decrypted_password = decrypt_password(encrypted)
        decrypted_rows.append((website, username, decrypted_password))
    return decrypted_rows

def delete_password(website: str):
    """Delete password entry by website"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM passwords WHERE website = ?", (website,))
    conn.commit()
    conn.close()
    print(f"Password for '{website}' deleted successfully!")

def search_password(website: str):
    """Search passwords by website (partial match allowed)"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT website, username, password FROM passwords WHERE website LIKE ?",
        ('%'+website+'%',)
    )
    rows = cursor.fetchall()
    conn.close()

    decrypted_rows = []
    for website, username, encrypted in rows:
        decrypted_password = decrypt_password(encrypted)
        decrypted_rows.append((website, username, decrypted_password))
    return decrypted_rows