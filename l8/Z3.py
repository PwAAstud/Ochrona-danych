from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa
from os import urandom

def intToBytes(a:int) -> bytes: return a.to_bytes((a.bit_length() + 7) // 8, byteorder='big')

def bytesToInt(a:bytes) -> int: return int.from_bytes(a, byteorder='big')

with open("./pliki-dla-studentow/klucz_prywatny.pem", "rb") as f:
    privet_key_rsa = serialization.load_pem_private_key(
        f.read(),
        password=b"Lab8-cwiczenie"
    )

with open("./pliki-dla-studentow/paczka.bin", "rb") as f:
    keyLen = bytesToInt(f.read(2))
    print(f"L={keyLen}")
    aes_key = privet_key_rsa.decrypt(
        f.read(keyLen),
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    nonce = f.read(12)
    ciphertext = f.read()
    assert len(ciphertext) >= 16
    # ciphertext = bytearray(ciphertext)
    # ciphertext[3] = 0
    # ciphertext = bytes(ciphertext)

    aesgcm = AESGCM(aes_key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    print(plaintext.decode("utf-8"))
    # pass

# ---
with open("./pliki-dla-studentow/klucz_prowadzacego.pem", "rb") as f:
    public_key_rsa = serialization.load_pem_public_key(f.read())

with open("./pliki-dla-studentow/odpowiedz.bin", "wb") as f:
    aes_key = AESGCM.generate_key(keyLen)
    encrypted_key = public_key_rsa.encrypt(
        aes_key,
            padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    keyLen = len(encrypted_key)
    print(f"L={keyLen}")
    f.write(keyLen.to_bytes(2, byteorder='big'))
    f.write(encrypted_key)

    f.write(keyLen.to_bytes(2, byteorder="big"))

    nonce = urandom(12)
    f.write(nonce)

    aesgcm = AESGCM(aes_key)
    ciphertext = aesgcm.encrypt(
        nonce,
        b'SZAFIR-58 : PwAAstud', 
        None
    )
    f.write(ciphertext)