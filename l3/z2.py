from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256
from Crypto.Cipher import AES

def func(data):
    password = b"As abowe so below"
    salt = get_random_bytes(16)

    key = PBKDF2(password, salt, dkLen=32, count=200000, hmac_hash_module=SHA256)

    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)

    data += b'\x0b'*(16 - len(data)%16)

    cipherText = cipher.encrypt(data)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    text = cipher.decrypt(cipherText)
    while len(text) and text[-1] == 0x0b: text = text[:-2]

    print(text)
    print(len(cipherText), end=": ")
    print(cipherText)
    print()

func(b"")
func(b"0123456789ABCDEF")
func(b"0123456789ABCDEF")
with open("wiadomosc.txt", "rb") as f:
    func(f.read())