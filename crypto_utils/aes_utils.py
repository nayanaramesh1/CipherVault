from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
import os

BLOCK_SIZE = 16
def derive_keys(password):

    salt = b'my_secure_salt'

    key = PBKDF2(password, salt, dkLen=64)

    aes_key = key[:32]
    hmac_key = key[32:]

    return aes_key, hmac_key

def generate_key():
    return get_random_bytes(32)  # AES-256

def encrypt_file(input_file, output_file, key):
    cipher = AES.new(key, AES.MODE_CBC)

    with open(input_file, 'rb') as f:
        plaintext = f.read()

    ciphertext = cipher.encrypt(pad(plaintext, BLOCK_SIZE))

    with open(output_file, 'wb') as f:
        f.write(cipher.iv)
        f.write(ciphertext)

def decrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        iv = f.read(16)
        ciphertext = f.read()

    cipher = AES.new(key, AES.MODE_CBC, iv=iv)

    plaintext = unpad(cipher.decrypt(ciphertext), BLOCK_SIZE)

    with open(output_file, 'wb') as f:
        f.write(plaintext)