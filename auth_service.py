import hashlib
import os
import re

users = {}  # in-memory store for demonstration


def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt.hex() + ":" + digest.hex()


def register_user(email, password):
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise ValueError("Invalid email address")
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    if email in users:
        raise ValueError("Email already registered")
    users[email] = {"password_hash": hash_password(password), "verified": False}
    return users[email]