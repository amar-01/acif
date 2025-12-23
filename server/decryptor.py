from cryptography.fernet import Fernet
from config import SECRET_KEY

_cipher = Fernet(SECRET_KEY)

def decrypt_payload(data: bytes) -> bytes:
    return _cipher.decrypt(data)
