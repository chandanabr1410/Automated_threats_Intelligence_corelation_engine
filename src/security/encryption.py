"""
Encryption utilities using `cryptography` (Fernet).
Ensure key is stored in environment variables or a secure vault.
"""

from cryptography.fernet import Fernet


def generate_key() -> bytes:
    """Generate a new 32-byte Fernet key."""
    return Fernet.generate_key()


def encrypt(plaintext: str, key: bytes) -> bytes:
    """
    Encrypt string payload using Fernet symmetric encryption.
    """
    f = Fernet(key)
    return f.encrypt(plaintext.encode())


def decrypt(token: bytes, key: bytes) -> str:
    """
    Decrypt encrypted token back into plaintext.
    """
    f = Fernet(key)
    return f.decrypt(token).decode()
