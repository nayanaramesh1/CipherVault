import hmac
import hashlib

def generate_hmac(file_path, hmac_key):
    h = hmac.new(hmac_key, digestmod=hashlib.sha256)

    with open(file_path, 'rb') as f:
        while chunk := f.read(4096):
            h.update(chunk)

    return h.hexdigest()

def verify_hmac(file_path, hmac_key, received_hmac):
    calculated_hmac = generate_hmac(file_path, hmac_key)

    return hmac.compare_digest(calculated_hmac, received_hmac)