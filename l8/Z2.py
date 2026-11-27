from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.asymmetric.types import PublicKeyTypes

def intToBytes(a:int) -> bytes: return a.to_bytes((a.bit_length() + 7) // 8, byteorder='big')

def bytesToInt(a:bytes) -> int: return int.from_bytes(a, byteorder='big')

def verify(fileName:str, klucz_podpisu:PublicKeyTypes) -> bool:
    with open(fileName, "rb") as f:
        message = f.read()
    with open(fileName + ".sig", "rb") as f:
        signature = f.read()

    try:
        klucz_podpisu.verify(
            signature,
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=32
            ),
            hashes.SHA256()
        )
        return True
    except:
        return False

path = "./pliki-dla-studentow/dokumenty"
fileName = ["faktura", "protokol", "regulamin", "umowa"]

with open("./pliki-dla-studentow/klucz_podpisu.pem", "rb") as f:
    klucz_podpisu:PublicKeyTypes = serialization.load_pem_public_key(f.read())

# print(klucz_podpisu)

for s in fileName:
    print(s, end=": ")
    if verify(path+'/'+s+".txt", klucz_podpisu): print("OK")
    else: print("BŁĄD")

with open("./pliki-dla-studentow/moj_klucz_publiczny.pem", "rb") as f:
    klucz_podpisu:PublicKeyTypes = serialization.load_pem_public_key(f.read())

s = "podpis"
print(s, end=": ")
if verify(path+'/'+s+".txt", klucz_podpisu): print("OK")
else: print("BŁĄD")