from cryptography.fernet import Fernet
from config import SECRET_KEY

_cipher = Fernet(SECRET_KEY)

def encrypt_payload(data: bytes) -> bytes:
    return _cipher.encrypt(data)
