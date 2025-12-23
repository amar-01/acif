import requests

def send_payload(encrypted_payload: bytes, url: str) -> int:
    response = requests.post(url, data=encrypted_payload)
    return response.status_code
